#!/usr/bin/env python3
"""Unit tests for tier-1 validator rules that are easy to break by accident.

Run:  python3 scripts/quest/test_validator_rules.py
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "test" / "quest-validator"))

import quest_validator as qv  # noqa: E402

FRONT = """---
title: 'A Quest'
description: 'A description.'
date: '2026-12-18T00:00:00.000Z'
level: '0001'
difficulty: 🟢 Easy
estimated_time: 30-45 minutes
quest_type: {quest_type}
permalink: {permalink}
layout: quest
fmContentType: quest
keywords:
  primary: [a]
  secondary: [b]
author: IT-Journey Team
draft: {draft}
{extra}---
"""
BODY = "\n".join(["## 🎯 Quest Objectives", "", "- [ ] one", ""] + [f"Line {i}." for i in range(30)])


class RuleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "pages" / "_quests"

    def tearDown(self):
        self.tmp.cleanup()

    def validate(self, rel="0001/a-quest.md", body=BODY, quest_type="main_quest",
                 permalink="/quests/0001/a-quest/", draft="false", extra="", root=None,
                 validator=None):
        path = (root or self.root) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(FRONT.format(quest_type=quest_type, permalink=permalink, draft=draft,
                                     extra=extra) + body, encoding="utf-8")
        return (validator or qv.QuestValidator(fail_threshold=70)).validate_quest_file(path)

    def test_a_published_quest_without_objectives_fails(self):
        result = self.validate(body="\n".join(f"Line {i}." for i in range(30)))
        self.assertFalse(result.passed)
        self.assertTrue(any("Quest Objectives" in e for e in result.errors))

    def test_a_draft_without_objectives_only_warns(self):
        result = self.validate(body="A stub.\n", draft="true")
        self.assertTrue(result.passed, result.errors)
        self.assertTrue(any("Quest Objectives" in w for w in result.warnings))

    def test_epic_hub_in_codex_uses_the_codex_permalink(self):
        ok = self.validate("codex/a-campaign.md", quest_type="epic_quest",
                           permalink="/quests/codex/a-campaign/")
        self.assertEqual([e for e in ok.errors if "Permalink" in e], [])
        bad = self.validate("codex/b-campaign.md", quest_type="epic_quest",
                            permalink="/quests/0001/b-campaign/")
        self.assertTrue(any("Permalink" in e for e in bad.errors))

    def test_epic_quest_in_a_level_folder_uses_the_level_permalink(self):
        result = self.validate(quest_type="epic_quest")
        self.assertEqual([e for e in result.errors if "Permalink" in e], [])

    def test_a_config_default_does_not_stand_in_for_a_permalink(self):
        validator = qv.QuestValidator(fail_threshold=70)
        validator.config_defaults = {"pages/_quests": {"layout", "permalink"}}
        result = self.validate(permalink="", validator=validator)
        self.assertTrue(any("Missing required field: permalink" in e for e in result.errors))

    def test_folders_above_the_collection_do_not_change_the_scope(self):
        # a clone that lives under .../tools/0010/ is still scored, at its own level
        odd = Path(self.tmp.name) / "tools" / "0010" / "pages" / "_quests"
        result = self.validate(root=odd)
        self.assertGreater(result.max_score, 0)
        self.assertEqual([e for e in result.errors if "Directory level" in e], [])

    def test_helper_folders_inside_the_collection_are_skipped(self):
        result = self.validate("templates/a-quest.md")
        self.assertEqual(result.max_score, 0)

    def test_single_os_quest_is_not_asked_for_a_platform_section(self):
        single = self.validate(extra="environment:\n  os: [linux]\n")
        multi = self.validate("0001/b-quest.md", permalink="/quests/0001/b-quest/",
                              extra="environment:\n  os: [linux, macos]\n")
        self.assertFalse(any("Platform-specific" in w for w in single.warnings))
        self.assertTrue(any("Platform-specific" in w for w in multi.warnings))
        self.assertIn("platform", multi.skeleton["missing"])

    def test_advisories_never_change_the_score(self):
        on = self.validate()
        off = self.validate("0001/c-quest.md", permalink="/quests/0001/c-quest/",
                            validator=qv.QuestValidator(fail_threshold=70, skeleton_mode="off"))
        self.assertTrue(on.advisories)
        self.assertEqual(off.advisories, [])
        self.assertEqual((on.score, on.max_score), (off.score, off.max_score))

    def test_missing_image_file_is_a_warning(self):
        body = BODY + "\n\n![A thing](/assets/images/quests/0001/a-quest/01-nope.webp)\n"
        result = self.validate(body=body)
        self.assertTrue(any("Image file not found" in w for w in result.warnings))


if __name__ == "__main__":
    unittest.main(verbosity=1)
