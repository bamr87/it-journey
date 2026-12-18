#!/usr/bin/env python3
"""Unit tests for scaffold_quest.py: a scaffolded quest must be valid from birth.

Run:  python3 scripts/quest/test_scaffold_quest.py
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "test" / "quest-validator"))

import quest_lib as ql  # noqa: E402
import quest_registry as reg  # noqa: E402
import quest_validator as qv  # noqa: E402
import scaffold_quest as sq  # noqa: E402

TEMPLATE = sq.TEMPLATE.read_text(encoding="utf-8")
NOW = datetime(2026, 12, 18, 9, 30, 0, tzinfo=timezone.utc)


def scaffold(**overrides):
    args = dict(level="0110", slug="sql-sorcery", title="SQL Sorcery: It's a Kind of Magic",
                difficulty="medium", quest_type="side_quest", time="45-60 minutes",
                tech="postgresql", skill="backend", now=NOW)
    args.update(overrides)
    return sq.render(TEMPLATE, **args)


class TemplateTests(unittest.TestCase):
    def test_template_carries_no_retired_field(self):
        fm, _ = ql.parse_frontmatter(TEMPLATE)
        self.assertEqual([k for k in reg.RETIRED_FIELDS if k in fm], [])

    def test_template_follows_the_canonical_skeleton(self):
        fm, body = ql.parse_frontmatter(TEMPLATE)
        report = ql.analyze_skeleton(fm, body, "pages/_quests/0001/x.md")
        self.assertTrue(report.conformant, report.as_dict())

    def test_template_lists_are_flat(self):
        fm, _ = ql.parse_frontmatter(TEMPLATE)
        for key in ("tags", "categories", "skill_focus"):
            self.assertTrue(all(isinstance(v, str) for v in fm[key]), key)
        self.assertEqual(sorted(fm["keywords"]), ["primary", "secondary"])


class CmsTemplateTests(unittest.TestCase):
    """.frontmatter/templates/quests.md is the Front Matter CMS copy of the
    template. Its body must stay identical to the canonical one, and it must
    not bring a retired field back."""

    CMS = (ql.REPO_ROOT / ".frontmatter" / "templates" / "quests.md").read_text(encoding="utf-8")

    def test_body_matches_the_canonical_template(self):
        body = lambda text: text.split("\n---\n", 1)[1]  # noqa: E731
        self.assertEqual(body(self.CMS), body(TEMPLATE),
                         "edit pages/_quests/templates/main-quest-template.md, then copy its "
                         "body into .frontmatter/templates/quests.md")

    def test_no_retired_field(self):
        front = self.CMS.split("\n---\n", 1)[0]
        for field in reg.RETIRED_FIELDS:
            self.assertNotRegex(front, rf"(?m)^{field}:", field)


class RenderTests(unittest.TestCase):
    def test_frontmatter_values_are_written(self):
        fm, _ = ql.parse_frontmatter(scaffold())
        self.assertEqual(fm["title"], "SQL Sorcery: It's a Kind of Magic")
        self.assertEqual(fm["level"], "0110")
        self.assertEqual(fm["permalink"], "/quests/0110/sql-sorcery/")
        self.assertEqual(fm["difficulty"], "🟡 Medium")
        self.assertEqual(fm["estimated_time"], "45-60 minutes")
        self.assertEqual(fm["quest_type"], "side_quest")
        self.assertEqual(fm["primary_technology"], "postgresql")
        self.assertEqual(fm["skill_focus"], ["backend"])
        self.assertEqual(fm["date"], "2026-12-18T09:30:00.000Z")
        self.assertEqual(fm["lastmod"], "2026-12-18T09:30:00.000Z")
        self.assertEqual(fm["environment"]["variables"]["project_dir"], "sql-sorcery")
        self.assertIn("0110", fm["tags"])
        self.assertIs(fm["draft"], True)

    def test_no_template_token_survives_in_routing(self):
        text = scaffold(hub_title="Level 0110 (6) - Database Mastery")
        self.assertFalse("XXXX" in text, "a level token survived")
        self.assertFalse("quest-slug" in text, "a slug token survived")
        self.assertTrue("/assets/images/quests/0110/sql-sorcery/" in text)
        self.assertTrue("[[Level 0110 (6) - Database Mastery]]" in text)

    def test_every_required_field_is_present(self):
        fm, _ = ql.parse_frontmatter(scaffold())
        self.assertEqual([f for f in reg.REQUIRED_FIELDS if f not in fm], [])

    def test_rejects_values_the_registry_does_not_know(self):
        for bad in (dict(level="2222"), dict(slug="Bad_Slug"), dict(quest_type="tool-mastery"),
                    dict(skill="data-science"), dict(time="a while"), dict(tech="9lives"),
                    dict(difficulty="trivial")):
            with self.assertRaises(sq.ScaffoldError, msg=str(bad)):
                scaffold(**bad)


class ValidatorTests(unittest.TestCase):
    def test_scaffold_passes_the_validator_as_a_draft(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "pages" / "_quests" / "0110" / "sql-sorcery.md"
            path.parent.mkdir(parents=True)
            path.write_text(scaffold(), encoding="utf-8")
            result = qv.QuestValidator(fail_threshold=70).validate_quest_file(path)
        self.assertEqual(result.errors, [])
        self.assertTrue(result.passed)
        self.assertTrue(result.skeleton["conformant"], result.skeleton)
        # A scaffold is a placeholder, which is allowed only because it is a draft.
        self.assertTrue(any("draft: true" in w for w in result.warnings), result.warnings)


if __name__ == "__main__":
    unittest.main(verbosity=1)
