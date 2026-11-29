#!/usr/bin/env python3
"""run_evaluation.py — Behavioral evaluation harness for the website-agent-skills library.

PURPOSE
  Measures how skills actually PERFORM when a real AI model applies them to
  concrete tasks. This is deliberately independent from the structural
  validator (scripts/validate_skills.py): that tool proves files exist and
  obey the spec; this harness proves the guidance produces good work.
  The two systems share no code and may fail independently.

HOW IT WORKS
  1. Discovers scenarios under evaluations/scenarios/<domain>/<id>/scenario.md
  2. Builds a prompt from: the real SKILL.md content(s) + the scenario task +
     the scenario's real input files
  3. Calls a pluggable model adapter (stdin/stdout JSON protocol) to get the
     candidate output — produced by a real model
  4. Runs deterministic format checks itself (regex/contains/count — no model)
  5. Asks a judge (the same adapter, strict persona) to score seeded anchors
     and quality criteria with mandatory verbatim evidence quotes
  6. Computes Pass / Partial / Fail and writes a full evidence record

STATUS MODEL (see evaluations/RUBRIC.md, v2 strict rules)
  overall = anchor_weight * anchor_score
          + format_weight * format_score
          + quality_weight * quality_score
  Pass    >= 0.85 (default, tunable) AND no critical failure
  Partial 0.50-0.84 (also: Pass capped by one missed critical anchor)
  Fail    < 0.50 (also: >= 2 missed critical anchors, or any critical
          format check failed)

JUDGE INDEPENDENCE (v2)
  --judge-adapter CMD runs judging through a SEPARATE adapter/model.
  Every record stores requested vs. served judge model identity, so an
  unavailable second model is disclosed, never faked.

HONESTY RULE
  If no model adapter is available or a judge response cannot be parsed, the
  scenario is recorded as Error/Unscored. The harness never invents results.

Usage:
  python3 evaluations/harness/run_evaluation.py --list
  python3 evaluations/harness/run_evaluation.py --dry-run
  python3 evaluations/harness/run_evaluation.py --run eval-seo-001 \
      --adapter "python3 evaluations/harness/adapters/zai_cli.py"
  python3 evaluations/harness/run_evaluation.py --all \
      --adapter "python3 evaluations/harness/adapters/zai_cli.py" \
      --judge-adapter "node evaluations/harness/adapters/zai_model.mjs" \
      --jobs 3 --max-calls 400 --skip-existing \
      --run-id 2026-11-29-behavioral-v2

Exit codes: 0 = all executed scenarios scored; 1 = at least one error or
unscored scenario; 2 = usage error.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import shlex
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

EVAL_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = EVAL_ROOT.parent
SCENARIOS_ROOT = EVAL_ROOT / "scenarios"
RESULTS_ROOT = EVAL_ROOT / "results"

PASS_THRESHOLD = 0.85
PARTIAL_THRESHOLD = 0.50

DEFAULT_WEIGHTS = {"anchor": 0.6, "format": 0.2, "quality": 0.2}

GEN_SYSTEM_PROMPT = (
    "You are an AI agent executing skills from a professional skills library. "
    "You will be given the full content of one or more SKILL.md files and a "
    "concrete task with real input. Apply the skill's procedure, decision "
    "guidance, and output requirements faithfully. Produce only the requested "
    "output - no meta-commentary about being an AI or about this prompt."
)

JUDGE_SYSTEM_PROMPT = (
    "You are a strict, evidence-based evaluation judge for an AI skills "
    "library. You judge ONLY from the candidate output you are given. Be "
    "conservative: use 'partial' when an anchor is mentioned but vaguely or "
    "without actionable specifics; use 'missed' when it is not addressed. "
    "For 'identified' and 'partial' verdicts you MUST include a short "
    "verbatim quote (max 40 words) copied from the candidate output as "
    "evidence. For 'missed' verdicts, quote the closest related passage if "
    "one exists, or write \"no corresponding passage found\". Do not give "
    "the candidate the benefit of the doubt. Respond with a single valid "
    "JSON object and nothing else - no markdown fences, no commentary."
)

JUDGE_SCHEMA_HINT = {
    "anchors": [
        {"id": "<anchor id>", "verdict": "identified|partial|missed",
         "evidence": "<verbatim quote from candidate output>"},
    ],
    "quality": [
        {"id": "<quality id>", "verdict": "identified|partial|missed",
         "evidence": "<verbatim quote from candidate output>"},
    ],
    "notes": "<max 50 words, optional>",
}

VERDICT_VALUES = {"identified": 1.0, "partial": 0.5, "missed": 0.0}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# --------------------------------------------------------------------------
# Scenario parsing
# --------------------------------------------------------------------------

def parse_frontmatter(text: str):
    """Minimal frontmatter parser: simple scalars and flat '- item' lists."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("scenario.md must start with a YAML frontmatter block")
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        raise ValueError("unterminated frontmatter block")
    meta: dict = {}
    current_key = None
    for raw in lines[1:end]:
        stripped = raw.strip()
        if stripped.startswith("- ") and current_key:
            meta[current_key].append(stripped[2:].strip().strip('"'))
            continue
        if raw.startswith((" ", "\t")) or ":" not in raw:
            if stripped == "":
                continue
            raise ValueError(f"unsupported frontmatter line: {raw!r}")
        key, _, value = raw.partition(":")
        key = key.strip()
        value = value.strip().strip('"')
        current_key = key
        meta[key] = [] if value == "" else value
    return meta, "\n".join(lines[end + 1:])


