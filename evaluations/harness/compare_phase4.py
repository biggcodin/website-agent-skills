#!/usr/bin/env python3
"""Phase-4 before/after comparison: v3 (pre-alignment-fix) vs v4 (post-alignment-fix) records.

Verifies, without guessing:
  1. Same inputs: input_files hashes identical between v3 and v4 records.
  2. Skills actually changed: skills_under_test sha256 differs v3->v4, and
     the v4 hash matches the current on-disk SKILL.md hash.
  3. Per-scenario verdict/score deltas, failed checks, critical misses.
  4. Per-skill before/after status.
"""
import hashlib
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
V2 = os.path.join(ROOT, "evaluations", "results", "2026-11-29-behavioral-v3")
V3 = os.path.join(ROOT, "evaluations", "results", "2026-11-30-behavioral-v4")

RANK = {"Pass": 0, "Partial": 1, "Fail": 2}

def load(run_dir):
    out = {}
    for d in sorted(os.listdir(run_dir)):
        rec_path = os.path.join(run_dir, d, "record.json")
        if d.startswith("eval-") and os.path.exists(rec_path):
            with open(rec_path) as f:
                out[d] = json.load(f)
    return out

def skill_hash(skill_slug):
    p = os.path.join(ROOT, "skills", skill_slug, "SKILL.md")
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def fmt_checks(rec):
    out = []
    for c in rec.get("format_checks", []):
        if c.get("critical") and not c.get("ok"):
            out.append(f"{c['type']} ({c.get('detail', '')[:80]})")
    return out

def crit_misses(rec):
    det = rec.get("scores", {}).get("anchor_details", [])
    crit = rec.get("scenario", {}).get("critical_anchors", [])
    return [d["id"] for d in det if d["id"] in crit and d.get("score") == 0.0]

def main():
    v2, v3 = load(V2), load(V3)
    common = sorted(set(v2) & set(v3))
    print(f"v2 records: {len(v2)}; v3 records: {len(v3)}; compared: {len(common)}")
    if not common:
        sys.exit("no v3 records yet")

    input_mismatch = []
    skill_changed, skill_hash_ok = [], []
    rows = []
    for sid in common:
        r2, r3 = v2[sid], v3[sid]
        # 1. same inputs
        if r2.get("input_files") != r3.get("input_files"):
            input_mismatch.append(sid)
        # 2. skill content changed and matches disk
        for sk, h2 in r2["skills_under_test"]["sha256"].items():
            h3 = r3["skills_under_test"]["sha256"][sk]
            if h2 != h3:
                skill_changed.append(sk)
            if h3 == skill_hash(sk):
                skill_hash_ok.append(sk)
        rows.append({
            "sid": sid,
            "skill": "/".join(r3["skills_under_test"]["names"]),
            "before": r2["status"], "after": r3["status"],
            "overall_before": r2["scores"]["overall"],
            "overall_after": r3["scores"]["overall"],
            "failed_before": fmt_checks(r2), "failed_after": fmt_checks(r3),
            "miss_before": crit_misses(r2), "miss_after": crit_misses(r3),
            "same_inputs": r2.get("input_files") == r3.get("input_files"),
        })

    print(f"\nInput-hash mismatches: {input_mismatch or 'none — all scenario inputs identical to v2'}")
    print(f"Skills whose content hash changed v2->v3: {len(set(skill_changed))}")
    disk_match = set(skill_hash_ok)
    measured = set(skill_changed) | set(skill_hash_ok)
    print(f"v3 record hashes matching CURRENT SKILL.md on disk: {sorted(disk_match) or 'none'}")
    stale = measured - disk_match
    if stale:
        print(f"NOTE — skills with further unmeasured refinements after their measured attempt: {sorted(stale)}")

    print(f"\n{'scenario':48} {'skill':42} {'before':9} {'after':9} {'score':13} failed-after / miss-after")
    for r in sorted(rows, key=lambda x: (RANK[x["after"]], -x["overall_after"])):
        delta = f"{r['overall_before']:.2f}->{r['overall_after']:.2f}"
        flags = ", ".join(r["failed_after"]) or "-"
        misses = ",".join(r["miss_after"]) or "-"
        print(f"{r['sid']:48} {r['skill']:42} {r['before']:9} {r['after']:9} {delta:13} {flags} / {misses}")

    # per-skill aggregation (worst of its scenarios in this run)
    skills = {}
    for r in rows:
        cur = skills.get(r["skill"])
        if cur is None or RANK[r["after"]] > RANK[cur["after"]]:
            skills[r["skill"]] = r
    imp = same = reg = 0
    print(f"\nPer-skill before/after (worst-status):")
    for sk, r in sorted(skills.items()):
        d = RANK[r["after"]] - RANK[r["before"]]
        tag = "improved" if d < 0 else ("regressed" if d > 0 else "same")
        if d < 0: imp += 1
        elif d > 0: reg += 1
        else: same += 1
        print(f"  {sk:42} {r['before']:9} -> {r['after']:9} ({tag})")
    print(f"\nImproved: {imp}, same: {same}, regressed: {reg}")

if __name__ == "__main__":
    main()
