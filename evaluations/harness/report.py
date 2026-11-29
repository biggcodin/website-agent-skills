#!/usr/bin/env python3
"""report.py — comprehensive aggregate report generator for behavioral
evaluation runs (Phase-2 per-skill coverage report).

Reads every record.json in a run directory, joins it with the scenario
registry and the live skills library, and writes (inside the run dir,
append-only; never touches other run dirs):

  report.md     human-readable comprehensive report
  coverage.json machine-readable coverage + verdict map

The report answers, with evidence pointers:
  - how many skills were tested, how many scenarios executed
  - Pass / Partial / Fail / Unscored / Error counts
  - which skills are weak and which need remediation (with the specific
    critical anchors / checks that failed)
  - judge-independence disclosure (requested vs served model identities)
  - cost (adapter calls, token usage)
  - which scenarios were NOT executed and why (honesty requirement)

Usage:
  python3 evaluations/harness/report.py --run-id 2026-11-29-behavioral-v2
"""

from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path

EVAL_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = EVAL_ROOT.parent
RESULTS_ROOT = EVAL_ROOT / "results"
sys.path.insert(0, str(EVAL_ROOT / "harness"))

STATUS_RANK = {"Fail": 0, "Error": 1, "Unscored": 2, "Partial": 3, "Pass": 4}