def extract_section(body: str, header: str) -> str:
    """Return the text under a '## <header>' heading, up to the next '## '."""
    pattern = re.compile(
        r"^##\s+" + re.escape(header) + r"\s*$", re.IGNORECASE | re.MULTILINE)
    match = pattern.search(body)
    if not match:
        raise ValueError(f"missing required section '## {header}'")
    rest = body[match.end():]
    nxt = re.search(r"^##\s+", rest, re.MULTILINE)
    return (rest[:nxt.start()] if nxt else rest).strip()


def extract_json_block(body: str, header: str):
    """Extract a fenced ```json block that directly follows '## <header>'."""
    pattern = re.compile(
        r"^##\s+" + re.escape(header) + r"\s*$\s*```json\s*\n(.*?)```",
        re.IGNORECASE | re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(body)
    if not match:
        raise ValueError(f"missing ```json block under '## {header}'")
    return json.loads(match.group(1))


class Scenario:
    def __init__(self, path: Path):
        self.path = path
        self.dir = path.parent
        raw = path.read_text(encoding="utf-8")
        self.meta, self.body = parse_frontmatter(raw)
        for key in ("id", "domain", "title", "version"):
            if key not in self.meta:
                raise ValueError(f"frontmatter missing '{key}'")
        self.id = self.meta["id"]
        self.domain = self.meta["domain"]
        self.skills = self.meta.get("skills-under-test", [])
        if not self.skills:
            raise ValueError("frontmatter missing 'skills-under-test'")
        self.input_files = self.meta.get("input-files", [])
        self.task = extract_section(self.body, "Task")
        self.required_output = extract_section(self.body, "Required output")
        self.expected = extract_section(self.body, "Expected output (reference)")
        self.anchors = extract_json_block(self.body, "Seeded anchors")
        self.quality = extract_json_block(self.body, "Quality criteria")
        self.format_checks = extract_json_block(self.body, "Format checks")
        weights = {
            "anchor": float(self.meta.get("anchor-weight", DEFAULT_WEIGHTS["anchor"])),
            "format": float(self.meta.get("format-weight", DEFAULT_WEIGHTS["format"])),
            "quality": float(self.meta.get("quality-weight", DEFAULT_WEIGHTS["quality"])),
        }
        if abs(sum(weights.values()) - 1.0) > 1e-6:
            raise ValueError("weights must sum to 1.0")
        self.weights = weights
        # Phase-2 extensions (absent in Phase-1 scenarios -> safe defaults).
        self.difficulty = str(self.meta.get("difficulty", "standard"))
        self.variant = str(self.meta.get("variant", "baseline"))
        self.critical_anchors = list(self.meta.get("critical-anchors") or [])
        anchor_ids = {a["id"] for a in self.anchors}
        unknown = [c for c in self.critical_anchors if c not in anchor_ids]
        if unknown:
            raise ValueError(
                f"critical-anchors reference unknown anchor ids: {unknown}")
        self.skill_hashes = {}
        for skill in self.skills:
            skill_md = REPO_ROOT / "skills" / skill / "SKILL.md"
            if not skill_md.is_file():
                raise ValueError(f"skill under test not found: {skill}")
            self.skill_hashes[skill] = sha256_bytes(skill_md.read_bytes())

    def input_digests(self):
        out = {}
        for rel in self.input_files:
            f = self.dir / rel
            if not f.is_file():
                raise ValueError(f"input file not found: {rel}")
            out[rel] = sha256_bytes(f.read_bytes())
        return out


def discover_scenarios() -> list:
    scenarios = []
    for domain_dir in sorted(SCENARIOS_ROOT.iterdir()):
        if not domain_dir.is_dir():
            continue
        for scen_dir in sorted(domain_dir.iterdir()):
            scen_md = scen_dir / "scenario.md"
            if scen_md.is_file():
                scenarios.append(Scenario(scen_md))
    return scenarios


# --------------------------------------------------------------------------
# Model adapter protocol
# --------------------------------------------------------------------------

def call_adapter(adapter_cmd: str, system: str, user: str,
                 temperature: float, max_tokens: int, timeout: int) -> dict:
    """Call an adapter: JSON in on stdin, JSON out on stdout."""
    cmd = shlex.split(adapter_cmd)
    payload = {"system": system, "user": user,
               "temperature": temperature, "max_tokens": max_tokens}
    last_err = None
    # 5 attempts with growing backoff: absorbs transient rate limits (429).
    for attempt in range(5):
        try:
            proc = subprocess.run(
                cmd, input=json.dumps(payload).encode("utf-8"),
                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                timeout=timeout)
            if proc.returncode != 0:
                raise RuntimeError(
                    f"adapter exit {proc.returncode}: "
                    f"{proc.stderr.decode('utf-8', 'replace')[-600:]}"
                    f"{proc.stdout.decode('utf-8', 'replace')[-300:]}")
            out = json.loads(proc.stdout.decode("utf-8"))
            if out.get("error"):
                raise RuntimeError(f"adapter error: {out['error']}")
            if not (out.get("text") or "").strip():
                raise RuntimeError("adapter returned empty text")
            out["temperature_requested"] = temperature
            return out
        except (subprocess.TimeoutExpired, RuntimeError, json.JSONDecodeError) as exc:
            last_err = exc
            if attempt < 4:
                time.sleep(min(300, 15 * (2 ** attempt)))
    raise RuntimeError(f"adapter failed after 5 attempts: {last_err}")


# --------------------------------------------------------------------------
# Deterministic format checks (no model involved)
# --------------------------------------------------------------------------

def run_format_checks(checks: list, output_text: str) -> list:
    results = []
    for check in checks:
        ctype = check.get("type", "")
        ok, detail = False, ""
        flags = re.IGNORECASE if check.get("case_insensitive", True) else 0
        try:
            if ctype == "contains_all":
                missing = [v for v in check["values"]
                           if v.lower() not in output_text.lower()]
                ok = not missing
                detail = ("all values present" if not missing
                          else f"missing: {missing}")
            elif ctype == "contains_any":
                present = [v for v in check["values"]
                           if v.lower() in output_text.lower()]
                ok = bool(present)
                detail = f"present: {present}" if present else "none present"
            elif ctype == "regex":
                match = re.search(check["pattern"], output_text, flags)
                ok = bool(match)
                detail = match.group(0) if match else "pattern not found"
            elif ctype == "regex_count":
                # Counts are per-line by convention: anchor patterns to
                # line starts (^) must match on every line, not only the
                # first.
                count = len(re.findall(check["pattern"], output_text,
                                       flags | re.MULTILINE))
                lo, hi = int(check.get("min", 0)), int(check.get("max", 10 ** 9))
                ok = lo <= count <= hi
                detail = f"count={count}, expected [{lo},{hi}]"
            elif ctype == "word_count_between":
                match = re.search(check["pattern"], output_text, flags | re.DOTALL)
                if not match:
                    ok, detail = False, f"pattern {check['pattern']!r} not found"
                else:
                    words = len(match.group(1).split())
                    lo, hi = int(check["min"]), int(check["max"])
                    ok = lo <= words <= hi
                    detail = f"words={words}, expected [{lo},{hi}]"
            elif ctype == "line_length_between":
                match = re.search(check["pattern"], output_text, flags)
                if not match:
                    ok, detail = False, f"marker {check['pattern']!r} not found"
                else:
                    length = len(match.group(1).strip())
                    lo, hi = int(check["min"]), int(check["max"])
                    ok = lo <= length <= hi
                    detail = f"length={length}, expected [{lo},{hi}]"
            else:
                detail = f"unknown check type: {ctype}"
        except re.error as exc:
            detail = f"bad pattern: {exc}"
        results.append({"type": ctype, "ok": ok, "detail": detail,
                        "critical": bool(check.get("critical", False))})
    return results


# --------------------------------------------------------------------------
# Judge
# --------------------------------------------------------------------------

def parse_judge_json(text: str):
    """Parse the judge response; tolerate markdown fences."""
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start != -1 and end > start:
            try:
                return json.loads(text[start:end + 1])
            except json.JSONDecodeError:
                pass
    return None


def run_judge(adapter_cmd: str, scenario: Scenario, output_text: str,
              timeout: int, temperature: float) -> dict:
    user = (
        f"You are judging ONE candidate output for behavioral evaluation "
        f"'{scenario.id}' (domain: {scenario.domain}).\n\n"
        f"TASK GIVEN TO THE CANDIDATE:\n{scenario.task}\n\n"
        f"REQUIRED OUTPUT FORMAT (the candidate was told to produce this):\n"
        f"{scenario.required_output}\n\n"
        f"SEEDED ANCHORS - concrete issues/components planted in the input "
        f"that a strong output must address. For each anchor give a verdict "
        f"(identified / partial / missed) WITH a verbatim quote (max 40 "
        f"words) from the candidate output as evidence:\n"
        f"{json.dumps(scenario.anchors, indent=2)}\n\n"
        f"QUALITY CRITERIA - score each one (identified / partial / missed) "
        f"with evidence:\n{json.dumps(scenario.quality, indent=2)}\n\n"
        f"CANDIDATE OUTPUT:\n<<<CANDIDATE\n{output_text}\nCANDIDATE>>>\n\n"
        f"Respond with ONE valid JSON object exactly matching this schema:\n"
        f"{json.dumps(JUDGE_SCHEMA_HINT, indent=2)}"
    )
    for attempt in range(2):
        response = call_adapter(adapter_cmd, JUDGE_SYSTEM_PROMPT, user,
                                temperature, 2000, timeout)
        parsed = parse_judge_json(response["text"])
        if parsed is not None and isinstance(parsed, dict):
            return {"raw": response, "parsed": parsed, "attempt": attempt + 1}
    return {"raw": response, "parsed": None, "attempt": 2}


def score_verdicts(items: list, expected_ids: list) -> tuple:
    """Return (average score 0..1, per-id detail list)."""
    by_id = {}
    for item in items if isinstance(items, list) else []:
        if isinstance(item, dict) and "id" in item:
            by_id[str(item["id"])] = item
    details, total = [], 0.0
    for expected_id in expected_ids:
        item = by_id.get(expected_id)
        if item is None:
            details.append({"id": expected_id, "score": 0.0,
                            "verdict": "not-judged",
                            "evidence": "judge did not return this id"})
            continue
        verdict = str(item.get("verdict", "missed")).lower()
        score = VERDICT_VALUES.get(verdict, 0.0)
        details.append({"id": expected_id, "score": score,
                        "verdict": verdict,
                        "evidence": str(item.get("evidence", ""))[:300]})
        total += score
    return (total / len(expected_ids) if expected_ids else 0.0), details


# --------------------------------------------------------------------------
# Prompt building
# --------------------------------------------------------------------------

def build_generation_user(scenario: Scenario) -> str:
    parts = ["## Skill(s) you must apply\n"]
    for skill in scenario.skills:
        skill_md = REPO_ROOT / "skills" / skill / "SKILL.md"
        parts.append(f"### SKILL: {skill}\n"
                     f"```markdown\n{skill_md.read_text(encoding='utf-8')}\n```\n")
    parts.append(f"## Task\n{scenario.task}\n")
    parts.append("## Input\n")
    for rel in scenario.input_files:
        content = (scenario.dir / rel).read_text(encoding="utf-8")
        parts.append(f"### File: {rel}\n```\n{content}\n```\n")
    parts.append(f"## Required output\n{scenario.required_output}\n")
    return "\n".join(parts)


# --------------------------------------------------------------------------
# Result writing
# --------------------------------------------------------------------------

def status_for(overall: float) -> str:
    if overall >= PASS_THRESHOLD:
        return "Pass"
    if overall >= PARTIAL_THRESHOLD:
        return "Partial"
    return "Fail"


def apply_critical_gates(scenario: "Scenario", anchor_details: list,
                         format_results: list, notes: list):
    """V2 strict rules: a critical failure must never be masked by other high
    scores. Returns a status cap ('Fail' / 'Partial') or None if no gate
    applies. Gates only ever move a status DOWN, never up."""
    judged = all(d.get("verdict") not in ("unscored", "not-judged")
                 for d in anchor_details)
    if not judged:
        return None  # Unscored handling stays with the caller
    missed = [d["id"] for d in anchor_details
              if d["id"] in scenario.critical_anchors and d["score"] == 0.0]
    failed_checks = [r["detail"] for r in format_results
                     if r.get("critical") and not r["ok"]]
    if failed_checks:
        notes.append("CRITICAL format check(s) failed: "
                     + "; ".join(failed_checks) + " -> status forced to Fail.")
        return "Fail"
    if scenario.critical_anchors and len(missed) >= 2:
        notes.append("CRITICAL anchors missed entirely ("
                     + ", ".join(missed) + ") -> status forced to Fail.")
        return "Fail"
    if len(missed) == 1:
        notes.append("Critical anchor missed entirely (" + missed[0]
                     + ") -> Pass capped to Partial.")
        return "Partial"
    return None


def write_result(scenario: Scenario, run_dir: Path, record: dict,
                 prompt_user: str, output_text: str, judge_out: dict,
                 format_results: list, scores: dict, status: str,
                 notes: list) -> None:
    """Write the full evidence record. Never deletes existing files; callers
    use --skip-existing to guarantee previous records are not rewritten."""
    scenario_dir = run_dir / scenario.id
    scenario_dir.mkdir(parents=True, exist_ok=True)

    (scenario_dir / "prompt.md").write_text(
        "# Verbatim prompt sent to the model\n\n"
        f"## System\n\n{GEN_SYSTEM_PROMPT}\n\n"
        f"## User\n\n{prompt_user}\n", encoding="utf-8")
    (scenario_dir / "output.md").write_text(
        "# Candidate output (verbatim, unedited)\n\n"
        "_Model: " + str(record['model'].get('name')) +
        " | generated " + record['executed_at'] + "_\n\n"
        "---\n\n" + output_text + "\n", encoding="utf-8")
    (scenario_dir / "judge-raw.md").write_text(
        "# Judge response (verbatim, unedited)\n\n"
        + (judge_out["raw"]["text"] if judge_out else "(not run)") + "\n",
        encoding="utf-8")

    anchor_details = scores["anchor_details"]
    quality_details = scores["quality_details"]
    lines = [
        f"# Evaluation record: {scenario.id}",
        "",
        f"- **Scenario**: {scenario.meta['title']}",
        f"- **Domain**: {scenario.domain}",
        f"- **Difficulty / variant**: {scenario.difficulty} / {scenario.variant}",
        f"- **Critical anchors**: {', '.join(scenario.critical_anchors) or 'none'}",
        f"- **Skills under test**: {', '.join(scenario.skills)}",
        f"- **Executed (UTC)**: {record['executed_at']}",
        f"- **Model**: {record['model'].get('name')} "
        f"(adapter: {record['model']['adapter']}, "
        f"temperature applied: {record['model']['temperature_applied']}; "
        f"requested: {record['model']['temperature_requested']})",
        f"- **Status**: **{status}** "
        f"(overall {scores['overall']:.2f} = "
        f"{scenario.weights['anchor']}*anchor {scores['anchor']:.2f} + "
        f"{scenario.weights['format']}*format {scores['format']:.2f} + "
        f"{scenario.weights['quality']}*quality {scores['quality']:.2f})",
        "",
        "## Deterministic format checks (runner-executed, no model)",
        "",
    ]
    for result in format_results:
        lines.append(f"- [{'PASS' if result['ok'] else 'FAIL'}] "
                     f"{result['type']}: {result['detail']}")
    lines += ["", "## Seeded anchors (judge-verified, with evidence)", ""]
    lines.append("| Anchor | Verdict | Score | Evidence (verbatim quote) |")
    lines.append("|---|---|---|---|")
    for detail in anchor_details:
        marker = " (CRITICAL)" if detail["id"] in scenario.critical_anchors else ""
        lines.append(f"| {detail['id']}{marker} | {detail['verdict']} "
                     f"| {detail['score']:.1f} | {detail['evidence'] or '-'} |")
    lines += ["", "## Quality criteria (judge-verified, with evidence)", ""]
    lines.append("| Criterion | Verdict | Score | Evidence |")
    lines.append("|---|---|---|---|")
    for detail in quality_details:
        lines.append(f"| {detail['id']} | {detail['verdict']} "
                     f"| {detail['score']:.1f} | {detail['evidence'] or '-'} |")
    lines += ["", "## Rationale", ""]
    lines += [f"- {note}" for note in notes]
    lines += ["", "## Judge", ""]
    judge_info = record.get("judge", {})
    lines.append(f"- **Adapter**: `{judge_info.get('adapter', 'n/a')}`")
    lines.append(f"- **Model served**: {judge_info.get('model', 'unknown')}")
    if judge_info.get("model_requested"):
        lines.append(f"- **Model requested**: {judge_info['model_requested']}")
    lines.append(f"- **Independence**: {judge_info.get('independence', 'n/a')}")
    if judge_info.get("note"):
        lines.append(f"- **Note**: {judge_info['note']}")
    (scenario_dir / "evaluation.md").write_text("\n".join(lines) + "\n",
                                                encoding="utf-8")

    record["status"] = status
    record["scores"] = {k: (round(v, 4) if isinstance(v, float) else v)
                        for k, v in scores.items() if k != "_"}
    record["format_checks"] = format_results
    (scenario_dir / "record.json").write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")


def write_run_summary(run_dir: Path, adapter: str,
                      judge_adapter: str = None) -> None:
    """Rebuild the run summary from every record.json present in run_dir.

    Scanning records (instead of in-memory rows) keeps the summary
    correct when a run is executed in several batches with --run-id.
    """
    records = []
    for record_file in sorted(run_dir.glob("*/record.json")):
        try:
            records.append(json.loads(record_file.read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError):
            continue
    if not records:
        return
    first_model = None
    for record in records:
        if record.get("model", {}).get("name"):
            first_model = record["model"]["name"]
            break
    rows = []
    for record in records:
        scores = record.get("scores", {})
        rows.append({"id": record["scenario"]["id"],
                     "domain": record["scenario"]["domain"],
                     "variant": record["scenario"].get("variant", "-"),
                     "anchor": scores.get("anchor", 0.0),
                     "fmt": scores.get("format", 0.0),
                     "quality": scores.get("quality", 0.0),
                     "overall": scores.get("overall", 0.0),
                     "status": record.get("status", "Error")})
    rows.sort(key=lambda r: r["id"])
    meta = {
        "run_id": run_dir.name,
        "executed_at": records[0].get("executed_at", ""),
        "adapter": adapter,
        "model_name": first_model or "unknown",
        "model_source": "model name as reported by the adapter response",
        "harness_sha256": sha256_bytes(Path(__file__).read_bytes()),
    }
    lines = [
        "# Behavioral evaluation run summary",
        "",
        f"- **Run ID**: `{meta['run_id']}`",
        f"- **Executed (UTC)**: {meta['executed_at']} "
        "(per-scenario exact times in each record.json)",
        f"- **Model**: {meta['model_name']} via adapter `{meta['adapter']}`",
        f"- **Model identity source**: {meta['model_source']}",
        f"- **Harness**: evaluations/harness/run_evaluation.py "
        f"(sha256 {meta['harness_sha256'][:16]}...)",
        f"- **Judge adapter**: {(judge_adapter or adapter) + ('' if judge_adapter else ' (same as producer)')}",
        "- **Independence**: this pipeline is fully independent of "
        "scripts/validate_skills.py (structural validation).",
        f"- **Thresholds**: Pass >= {PASS_THRESHOLD} AND no critical failure, "
        f"Partial >= {PARTIAL_THRESHOLD}, Fail < {PARTIAL_THRESHOLD}; "
        "critical gates: any failed critical format check or >=2 missed "
        "critical anchors force Fail, one missed critical anchor caps Pass "
        "to Partial (see RUBRIC.md v2).",
        "",
        "| Scenario | Domain | Variant | Anchors | Format | Quality | Overall | Status |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append("| {id} | {domain} | {variant} | {anchor:.2f} | {fmt:.2f} "
                     "| {quality:.2f} | {overall:.2f} | **{status}** |"
                     .format(**row))
    lines += [
        "",
        "## Honesty notes",
        "",
        "- Candidate outputs were generated by real model calls and are "
        "stored verbatim under each scenario folder (`output.md`).",
        "- Anchor and quality verdicts come from an LLM judge with "
        "mandatory verbatim evidence quotes; raw judge responses are "
        "stored (`judge-raw.md`) so a human can audit every score.",
        "- Format checks are deterministic and executed by this harness "
        "(no model involved).",
        "- Scoring is documented in evaluations/RUBRIC.md. LLM outputs "
        "are not fully deterministic, so re-runs may differ slightly; "
        "inputs, prompts, and skill-content hashes are recorded for "
        "reproducibility.",
        "- The z-ai CLI adapter does not expose temperature controls; "
        "requested vs. applied temperature is recorded per record.json.",
    ]
    (run_dir / "run-summary.md").write_text("\n".join(lines) + "\n",
                                            encoding="utf-8")


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def execute_scenario(scenario: Scenario, args, run_dir: Path,
                     budget: "CallBudget") -> dict:
    record = {
        "scenario": {"id": scenario.id, "domain": scenario.domain,
                     "title": scenario.meta["title"],
                     "version": scenario.meta["version"],
                     "difficulty": scenario.difficulty,
                     "variant": scenario.variant,
                     "critical_anchors": scenario.critical_anchors},
        "skills_under_test": {"names": scenario.skills,
                              "sha256": scenario.skill_hashes},
        "input_files": scenario.input_digests(),
        "executed_at": utc_now(),
        "model": {"name": None, "adapter": args.adapter,
                  "temperature_requested": args.temperature,
                  "temperature_applied": None, "usage": None},
        "run_id": run_dir.name,
    }
    prompt_user = build_generation_user(scenario)
    record["prompt_sha256"] = sha256_bytes(prompt_user.encode("utf-8"))

    # Generation call honours the shared call budget; an unreserved call is
    # skipped honestly (logged to skips.jsonl by the caller), never faked.
    if not budget.try_reserve():
        return {"status": "Skipped-budget", "row": None}

    try:
        gen = call_adapter(args.adapter, GEN_SYSTEM_PROMPT, prompt_user,
                           args.temperature, args.max_tokens, args.timeout)
    except Exception as exc:
        record["model"]["name"] = None
        record["error"] = f"generation failed: {exc}"
        write_result(scenario, run_dir, record, prompt_user, "",
                     None, [], {"anchor": 0.0, "format": 0.0, "quality": 0.0,
                                "overall": 0.0, "anchor_details": [],
                                "quality_details": []},
                    "Error", [f"Generation call failed: {exc}"])
        return {"status": "Error", "row": None}

    output_text = gen["text"]
    record["model"]["name"] = gen.get("model")
    record["model"]["temperature_applied"] = gen.get("temperature_applied")
    record["model"]["usage"] = gen.get("usage")
    record["output_sha256"] = sha256_bytes(output_text.encode("utf-8"))

    format_results = run_format_checks(scenario.format_checks, output_text)
    format_score = (sum(1 for r in format_results if r["ok"])
                    / len(format_results)) if format_results else 1.0

    judge_adapter = args.judge_adapter or args.adapter
    # Judge call honours the shared call budget; a skipped judge is recorded
    # as Unscored with the reason - never guessed.
    if not budget.try_reserve():
        record["judge"] = {
            "adapter": judge_adapter, "model": None, "model_requested": None,
            "independence": "not-executed",
            "note": "judge call skipped: adapter call budget exhausted"}
        record["error"] = "judge skipped: call budget exhausted"
        write_result(scenario, run_dir, record, prompt_user, output_text,
                     None, format_results,
                     {"anchor": 0.0, "format": format_score, "quality": 0.0,
                      "overall": 0.0, "anchor_details": [],
                      "quality_details": []},
                     "Unscored",
                     ["Judge call skipped because the adapter call budget "
                      "was exhausted; the generated output is stored "
                      "verbatim but NOT scored."])
        return {"status": "Unscored", "skipped": True,
                "row": {"id": scenario.id, "domain": scenario.domain,
                        "anchor": 0.0, "fmt": format_score, "quality": 0.0,
                        "overall": 0.0, "status": "Unscored"}}

    judge_out = run_judge(judge_adapter, scenario, output_text,
                          args.timeout, args.judge_temperature)
    anchor_ids = [a["id"] for a in scenario.anchors]
    quality_ids = [q["id"] for q in scenario.quality]
    notes = []

    producer_model = gen.get("model")
    judge_model = judge_out["raw"].get("model") if judge_out else None
    judge_requested = judge_out["raw"].get("model_requested") if judge_out else None
    if not args.judge_adapter:
        judge_independence = ("not-attempted: single adapter used for both "
                              "generation and judging")
        judge_note = ""
    elif producer_model and judge_model and producer_model == judge_model:
        judge_independence = "unavailable: same model identity served"
        judge_note = (f"A separate judge adapter was requested"
                      + (f" (model: {judge_requested})" if judge_requested
                         else "")
                      + f", but the backend served '{judge_model}' for both "
                        f"roles; cross-model judging could NOT be verified. "
                        f"Mitigations: strict judge persona, mandatory "
                        f"evidence quotes, verbatim judge responses, "
                        f"deterministic checks.")
    elif producer_model and judge_model:
        judge_independence = "confirmed (different model identities)"
        judge_note = ""
    else:
        judge_independence = "unknown (model identity missing)"
        judge_note = ""
    record["judge"] = {
        "adapter": judge_adapter,
        "requested_separate_adapter": bool(args.judge_adapter),
        "model_requested": judge_requested,
        "model": judge_model,
        "producer_model": producer_model,
        "independence": judge_independence,
        "note": judge_note,
    }
    if judge_out["parsed"] is None:
        anchor_score, anchor_details = 0.0, [
            {"id": i, "score": 0.0, "verdict": "unscored",
             "evidence": "judge response not parseable (recorded verbatim, "
                         "not guessed)"} for i in anchor_ids]
        quality_score, quality_details = 0.0, [
            {"id": i, "score": 0.0, "verdict": "unscored",
             "evidence": "judge response not parseable"} for i in quality_ids]
        notes.append("Judge response could not be parsed after 2 attempts; "
                     "scenario recorded as Unscored, not guessed.")
        status = "Unscored"
        overall = 0.0
    else:
        parsed = judge_out["parsed"]
        anchor_score, anchor_details = score_verdicts(
            parsed.get("anchors"), anchor_ids)
        quality_score, quality_details = score_verdicts(
            parsed.get("quality"), quality_ids)
        overall = (scenario.weights["anchor"] * anchor_score
                   + scenario.weights["format"] * format_score
                   + scenario.weights["quality"] * quality_score)
        status = status_for(overall)
        cap = apply_critical_gates(scenario, anchor_details, format_results,
                                   notes)
        if cap == "Fail":
            status = "Fail"
        elif cap == "Partial" and status == "Pass":
            status = "Partial"
        failed = [r for r in format_results if not r["ok"]]
        if failed:
            notes.append("Failed deterministic checks: "
                         + "; ".join(f"{r['type']} ({r['detail']})"
                                     for r in failed))
        partial = [d for d in anchor_details if 0 < d["score"] < 1]
        missed = [d for d in anchor_details if d["score"] == 0]
        if missed:
            notes.append(f"Anchors missed entirely: "
                         f"{', '.join(d['id'] for d in missed)}.")
        if partial:
            notes.append(f"Anchors only partially addressed: "
                         f"{', '.join(d['id'] for d in partial)}.")
        if record["judge"].get("note"):
            notes.append(f"Judge independence: "
                         f"{record['judge']['independence']}. "
                         f"{record['judge']['note']}")

    scores = {"anchor": anchor_score, "format": format_score,
              "quality": quality_score, "overall": overall,
              "anchor_details": anchor_details,
              "quality_details": quality_details}
    write_result(scenario, run_dir, record, prompt_user, output_text,
                 judge_out, format_results, scores, status, notes)
    return {"status": status,
            "row": {"id": scenario.id, "domain": scenario.domain,
                    "anchor": anchor_score, "fmt": format_score,
                    "quality": quality_score, "overall": overall,
                    "status": status}}


class CallBudget:
    """Thread-safe adapter-call budget (--max-calls). None = unlimited."""

    def __init__(self, max_calls):
        self.max_calls = max_calls
        self.used = 0
        self.lock = threading.Lock()

    def try_reserve(self, n: int = 1) -> bool:
        with self.lock:
            if self.max_calls is None or self.used + n <= self.max_calls:
                self.used += n
                return True
            return False

    def used_calls(self) -> int:
        with self.lock:
            return self.used


def main() -> int:
    global PASS_THRESHOLD
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--list", action="store_true",
                        help="list discovered scenarios and exit")
    parser.add_argument("--dry-run", action="store_true",
                        help="parse scenarios and validate checks, no model calls")
    parser.add_argument("--run", metavar="SCENARIO_ID",
                        help="run one scenario by id")
    parser.add_argument("--all", action="store_true",
                        help="run all discovered scenarios")
    parser.add_argument("--run-id", default=None,
                        help="reuse an existing run directory (for batched "
                             "executions of the same run)")
    parser.add_argument("--adapter",
                        default="python3 evaluations/harness/adapters/zai_cli.py",
                        help="model adapter command (JSON stdin/stdout)")
    parser.add_argument("--judge-adapter", default=None,
                        help="separate adapter command for judging (v2 "
                             "independent-judge mode); default: same adapter")
    parser.add_argument("--jobs", type=int, default=1,
                        help="concurrent scenario workers (default 1)")
    parser.add_argument("--limit", type=int, default=None,
                        help="run at most N scenarios (after filters)")
    parser.add_argument("--domain", default=None,
                        help="comma-separated domain filter")
    parser.add_argument("--difficulty", default=None,
                        help="comma-separated difficulty filter (standard,hard)")
    parser.add_argument("--max-calls", type=int, default=None,
                        help="hard budget of adapter calls (generation + "
                             "judge); extra scenarios are skipped and logged")
    parser.add_argument("--skip-existing", action="store_true",
                        help="skip scenarios whose record.json already "
                             "exists in the run dir (append-only reruns)")
    parser.add_argument("--retry-errors", action="store_true",
                        help="with --skip-existing: also re-execute scenarios "
                             "whose existing record has status Error (Error "
                             "records hold no scored evidence; the failed "
                             "attempt is archived under failed-attempts/, "
                             "never deleted)")
    parser.add_argument("--pass-threshold", type=float, default=PASS_THRESHOLD,
                        help=f"Pass threshold (default {PASS_THRESHOLD})")
    parser.add_argument("--results-dir", default=str(RESULTS_ROOT))
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--judge-temperature", type=float, default=0.0)
    parser.add_argument("--max-tokens", type=int, default=2000)
    parser.add_argument("--timeout", type=int, default=300,
                        help="adapter timeout in seconds")
    args = parser.parse_args()

    PASS_THRESHOLD = args.pass_threshold

    try:
        scenarios = discover_scenarios()
    except Exception as exc:
        print(f"SCENARIO DISCOVERY ERROR: {exc}", file=sys.stderr)
        return 2
    if not scenarios:
        print("No scenarios found under evaluations/scenarios/", file=sys.stderr)
        return 2

    if args.list:
        print(f"{'ID':48} {'DOMAIN':18} {'VARIANT':26} SKILLS")
        for s in scenarios:
            print(f"{s.id:48} {s.domain:18} {s.variant:26} {', '.join(s.skills)}")
        return 0

    if args.dry_run:
        ok = True
        for s in scenarios:
            try:
                n_fmt = len(run_format_checks(
                    s.format_checks, "probe output text"))
                print(f"OK   {s.id:32} anchors={len(s.anchors)} "
                      f"quality={len(s.quality)} checks={n_fmt} "
                      f"skills={len(s.skills)} inputs={len(s.input_files)}")
            except Exception as exc:
                ok = False
                print(f"FAIL {s.id:32} {exc}")
        return 0 if ok else 1

    if not (args.run or args.all):
        print("Nothing to do: pass --run SCENARIO_ID or --all "
              "(use --list to see scenarios)", file=sys.stderr)
        return 2

    targets = scenarios if args.all else [s for s in scenarios
                                          if s.id == args.run]
    if not targets:
        print(f"Scenario not found: {args.run}", file=sys.stderr)
        return 2
    if args.domain:
        domains = {d.strip() for d in args.domain.split(",") if d.strip()}
        targets = [s for s in targets if s.domain in domains]
    if args.difficulty:
        levels = {d.strip() for d in args.difficulty.split(",") if d.strip()}
        targets = [s for s in targets if s.difficulty in levels]
    if args.limit is not None:
        targets = targets[:max(0, args.limit)]
    if not targets:
        print("No scenarios left after filtering", file=sys.stderr)
        return 2

    # Sanity: fail fast if the adapter cannot be executed at all.
    adapter_probe = shlex.split(args.adapter)[0]
    if not adapter_probe:
        print("Empty adapter command", file=sys.stderr)
        return 2

    if args.run_id:
        run_dir = Path(args.results_dir) / args.run_id
        run_dir.mkdir(parents=True, exist_ok=True)
    else:
        run_id = datetime.datetime.now(datetime.timezone.utc) \
            .strftime("%Y-%m-%dT%H-%M-%SZ")
        run_dir = Path(args.results_dir) / run_id
        run_dir.mkdir(parents=True, exist_ok=True)

    rows, had_problem = [], False
    budget = CallBudget(args.max_calls)
    print_lock = threading.Lock()
    skips_lock = threading.Lock()
    skips_file = run_dir / "skips.jsonl"

    def record_skip(scenario_id: str, reason: str) -> None:
        with skips_lock:
            with skips_file.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({"scenario": scenario_id,
                                     "reason": reason,
                                     "at": utc_now()}) + "\n")

    # Append-only protection: never re-execute a scenario that already has a
    # record in this run dir when --skip-existing is set. --retry-errors is
    # the explicit exception for status=Error records (no scored evidence);
    # the failed attempt is archived, not deleted.
    sched = []
    for scenario in targets:
        rec_file = run_dir / scenario.id / "record.json"
        if args.skip_existing and rec_file.is_file():
            existing_status = None
            try:
                existing_status = json.loads(
                    rec_file.read_text(encoding="utf-8")).get("status")
            except (OSError, json.JSONDecodeError):
                pass
            if args.retry_errors and existing_status == "Error":
                archive_root = run_dir / "failed-attempts"
                archive_root.mkdir(exist_ok=True)
                n = 1
                while (archive_root / f"{scenario.id}-attempt{n}").exists():
                    n += 1
                (run_dir / scenario.id).rename(
                    archive_root / f"{scenario.id}-attempt{n}")
                print(f"---- {scenario.id}: Error record archived "
                      f"(failed-attempts/{scenario.id}-attempt{n}), retrying",
                      flush=True)
                record_skip(scenario.id,
                            f"error-record-archived-attempt{n}-retrying")
                sched.append(scenario)
                continue
            print(f"---- {scenario.id}: existing record kept "
                  f"({existing_status or 'unknown'}; --skip-existing)",
                  flush=True)
            continue
        sched.append(scenario)

    def handle_outcome(outcome: dict, scenario: Scenario) -> None:
        nonlocal had_problem
        with print_lock:
            if outcome["status"] == "Skipped-budget":
                print(f"    -> skipped: {scenario.id} (call budget exhausted)",
                      flush=True)
                record_skip(scenario.id, "call-budget-exhausted")
                return
            if outcome["row"]:
                rows.append(outcome["row"])
                print(f"    -> {outcome['status']} "
                      f"(overall {outcome['row']['overall']:.2f})",
                      flush=True)
            else:
                rows.append({"id": scenario.id, "domain": scenario.domain,
                             "variant": scenario.variant,
                             "anchor": 0.0, "fmt": 0.0, "quality": 0.0,
                             "overall": 0.0, "status": "Error"})
                print("    -> Error", flush=True)
            if outcome["status"] in ("Error", "Unscored", "Fail"):
                had_problem = True

    if args.jobs > 1:
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futures = {pool.submit(execute_scenario, s, args, run_dir,
                                   budget): s for s in sched}
            for fut in as_completed(futures):
                handle_outcome(fut.result(), futures[fut])
    else:
        for scenario in sched:
            print(f"=== {scenario.id} ({scenario.domain}, "
                  f"{scenario.difficulty}/{scenario.variant}) ===", flush=True)
            outcome = execute_scenario(scenario, args, run_dir, budget)
            handle_outcome(outcome, scenario)

    write_run_summary(run_dir, args.adapter, args.judge_adapter)
    print(f"\nAdapter calls used: {budget.used_calls()}"
          + (f" / budget {args.max_calls}" if args.max_calls else ""),
          flush=True)
    print(f"Run written to {run_dir / 'run-summary.md'}", flush=True)
    return 1 if had_problem else 0


if __name__ == "__main__":
    sys.exit(main())
