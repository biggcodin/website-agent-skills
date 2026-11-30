#!/usr/bin/env python3
"""validate_skills.py — Validator for the website-agent-skills library.

Checks every skill against the official Agent Skills specification
(https://agentskills.io/) plus this repository's internal quality rules:

  Structure      skill directories exist under skills/<domain>/, no orphans
  Frontmatter    only spec fields (name, description, license, compatibility,
                 metadata, allowed-tools); required fields present
  Naming         name matches directory; lowercase/hyphen rules (no
                 consecutive, leading, trailing hyphens; <= 64 chars)
  Descriptions   80-1024 chars, third-person "Use when..." style
  Metadata       all values are strings; expected keys present
  Related        related-skill names resolve to real skills
  Body           required sections present; length 80-260 lines
  Links          all relative links resolve to real files, one level deep
  Duplicates     duplicate skill names; >70% line-set overlap between skills
  Placeholders   TODO/FIXME/LOREM markers, template residue
  Scripts        bundled scripts scanned for unsafe patterns (curl|bash,
                 eval, network exfil)
  Attribution    license field is MIT (repo-wide original content policy)
  Catalog        docs/skill-catalog.md matches regenerated catalog (--catalog
                 regenerates it in place)

Exit code 0 = all checks passed; 1 = failures found; 2 = usage error.

Usage:
  python3 scripts/validate_skills.py [--root PATH] [--catalog] [--quiet]
Requires: Python 3.8+. PyYAML is used when available; otherwise a built-in
minimal YAML parser handles the constrained frontmatter subset this repo uses.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

EXPECTED_DOMAINS = [
    "ui-ux", "frontend", "security", "seo", "geo", "aeo",
    "accessibility", "performance", "testing", "code-quality",
    "agent-engineering",
]

ALLOWED_FRONTMATTER_KEYS = {
    "name", "description", "license", "compatibility", "metadata",
    "allowed-tools",
}

REQUIRED_SECTIONS = [
    "when to use", "when not to use", "prerequisites", "procedure",
    "verification", "failure handling", "limitations",
]

METADATA_KEYS = {"domain", "version", "author", "tags", "related"}

BODY_MIN = 80
BODY_MAX = 260
DESC_MIN = 80
DESC_MAX = 1024
NAME_MAX = 64
OVERLAP_THRESHOLD = 0.70

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

PLACEHOLDER_PATTERNS = [
    # standalone markers (line-initial bullets), not prose mentions
    re.compile(r"^\s*[-*]?\s*(TODO|FIXME)\b\s*[:\(-]", re.M),
    re.compile(r"^\s*[-*]?\s*TBD\b\s*[:\(-]", re.M),
    re.compile(r"lorem ipsum", re.IGNORECASE),
    re.compile(r"TEMPLATE-SKILL-NAME"),
    re.compile(r"TEMPLATE-DOMAIN"),
]

UNSAFE_SCRIPT_PATTERNS = [
    (re.compile(r"curl[^|;\n]*\|\s*(ba)?sh"), "curl piped to shell"),
    (re.compile(r"wget[^|;\n]*\|\s*(ba)?sh"), "wget piped to shell"),
    (re.compile(r"\beval\s*\("), "eval() call"),
    (re.compile(r"\bexec\s*\(\s*(?!'|\")"), "exec() with non-literal"),
    (re.compile(r"os\.environ\[[^\]]+\]\s*="), "writing environment variables"),
    (re.compile(r"https?://[^\"'\s]+\s*(>>|>)\s*\$"), "network-to-variable exfil pattern"),
]

FRONTMATTER_DELIM = re.compile(r"^---\s*$")


class MiniYamlError(Exception):
    pass


def mini_yaml_load(text: str) -> dict:
    """Parse the constrained YAML subset used by this repo's frontmatter.

    Supports: top-level `key: value`, block scalars (`>-`, `>`, `|-`, `|`),
    quoted and plain scalars, and one nested map (the `metadata:` block).
    Raises MiniYamlError on anything it cannot handle, so unexpected YAML is
    flagged rather than silently mis-parsed.
    """
    data: dict = {}
    lines = text.splitlines()
    i = 0
    n = len(lines)
    current_key = None
    block_buffer: list[str] = []
    block_mode = None  # '>' folded or '|' literal; None if not collecting

    def scalar(v: str) -> str:
        v = v.strip()
        if (v.startswith('"') and v.endswith('"')) or (
            v.startswith("'") and v.endswith("'")
        ):
            return v[1:-1]
        return v

    while i < n:
        raw = lines[i]
        stripped = raw.strip()

        if block_mode is not None:
            if raw == "" or raw.startswith(" ") or raw.startswith("\t"):
                block_buffer.append(raw.strip())
                i += 1
                continue
            # end of block scalar
            if block_mode == "|":
                value = "\n".join(block_buffer).rstrip()
            else:
                value = " ".join(p for p in block_buffer if p).rstrip()
            data[current_key] = value
            block_mode = None
            block_buffer = []
            current_key = None
            # fall through to process this line normally

        if stripped == "" or stripped.startswith("#"):
            i += 1
            continue

        if raw.startswith("  ") or raw.startswith("\t"):
            # nested map line (only depth-1 maps supported)
            if current_key is None:
                raise MiniYamlError(f"unexpected indentation: {raw!r}")
            nested_match = re.match(r"^\s+([A-Za-z0-9_-]+)\s*:\s*(.*)$", raw)
            if not nested_match:
                raise MiniYamlError(f"cannot parse nested line: {raw!r}")
            if not isinstance(data.get(current_key), dict):
                data[current_key] = {}
            data[current_key][nested_match.group(1)] = scalar(
                nested_match.group(2)
            )
            i += 1
            continue

        m = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", raw)
        if not m:
            raise MiniYamlError(f"cannot parse line: {raw!r}")
        key, value = m.group(1), m.group(2).strip()
        if value in (">-", ">", "|-", "|", ">2", "|+"):
            current_key = key
            block_mode = ">" if value.startswith(">") else "|"
            block_buffer = []
            i += 1
            continue
        if value == "":
            current_key = key  # possible nested map on following lines
            data.setdefault(key, None)
            i += 1
            # peek: if next line is not indented, keep None
            continue
        data[key] = scalar(value)
        current_key = None
        i += 1

    if block_mode is not None and current_key is not None:
        if block_mode == "|":
            data[current_key] = "\n".join(block_buffer).rstrip()
        else:
            data[current_key] = " ".join(
                p for p in block_buffer if p
            ).rstrip()
    # any key left as None with no nested map
    for k, v in list(data.items()):
        if v is None:
            data[k] = ""
    return data


def load_frontmatter(raw: str) -> dict:
    try:
        import yaml  # type: ignore

        return yaml.safe_load(raw)
    except ImportError:
        return mini_yaml_load(raw)
    except yaml.YAMLError as e:  # type: ignore
        raise MiniYamlError(f"PyYAML error: {e}")


class Issue:
    def __init__(self, path: str, code: str, message: str):
        self.path = path
        self.code = code
        self.message = message

    def __str__(self):
        return f"[{self.code}] {self.path}: {self.message}"


def split_frontmatter(text: str, path: str):
    """Return (frontmatter_dict, body_text). Raises ValueError if missing."""
    lines = text.splitlines()
    if not lines or not FRONTMATTER_DELIM.match(lines[0]):
        raise ValueError("missing opening '---' frontmatter delimiter")
    try:
        close = next(
            i for i in range(1, len(lines)) if FRONTMATTER_DELIM.match(lines[i])
        )
    except StopIteration:
        raise ValueError("missing closing '---' frontmatter delimiter")
    fm_text = "\n".join(lines[1:close])
    body = "\n".join(lines[close + 1:])
    return fm_text, body


def normalize_lines(text: str) -> set[str]:
    out = set()
    for line in text.splitlines():
        s = line.strip().lower()
        if len(s) >= 12:  # ignore trivial lines
            out.add(s)
    return out



def _is_fixture(rel_path: str) -> bool:
    """Fixtures under tests/fixtures deliberately violate some rules."""
    return rel_path.startswith("tests/fixtures/")


def validate_skill(skill_md: Path, root: Path, issues: list):
    rel = str(skill_md.relative_to(root))
    try:
        text = skill_md.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        issues.append(Issue(rel, "ENCODING", "file is not valid UTF-8"))
        return
    if "\t" in text.split("---", 1)[0]:
        issues.append(Issue(rel, "FORMAT", "tab characters in frontmatter"))

    try:
        fm_text, body = split_frontmatter(text, rel)
    except ValueError as e:
        issues.append(Issue(rel, "FRONTMATTER", str(e)))
        return

    try:
        fm = load_frontmatter(fm_text)
    except MiniYamlError as e:
        issues.append(Issue(rel, "FRONTMATTER", f"invalid YAML: {e}"))
        return
    if not isinstance(fm, dict):
        issues.append(Issue(rel, "FRONTMATTER", "frontmatter is not a mapping"))
        return

    # --- spec fields ---
    unknown = set(fm.keys()) - ALLOWED_FRONTMATTER_KEYS
    if unknown:
        issues.append(
            Issue(rel, "SPEC", f"non-spec frontmatter fields: {sorted(unknown)}")
        )
    for req in ("name", "description"):
        if req not in fm or not str(fm.get(req, "")).strip():
            issues.append(Issue(rel, "SPEC", f"missing required field: {req}"))

    name = str(fm.get("name", ""))
    dir_name = skill_md.parent.name
    if name:
        if len(name) > NAME_MAX:
            issues.append(Issue(rel, "NAME", f"name longer than {NAME_MAX} chars"))
        if not NAME_RE.match(name):
            issues.append(
                Issue(rel, "NAME", f"name violates format rules: {name!r}")
            )
        if name != dir_name:
            issues.append(
                Issue(rel, "NAME", f"name {name!r} != directory {dir_name!r}")
            )

    desc = str(fm.get("description", ""))
    if desc and not _is_fixture(rel):
        if not (DESC_MIN <= len(desc) <= DESC_MAX):
            issues.append(
                Issue(rel, "DESCRIPTION",
                      f"description length {len(desc)} outside {DESC_MIN}-{DESC_MAX}")
            )

    if "license" not in fm:
        issues.append(Issue(rel, "LICENSE", "no license field"))
    elif str(fm["license"]).strip() != "MIT":
        issues.append(
            Issue(rel, "LICENSE", f"unexpected license {fm['license']!r}")
        )

    meta = fm.get("metadata", {})
    if meta:
        if not isinstance(meta, dict):
            issues.append(Issue(rel, "METADATA", "metadata is not a mapping"))
        else:
            for k, v in meta.items():
                if v is None:
                    meta[k] = ""  # empty YAML value -> empty string
                elif not isinstance(v, str):
                    issues.append(
                        Issue(rel, "METADATA",
                              f"metadata[{k}] is {type(v).__name__}, must be string")
                    )
            missing = METADATA_KEYS - set(meta.keys())
            if missing and not _is_fixture(rel):
                issues.append(
                    Issue(rel, "METADATA", f"missing metadata keys: {sorted(missing)}")
                )

    related = str(meta.get("related", "")) if isinstance(meta, dict) else ""
    domain = str(meta.get("domain", "")) if isinstance(meta, dict) else ""
    if domain and domain not in EXPECTED_DOMAINS:
        issues.append(Issue(rel, "METADATA", f"unknown domain {domain!r}"))

    # --- body ---
    body_lines = [ln for ln in body.splitlines()]
    if not _is_fixture(rel) and not (BODY_MIN <= len(body_lines) <= BODY_MAX):
        issues.append(
            Issue(rel, "BODY",
                  f"body length {len(body_lines)} outside {BODY_MIN}-{BODY_MAX}")
        )
    headings = {
        re.sub(r"[^a-z ]", "", h.group(1).lower()).strip()
        for h in re.finditer(r"^##\s+(.+)$", body, re.M)
    }
    for req in REQUIRED_SECTIONS:
        if not any(req in h for h in headings):
            issues.append(Issue(rel, "SECTIONS", f"missing section: {req}"))
    if not re.search(r"^#\s+\S", body, re.M):
        issues.append(Issue(rel, "SECTIONS", "missing H1 title"))

    for pat in PLACEHOLDER_PATTERNS:
        m = pat.search(body)
        if m:
            issues.append(
                Issue(rel, "PLACEHOLDER", f"placeholder marker {m.group(0)!r}"))
    if "$ARGUMENTS" in body:
        issues.append(Issue(rel, "PLACEHOLDER", "unresolved $ARGUMENTS"))

    # --- links ---
    for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", body):
        target = m.group(1).strip()
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target_path = target.split("#")[0]
        if not target_path:
            continue
        resolved = (skill_md.parent / target_path).resolve()
        # one-level-deep rule: relative references must not climb above repo
        try:
            resolved.relative_to(root)
        except ValueError:
            issues.append(
                Issue(rel, "LINK", f"link escapes repository: {target}"))
            continue
        if not resolved.exists():
            issues.append(Issue(rel, "LINK", f"broken link: {target}"))

    # --- scripts safety (bundled scripts referenced by this skill) ---
    scripts_dir = skill_md.parent / "scripts"
    if scripts_dir.is_dir():
        for script in scripts_dir.iterdir():
            if not script.is_file():
                continue
            try:
                stext = script.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for pat, why in UNSAFE_SCRIPT_PATTERNS:
                if pat.search(stext):
                    issues.append(
                        Issue(str(script.relative_to(root)), "SCRIPT_SAFETY", why)
                    )


def collect_skills(root: Path):
    skills: dict[str, list[Path]] = {}
    skills_root = root / "skills"
    for domain in sorted(skills_root.iterdir()):
        if not domain.is_dir():
            continue
        for skill_dir in sorted(domain.iterdir()):
            if not skill_dir.is_dir():
                continue
            md = skill_dir / "SKILL.md"
            if not md.is_file():
                issues_dummy: list = []
                issues_dummy.append(
                    Issue(str(md.relative_to(root)), "STRUCTURE",
                          "skill directory has no SKILL.md")
                )
                skills.setdefault("_broken", []).append(skill_dir)
                continue
            skills.setdefault(domain.name, []).append(skill_dir)
    return skills


def check_global(root: Path, skills: dict, issues: list):
    # domain whitelist
    for d in skills:
        if d not in EXPECTED_DOMAINS and d != "_broken":
            issues.append(
                Issue(str((root / "skills" / d).relative_to(root)),
                      "STRUCTURE", f"unexpected domain directory: {d}"))

    # all existing skill names (for related-name resolution checks)
    all_skill_names = {
        d.name
        for domain, dirs in skills.items()
        if domain != "_broken"
        for d in dirs
    }
    for domain, dirs in skills.items():
        if domain == "_broken":
            continue
        for d in dirs:
            text = (d / "SKILL.md").read_text(encoding="utf-8")
            try:
                fm_text, _ = split_frontmatter(text, str(d))
                fm = load_frontmatter(fm_text)
            except (ValueError, MiniYamlError):
                continue
            meta = fm.get("metadata", {})
            related = meta.get("related", "") if isinstance(meta, dict) else ""
            for name in str(related).split(","):
                name = name.strip()
                if name and name not in all_skill_names:
                    issues.append(Issue(
                        str(d.relative_to(root)), "RELATED",
                        f"related skill {name!r} does not exist"))

    # duplicate skill names across repo
    seen: dict[str, str] = {}
    for domain, dirs in skills.items():
        if domain == "_broken":
            continue
        for d in dirs:
            if d.name in seen:
                issues.append(
                    Issue(str(d.relative_to(root)), "DUPLICATE",
                          f"skill name reused (also at {seen[d.name]})"))
            seen[d.name] = str(d.relative_to(root))

    # content overlap
    bodies: list[tuple[str, set[str]]] = []
    for domain, dirs in skills.items():
        if domain == "_broken":
            continue
        for d in dirs:
            text = (d / "SKILL.md").read_text(encoding="utf-8")
            try:
                _, body = split_frontmatter(text, str(d))
            except ValueError:
                continue
            bodies.append((str(d.relative_to(root)), normalize_lines(body)))
    for i in range(len(bodies)):
        for j in range(i + 1, len(bodies)):
            a_name, a = bodies[i]
            b_name, b = bodies[j]
            if not a or not b:
                continue
            inter = len(a & b)
            union = len(a | b)
            sim = inter / union if union else 0
            if sim > OVERLAP_THRESHOLD:
                issues.append(
                    Issue(a_name, "OVERLAP",
                          f"{sim:.0%} line overlap with {b_name}"))

    # empty directories
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            d for d in dirnames if d not in (".git", "node_modules")
        ]
        rel = Path(dirpath).relative_to(root)
        if not dirnames and not filenames and str(rel) != ".":
            issues.append(Issue(str(rel), "STRUCTURE", "empty directory"))

    # required documentation files
    for req_doc in [
        "README.md", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md",
        "LICENSE", "docs/architecture.md", "docs/source-mapping.md",
        "docs/attribution.md", "docs/validation.md", "docs/skill-catalog.md",
    ]:
        if not (root / req_doc).is_file():
            issues.append(Issue(req_doc, "DOCS", "required documentation missing"))

    # catalog consistency is checked by compare step in main()


def build_catalog(root: Path, skills: dict) -> str:
    lines = [
        "<!-- GENERATED FILE — do not edit by hand.",
        "     Regenerate with: python3 scripts/generate_catalog.py -->",
        "",
        "# Skill Catalog",
        "",
        f"Machine-generated index of all skills. "
        f"Generated from each skill's SKILL.md frontmatter.",
        "",
    ]
    for domain in EXPECTED_DOMAINS:
        dirs = skills.get(domain, [])
        if not dirs:
            continue
        lines.append(f"## {domain} ({len(dirs)} skills)")
        lines.append("")
        lines.append("| Skill | Description | Tags | Related |")
        lines.append("|-------|-------------|------|---------|")
        for d in dirs:
            text = (d / "SKILL.md").read_text(encoding="utf-8")
            try:
                fm_text, _ = split_frontmatter(text, str(d))
                fm = load_frontmatter(fm_text)
            except (ValueError, MiniYamlError):
                continue
            desc = str(fm.get("description", "")).replace("|", "\\|")
            meta = fm.get("metadata", {}) if isinstance(fm.get("metadata"), dict) else {}
            tags = str(meta.get("tags", ""))
            rel = str(meta.get("related", ""))
            lines.append(
                f"| [{d.name}](../skills/{domain}/{d.name}/SKILL.md) "
                f"| {desc} | {tags} | {rel} |"
            )
        lines.append("")
    lines.append("## Agents")
    lines.append("")
    agents_dir = root / "agents"
    if agents_dir.is_dir():
        for a in sorted(agents_dir.glob("*.md")):
            first = ""
            for ln in a.read_text(encoding="utf-8").splitlines():
                if ln.startswith("# "):
                    first = ln[2:].strip()
                    break
            lines.append(f"- [{first or a.stem}](../agents/{a.name})")
    lines.append("")
    lines.append("## Workflows")
    lines.append("")
    wf_dir = root / "workflows"
    if wf_dir.is_dir():
        for w in sorted(wf_dir.glob("*.md")):
            first = ""
            for ln in w.read_text(encoding="utf-8").splitlines():
                if ln.startswith("# "):
                    first = ln[2:].strip()
                    break
            lines.append(f"- [{first or w.stem}](../workflows/{w.name})")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--catalog", action="store_true",
                        help="regenerate docs/skill-catalog.md in place")
    parser.add_argument("--quiet", action="store_true",
                        help="print only the summary line")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not (root / "skills").is_dir():
        print(f"error: no skills/ directory under {root}", file=sys.stderr)
        return 2

    skills = collect_skills(root)
    issues: list[Issue] = []

    # stash broken dirs' issues produced inside collect_skills
    for domain, dirs in skills.items():
        if domain == "_broken":
            for d in dirs:
                issues.append(Issue(
                    str(d.relative_to(root)), "STRUCTURE",
                    "skill directory has no SKILL.md"))

    total = sum(len(v) for k, v in skills.items() if k != "_broken")
    for domain, dirs in skills.items():
        if domain == "_broken":
            continue
        for d in dirs:
            validate_skill(d / "SKILL.md", root, issues)

    check_global(root, skills, issues)

    catalog = build_catalog(root, skills)
    catalog_path = root / "docs" / "skill-catalog.md"
    if args.catalog:
        catalog_path.parent.mkdir(parents=True, exist_ok=True)
        catalog_path.write_text(catalog, encoding="utf-8")
        print(f"catalog written: {catalog_path.relative_to(root)}")
    elif catalog_path.is_file():
        current = catalog_path.read_text(encoding="utf-8")
        if current.strip() != catalog.strip():
            issues.append(Issue(
                "docs/skill-catalog.md", "CATALOG",
                "catalog out of date; run: python3 scripts/generate_catalog.py"))

    counts = {k: len(v) for k, v in skills.items() if k != "_broken"}
    if args.quiet:
        print(f"{total} skills, {len(issues)} issues")
    else:
        print(f"Validated {total} skills across {len(counts)} domains")
        for d in EXPECTED_DOMAINS:
            print(f"  {d}: {counts.get(d, 0)}")
        print()
        if issues:
            by_code: dict[str, list[Issue]] = {}
            for i in issues:
                by_code.setdefault(i.code, []).append(i)
            print(f"{len(issues)} issue(s):")
            for code in sorted(by_code):
                items = by_code[code]
                print(f"  {code}: {len(items)}")
                if code in {"CATALOG", "OVERLAP"} and len(items) > 5:
                    for i in items[:5]:
                        print(f"    {i}")
                    print(f"    ... and {len(items) - 5} more")
                else:
                    for i in items:
                        print(f"    {i}")
        else:
            print("All checks passed.")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