def parse_skill_frontmatter(path: Path) -> dict:
    """Minimal frontmatter reader for skills: name + folded description."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {"name": path.parent.name, "description": ""}
    name, desc, in_desc = path.parent.name, [], False
    for raw in lines[1:]:
        if raw.strip() == "---":
            break
        if raw.startswith("description:"):
            in_desc = True
            continue
        if in_desc:
            if raw[:1] in (" ", "\t") and not raw.strip().startswith("-"):
                desc.append(raw.strip())
                continue
            in_desc = False
        if raw.startswith("name:"):
            name = raw.split(":", 1)[1].strip().strip('"')
    return {"name": name, "description": " ".join(desc)}


def load_records(run_dir: Path) -> dict:
    records = {}
    for record_file in sorted(run_dir.glob("*/record.json")):
        try:
            rec = json.loads(record_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        records[rec["scenario"]["id"]] = rec
    return records


def load_skips(run_dir: Path) -> dict:
    skips = {}
    skips_file = run_dir / "skips.jsonl"
    if skips_file.is_file():
        for line in skips_file.read_text(encoding="utf-8").splitlines():
            try:
                item = json.loads(line)
                skips[item["scenario"]] = item["reason"]
            except (json.JSONDecodeError, KeyError):
                continue
    return skips


def worst_status(statuses: list) -> str:
    if not statuses:
        return "Not-run"
    return sorted(statuses, key=lambda s: STATUS_RANK.get(s, 99))[0]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--results-dir", default=str(RESULTS_ROOT))
    args = parser.parse_args()

    run_dir = Path(args.results_dir) / args.run_id
    if not run_dir.is_dir():
        print(f"run dir not found: {run_dir}", file=sys.stderr)
        return 2

    # Scenario registry (all defined scenarios, executable or not)
    from run_evaluation import discover_scenarios  # noqa: E402
    registry = {s.id: s for s in discover_scenarios()}

    records = load_records(run_dir)
    skips = load_skips(run_dir)

    # Skills library inventory
    skills = {}
    for skill_md in sorted(REPO_ROOT.glob("skills/*/*/SKILL.md")):
        slug = skill_md.parent.relative_to(REPO_ROOT / "skills").as_posix()
        skills[slug] = parse_skill_frontmatter(skill_md)

    # Classify scenarios: per-skill (v2, exactly one skill) vs domain-level
    per_skill = {}          # skill -> [(scenario_id, record|None)]
    domain_level = []       # multi-skill scenarios (phase-1 style)
    for sid, scen in registry.items():
        rec = records.get(sid)
        if len(scen.skills) == 1 and scen.meta.get("version") == "2.0":
            per_skill.setdefault(scen.skills[0], []).append((sid, rec))
        else:
            domain_level.append((sid, scen, rec))

    executed_ids = set(records)
    executed_count = len(executed_ids)
    total_scenarios = len(registry)

    status_counts = {}
    for rec in records.values():
        st = rec.get("status", "Error")
        status_counts[st] = status_counts.get(st, 0) + 1

    # Per-skill aggregation
    skill_rows = []
    for slug, entries in sorted(per_skill.items()):
        statuses, overalls, critical_misses, scen_ids = [], [], [], []
        failed_critical_checks = []
        for sid, rec in entries:
            scen_ids.append(sid)
            if rec is None:
                continue
            statuses.append(rec.get("status", "Error"))
            overalls.append(float(rec.get("scores", {}).get("overall", 0.0)))
            details = rec.get("scores", {}).get("anchor_details", [])
            crit_ids = rec.get("scenario", {}).get("critical_anchors", [])
            for d in details:
                if d["id"] in crit_ids and d.get("score") == 0.0 \
                        and d.get("verdict") not in ("unscored", "not-judged"):
                    critical_misses.append(f"{sid}:{d['id']}")
            for c in rec.get("format_checks", []):
                if c.get("critical") and not c.get("ok"):
                    failed_critical_checks.append(f"{sid}:{c['type']} ({c['detail']})")
        skill_status = worst_status(statuses) if statuses else "Not-run"
        skill_rows.append({
            "skill": slug,
            "name": skills.get(slug, {}).get("name", slug),
            "description": skills.get(slug, {}).get("description", "")[:160],
            "scenarios": scen_ids,
            "executed": len(statuses),
            "status": skill_status,
            "avg_overall": (round(sum(overalls) / len(overalls), 3)
                            if overalls else None),
            "critical_misses": critical_misses,
            "failed_critical_checks": failed_critical_checks,
        })

    tested_skills = [r for r in skill_rows if r["executed"] > 0]
    untested_skills = [r["skill"] for r in skill_rows if r["executed"] == 0]
    weak_skills = [r for r in tested_skills
                   if r["status"] in ("Fail", "Partial")]
    remediation = [r for r in tested_skills
                   if r["status"] == "Fail" or r["critical_misses"]
                   or r["failed_critical_checks"]]

    # Judge independence disclosure
    judge_vals = {}
    for rec in records.values():
        j = rec.get("judge", {})
        key = j.get("independence", "unknown")
        judge_vals.setdefault(key, 0)
        judge_vals[key] += 1
    judge_models = set()
    for rec in records.values():
        j = rec.get("judge", {})
        judge_models.add(f"requested={j.get('model_requested') or '-'} "
                         f"served={j.get('model') or '-'}")

    # Cost
    calls = executed_count * 2  # generation + judge per executed scenario
    tokens = 0
    for rec in records.values():
        for role in ("model", "judge"):
            usage = rec.get(role, {}).get("usage") if role == "judge" \
                else rec.get("model", {}).get("usage")
            if usage and isinstance(usage, dict):
                tokens += int(usage.get("total_tokens") or 0)

    # Unexecuted scenarios with reasons
    unexecuted = []
    for sid in sorted(set(registry) - executed_ids):
        unexecuted.append({"scenario": sid, "reason": skips.get(
            sid, "no record in run dir (never scheduled or run interrupted)")})

    # ---------------- coverage.json ----------------
    coverage = {
        "run_id": args.run_id,
        "generated_at": datetime.datetime.now(datetime.timezone.utc)
            .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "totals": {
            "scenarios_defined": total_scenarios,
            "scenarios_executed": executed_count,
            "skills_total": len(skills),
            "skills_tested": len(tested_skills),
            "skills_untested": len(untested_skills),
            "status_counts": status_counts,
            "adapter_calls": calls,
            "total_tokens": tokens,
        },
        "judge_independence": {
            "summary": judge_vals,
            "identities": sorted(judge_models),
        },
        "skills": skill_rows,
        "domain_level_scenarios": [
            {"id": sid, "skills": scen.skills,
             "status": (rec or {}).get("status", "Not-run")}
            for sid, scen, rec in sorted(domain_level)
        ],
        "unexecuted": unexecuted,
    }
    (run_dir / "coverage.json").write_text(
        json.dumps(coverage, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")

    # ---------------- report.md ----------------
    L = []
    L.append(f"# Behavioral Evaluation Report — {args.run_id}")
    L.append("")
    L.append("_Generated by evaluations/harness/report.py — aggregates real, "
             "executed model runs. No result in this report is invented: "
             "every verdict links to verbatim evidence files._")
    L.append("")
    L.append("## 1. Headline numbers")
    L.append("")
    L.append(f"- **Skills in library**: {len(skills)}; "
             f"**skills tested**: {len(tested_skills)}"
             + (f"; **NOT tested**: {len(untested_skills)}" if untested_skills else ""))
    L.append(f"- **Scenarios defined**: {total_scenarios}; "
             f"**executed with real model calls**: {executed_count} "
             f"({calls} adapter calls, ~{tokens:,} tokens)")
    L.append(f"- **Verdicts**: " + ", ".join(
        f"**{k}** {v}" for k, v in sorted(status_counts.items())) or "none")
    L.append(f"- **Per-skill scenarios executed**: "
             f"{sum(r['executed'] for r in skill_rows)} "
             f"of {sum(len(r['scenarios']) for r in skill_rows)} defined")
    L.append("")
    L.append("### Judge independence (disclosed, not faked)")
    L.append("")
    for key, count in sorted(judge_vals.items()):
        L.append(f"- {key} — {count} scenario(s)")
    for ident in sorted(judge_models):
        L.append(f"- identity evidence: `{ident}`")
    L.append("")
    L.append("## 2. Verdict matrix per skill (worst-status aggregation)")
    L.append("")
    L.append("A skill's status is the WORST status across its scenarios; "
             "average overall is informational only — critical gates decide.")
    L.append("")
    L.append("| Skill | Name | Scenarios (variant) | Executed | Status | Avg overall | Critical misses | Failed critical checks |")
    L.append("|---|---|---|---|---|---|---|---|")
    for r in sorted(skill_rows, key=lambda x: (STATUS_RANK.get(x["status"], 99),
                                               -(x["avg_overall"] or 0))):
        scen_str = "<br>".join(
            f"{sid}" + (f" ({registry[sid].variant})" if sid in registry else "")
            for sid in r["scenarios"])
        L.append(f"| {r['skill']} | {r['name']} | {scen_str} "
                 f"| {r['executed']}/{len(r['scenarios'])} "
                 f"| **{r['status']}** | "
                 f"{r['avg_overall'] if r['avg_overall'] is not None else '-'} "
                 f"| {', '.join(r['critical_misses']) or '-'} "
                 f"| {len(r['failed_critical_checks']) or '-'} |")
    L.append("")
    L.append("## 3. Weak skills (Partial or Fail)")
    L.append("")
    if weak_skills:
        for r in sorted(weak_skills, key=lambda x: (STATUS_RANK[x['status']],
                                                    x['avg_overall'] or 0)):
            L.append(f"- **{r['skill']}** — {r['status']} "
                     f"(avg {r['avg_overall']}): "
                     f"{'; '.join(r['critical_misses'] + r['failed_critical_checks']) or 'no critical gate hit, score-driven'}")
    else:
        L.append("- none")
    L.append("")
    L.append("## 4. Skills needing remediation")
    L.append("")
    L.append("Fail status, or any missed critical anchor, or any failed "
             "critical deterministic check.")
    L.append("")
    if remediation:
        for r in sorted(remediation, key=lambda x: STATUS_RANK[x['status']]):
            L.append(f"- **{r['skill']}** ({r['status']}): "
                     f"critical_misses={r['critical_misses'] or '[]'} "
                     f"failed_checks={r['failed_critical_checks'] or '[]'} "
                     f"evidence: `evaluations/results/{args.run_id}/"
                     + r["scenarios"][0] + "/evaluation.md`")
    else:
        L.append("- none (no critical gate fired in this run)")
    L.append("")
    L.append("## 5. Domain-level scenarios (phase-1, re-executed under v2 rules)")
    L.append("")
    L.append("| Scenario | Skills | Status |")
    L.append("|---|---|---|")
    for sid, scen, rec in sorted(domain_level):
        L.append(f"| {sid} | {', '.join(scen.skills)} "
                 f"| **{(rec or {}).get('status', 'Not-run')}** |")
    L.append("")
    L.append("## 6. Unexecuted scenarios (honesty disclosure)")
    L.append("")
    if unexecuted:
        for item in unexecuted:
            L.append(f"- `{item['scenario']}` — {item['reason']}")
    else:
        L.append("- none: every defined scenario was executed")
    L.append("")
    L.append("## 7. Evidence index")
    L.append("")
    L.append("Per scenario: `evaluations/results/" + args.run_id + "/<scenario-id>/` "
             "contains `record.json` (scores, hashes, model identities), "
             "`output.md` (verbatim candidate output), `judge-raw.md` "
             "(verbatim judge response), `evaluation.md` (verdicts with "
             "evidence quotes), `prompt.md` (exact prompt).")
    L.append("")
    L.append("## 8. Scoring rules (v2)")
    L.append("")
    L.append("- overall = anchor_w*anchor + format_w*format + quality_w*quality "
             "(weights from scenario frontmatter)")
    L.append("- Pass >= 0.85 AND no critical failure; Partial >= 0.50; Fail < 0.50")
    L.append("- Critical gates (mechanical): failed critical format check or "
             ">=2 missed critical anchors -> Fail; one missed critical anchor "
             "caps Pass to Partial")
    L.append("- See evaluations/RUBRIC.md for the full rubric")
    (run_dir / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    print(f"report written: {run_dir / 'report.md'}")
    print(f"coverage written: {run_dir / 'coverage.json'}")
    print(f"skills tested: {len(tested_skills)}/{len(skills)} | "
          f"scenarios executed: {executed_count}/{total_scenarios} | "
          f"statuses: {status_counts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
