#!/usr/bin/env python3
"""Unit tests for the two body normalizers: normalize-quest-headings.py and
knowledge_graph.py.

Run:  python3 scripts/quest/test_normalizers.py
"""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import knowledge_graph as kg  # noqa: E402


def _load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, str(HERE / filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


nh = _load("normalize_quest_headings", "normalize-quest-headings.py")
MAIN = {"quest_type": "main_quest"}
PATH = "pages/_quests/0001/x.md"


class AnchorTests(unittest.TestCase):
    def test_gfm_anchor_matches_the_built_site(self):
        # ids copied from the rendered HTML of real quest pages
        self.assertEqual(nh.gfm_anchor("🎯 Quest Objectives"), "-quest-objectives")
        self.assertEqual(nh.gfm_anchor("🎁 Rewards & Progression"), "-rewards--progression")
        self.assertEqual(nh.gfm_anchor("🏆 Quest Rewards & Achievements"),
                         "-quest-rewards--achievements")


class HeadingNormalizerTests(unittest.TestCase):
    def test_alias_is_renamed_and_its_anchor_followed(self):
        body = "See [the list](#-resource-codex).\n\n## 📚 Resource Codex\n\n- a link\n"
        new, changes = nh.normalize_body(MAIN, body, PATH)
        self.assertIn("## 📚 Resources\n", new)
        self.assertIn("](#-resources)", new)
        self.assertEqual([c["kind"] for c in changes], ["rename", "anchor"])

    def test_idempotent(self):
        body = "## 🎁 Rewards & Progression\n\nx\n\n## 🔮 Next Adventures\n\ny\n"
        once, _ = nh.normalize_body(MAIN, body, PATH)
        twice, changes = nh.normalize_body(MAIN, once, PATH)
        self.assertEqual(once, twice)
        self.assertEqual(changes, [])

    def test_headings_in_code_fences_are_left_alone(self):
        body = "```markdown\n## 📚 Resource Codex\n```\n\n## 🎯 Quest Objectives\n"
        new, changes = nh.normalize_body(MAIN, body, PATH)
        self.assertEqual(new, body)
        self.assertEqual(changes, [])

    def test_conflict_is_reported_not_merged(self):
        body = "## ✅ Quest Validation\n\na\n\n## 🤝 Quest Completion Checklist\n\nb\n"
        new, changes = nh.normalize_body(MAIN, body, PATH)
        self.assertEqual(new, body)
        self.assertEqual([c["kind"] for c in changes], ["conflict"])

    def test_two_aliases_of_one_section_rename_only_the_first(self):
        body = "## ✅ Quest Validation\n\na\n\n## ✅ Validation\n\nb\n"
        new, changes = nh.normalize_body(MAIN, body, PATH)
        self.assertEqual(new.count("## 🤝 Quest Completion Checklist"), 1)
        self.assertIn("## ✅ Validation\n", new)
        self.assertEqual(sorted(c["kind"] for c in changes), ["conflict", "rename"])

    def test_quest_begins_wrapper_is_unwrapped(self):
        body = ("## 🎯 Quest Objectives\n\n- [ ] x\n\n## ⚔️ The Quest Begins\n\n"
                "### Chapter 1 — First\n\ntext\n\n#### Detail\n\n---\n\n"
                "### Chapter 2 — Second\n\ntext\n\n## ✅ Quest Validation\n\ndone\n")
        new, changes = nh.normalize_body(MAIN, body, PATH)
        self.assertNotIn("The Quest Begins", new)
        self.assertIn("## 🧙‍♂️ Chapter 1: First\n", new)
        self.assertIn("## 🧙‍♂️ Chapter 2: Second\n", new)
        self.assertIn("### Detail\n", new)
        self.assertIn("## 🤝 Quest Completion Checklist\n", new)
        self.assertEqual(changes[0]["kind"], "unwrap")

    def test_chapter_keeps_its_own_emoji(self):
        body = "## 🔐 Chapter 3: Secrets\n\nx\n"
        new, changes = nh.normalize_body(MAIN, body, PATH)
        self.assertEqual(new, body)
        self.assertEqual(changes, [])

    def test_hub_profile_keeps_its_wording(self):
        body = "## 🎁 Rewards & Progression\n\nx\n\n## 📚 Resource Codex\n\ny\n"
        new, changes = nh.normalize_body({"quest_type": "epic_quest"}, body,
                                         "pages/_quests/codex/x.md")
        self.assertEqual(new, body)
        self.assertEqual(changes, [])


class FakeIndex:
    """A stand-in for kg.Index with a fixed set of pages."""

    titles = {
        "/quests/0001/": "Level 0001 (1) - Web Fundamentals",
        "/quests/home/": "🏰 Overworld - Master Quest Map",
        "/notes/obsidian/": "Obsidian Knowledge Graph and Wiki Links",
        "/quests/0001/a/": "Alpha: The First Quest",
        "/quests/0001/b/": "Beta: The Second Quest",
        "/quests/codex/camp/": "Epic Quest: The Campaign",
    }

    def __init__(self):
        self.keys = {kg.wiki_key(t) for t in self.titles.values()}
        self.quest_titles = {t for p, t in self.titles.items() if p.startswith("/quests/")}

    resolves = kg.Index.resolves
    repair = kg.Index.repair

    def title(self, permalink):
        return self.titles.get(permalink)


FM = {"level": "0001", "quest_dependencies": {
    "required_quests": ["/quests/0001/a/"], "unlocks_quests": ["/quests/0001/b/", "/quests/0001/missing/"]}}


class KnowledgeGraphTests(unittest.TestCase):
    def setUp(self):
        self.index = FakeIndex()

    def test_owned_groups_use_current_titles_and_skip_unknown_targets(self):
        groups = kg.owned_groups(FM, self.index)
        self.assertEqual(groups["Level hub"], ["Level 0001 (1) - Web Fundamentals"])
        self.assertEqual(groups["Prerequisites"], ["Alpha: The First Quest"])
        self.assertEqual(groups["Unlocks"], ["Beta: The Second Quest"])
        self.assertNotIn("Recommended", groups)

    def test_footer_is_added_when_missing(self):
        new, unresolved = kg.rebuild(FM, "## 🎯 Quest Objectives\n\n- [ ] x\n", self.index)
        self.assertIn("## 🕸️ Knowledge Graph\n", new)
        self.assertIn("**Level hub:** [[Level 0001 (1) - Web Fundamentals]]", new)
        self.assertTrue(new.rstrip().endswith("[[Obsidian Knowledge Graph and Wiki Links]]"))
        self.assertEqual(unresolved, [])

    def test_stale_owned_links_are_replaced_and_series_groups_kept(self):
        body = ("## 🕸️ Knowledge Graph\n\n*intro*\n\n"
                "**Campaign hub:** [[Epic Quest: The Campaign]] **Level hub:** [[Level 0001 - Old Name]] "
                "**Requires:** [[Alpha (old title)]] **Previous:** [[Alpha]] "
                "**Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]\n")
        new, unresolved = kg.rebuild(FM, body, self.index)
        line = [l for l in new.split("\n") if l.startswith("**")][0]
        self.assertTrue(line.startswith("**Campaign hub:** [[Epic Quest: The Campaign]] "))
        self.assertIn("**Level hub:** [[Level 0001 (1) - Web Fundamentals]]", line)
        self.assertIn("**Prerequisites:** [[Alpha: The First Quest]]", line)
        self.assertNotIn("Requires", line)
        self.assertIn("**Previous:** [[Alpha: The First Quest]]", line)   # repaired by name
        self.assertIn("**Unlocks:** [[Beta: The Second Quest]]", line)    # added from data
        self.assertTrue(line.endswith("**Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]"))
        self.assertEqual(unresolved, [])

    def test_unrepairable_series_link_is_reported(self):
        body = "## 🕸️ Knowledge Graph\n\n**Next:** [[Nothing Like This]]\n"
        _, unresolved = kg.rebuild(FM, body, self.index)
        self.assertEqual(unresolved, ["Nothing Like This"])

    def test_idempotent(self):
        once, _ = kg.rebuild(FM, "## 🎯 Quest Objectives\n\nx\n", self.index)
        twice, _ = kg.rebuild(FM, once, self.index)
        self.assertEqual(once, twice)


if __name__ == "__main__":
    unittest.main(verbosity=1)
