"""Unit tests for scripts/validate_skills.py.

Run from the repository root:
    python3 -m unittest discover -s tests -v

or: make test
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from validate_skills import (  # noqa: E402
    Issue, build_catalog, check_global, collect_skills, load_frontmatter,
    mini_yaml_load, split_frontmatter, validate_skill,
)


def validate_path(path: Path):
    """Helper: run validate_skill and return issue messages for that path."""
    issues: list[Issue] = []
    validate_skill(path, REPO_ROOT, issues)
    return issues


class TestMiniYaml(unittest.TestCase):
    def test_simple_mapping(self):
        data = mini_yaml_load("name: foo\ndescription: bar baz\n")
        self.assertEqual(data["name"], "foo")
        self.assertEqual(data["description"], "bar baz")

    def test_block_scalar_folded(self):
        data = mini_yaml_load("description: >-\n  one\n  two\nlicense: MIT\n")
        self.assertEqual(data["description"], "one two")
        self.assertEqual(data["license"], "MIT")

    def test_block_scalar_literal(self):
        data = mini_yaml_load("text: |\n  line1\n  line2\n")
        self.assertEqual(data["text"], "line1\nline2")

    def test_nested_map(self):
        data = mini_yaml_load("metadata:\n  domain: security\n  version: \"1.0\"\n")
        self.assertEqual(data["metadata"]["domain"], "security")
        self.assertEqual(data["metadata"]["version"], "1.0")

    def test_invalid_raises(self):
        with self.assertRaises(Exception):
            mini_yaml_load("\tbroken\ttabs: [\n")


class TestSplitFrontmatter(unittest.TestCase):
    def test_valid_split(self):
        fm, body = split_frontmatter("---\nname: x\n---\n\n# Title\n", "f")
        self.assertIn("name: x", fm)
        self.assertIn("# Title", body)

    def test_missing_delimiter(self):
        with self.assertRaises(ValueError):
            split_frontmatter("name: x\n", "f")


class TestFixtures(unittest.TestCase):
    """Fixtures in tests/fixtures exercise known-good and known-bad files."""

    def test_valid_fixture_passes(self):
        fixture = REPO_ROOT / "tests" / "fixtures" / "valid-skill" / "SKILL.md"
        issues = [i for i in validate_path(fixture) if i.code not in ("NAME",)]
        self.assertEqual([], [str(i) for i in issues])

    def test_bad_name_flagged(self):
        fixture = REPO_ROOT / "tests" / "fixtures" / "bad-name" / "SKILL.md"
        codes = {i.code for i in validate_path(fixture)}
        self.assertIn("NAME", codes)

    def test_missing_description_flagged(self):
        fixture = REPO_ROOT / "tests" / "fixtures" / "missing-desc" / "SKILL.md"
        codes = {i.code for i in validate_path(fixture)}
        self.assertIn("SPEC", codes)


class TestRealSkills(unittest.TestCase):
    """The real library must pass structural checks end to end."""

    def test_all_skills_validate_clean(self):
        issues: list[Issue] = []
        skills = collect_skills(REPO_ROOT)
        self.assertGreaterEqual(
            sum(len(v) for k, v in skills.items() if k != "_broken"), 80,
            "expected at least 80 skills",
        )
        for domain, dirs in skills.items():
            if domain == "_broken":
                continue
            for d in dirs:
                validate_skill(d / "SKILL.md", REPO_ROOT, issues)
        unexpected = [str(i) for i in issues
                      if i.code not in ("CATALOG", "DOCS", "STRUCTURE",
                                        "PLACEHOLDER")]
        self.assertEqual([], unexpected)

    def test_no_duplicate_skill_names(self):
        issues: list[Issue] = []
        check_global(REPO_ROOT, collect_skills(REPO_ROOT), issues)
        dupes = [str(i) for i in issues if i.code == "DUPLICATE"]
        self.assertEqual([], dupes)

    def test_no_excessive_overlap(self):
        issues: list[Issue] = []
        check_global(REPO_ROOT, collect_skills(REPO_ROOT), issues)
        overlaps = [str(i) for i in issues if i.code == "OVERLAP"]
        self.assertEqual([], overlaps)


class TestCatalog(unittest.TestCase):
    def test_catalog_lists_every_skill(self):
        skills = collect_skills(REPO_ROOT)
        catalog = build_catalog(REPO_ROOT, skills)
        for domain, dirs in skills.items():
            if domain == "_broken":
                continue
            for d in dirs:
                self.assertIn(f"[{d.name}](../skills/{domain}/{d.name}/SKILL.md)",
                              catalog)

    def test_catalog_is_marked_generated(self):
        skills = collect_skills(REPO_ROOT)
        catalog = build_catalog(REPO_ROOT, skills)
        self.assertIn("GENERATED FILE", catalog)


if __name__ == "__main__":
    unittest.main()
