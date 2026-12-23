#!/usr/bin/env python3
"""Unit tests for the quest body skeleton (registry data + quest_lib analysis).

Run:  python3 scripts/quest/test_skeleton.py
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import quest_lib as ql  # noqa: E402
import quest_registry as reg  # noqa: E402

CANONICAL_BODY = """*An opening hook.*

## 📖 The Legend Behind This Quest

Story.

## 🎯 Quest Objectives

- [ ] One

## 🗺️ Quest Prerequisites

- [ ] A terminal

## 🧙‍♂️ Chapter 1: First Steps

```bash
## this is a comment, not a heading
echo hello
```

```text
hello
```

## 🧙‍♂️ Chapter 2: Second Steps

More.

## 🎮 Mastery Challenges

Try it.

## 🏆 Quest Rewards & Achievements

Badges.

## 🗺️ Next Steps in Your Journey

Onward.

## 📚 Resources

- [Docs](https://example.com)

## 🤝 Quest Completion Checklist

- [ ] Done

## 🕸️ Knowledge Graph

Links.
"""


class HeadingKeyTests(unittest.TestCase):
    def test_emoji_and_punctuation_are_dropped(self):
        self.assertEqual(reg.heading_key("🎁 Rewards & Progression"), "rewards & progression")
        self.assertEqual(reg.heading_key("Rewards & progression:"), "rewards & progression")
        self.assertEqual(reg.heading_key("📜 The Campaign — Seven Chapters"),
                         "the campaign seven chapters")


class SectionForHeadingTests(unittest.TestCase):
    def test_canonical_heading_is_recognised(self):
        self.assertEqual(reg.section_for_heading("🎯 Quest Objectives"), ("objectives", True))

    def test_alias_maps_to_its_section(self):
        self.assertEqual(reg.section_for_heading("📚 Resource Codex"), ("resources", False))
        self.assertEqual(reg.section_for_heading("✅ Quest Validation"), ("checklist", False))

    def test_wrong_emoji_is_not_canonical(self):
        self.assertEqual(reg.section_for_heading("🎁 Quest Rewards & Achievements"),
                         ("rewards", False))

    def test_profile_override_keeps_its_own_wording(self):
        self.assertEqual(reg.section_for_heading("📚 Resource Codex", "epic_hub"),
                         ("resources", True))
        self.assertEqual(reg.section_for_heading("✅ Validation", "chamber"), ("checklist", True))

    def test_chapter_forms(self):
        self.assertEqual(reg.section_for_heading("🧙‍♂️ Chapter 3: A Title"), ("chapter", True))
        self.assertEqual(reg.section_for_heading("🔐 Chapter 3: Secrets"), ("chapter", True))
        self.assertEqual(reg.section_for_heading("Chapter 3: No Emoji"), ("chapter", False))
        self.assertEqual(reg.section_for_heading("Chapter 2 — Agent Health"), ("chapter", False))
        self.assertEqual(reg.section_for_heading("Phase 1: Setup"), ("chapter", True))

    def test_chapter_rewrite_keeps_an_existing_emoji(self):
        self.assertEqual(ql.canonical_chapter_heading("Chapter 2 — Agent Health"),
                         "🧙‍♂️ Chapter 2: Agent Health")
        self.assertEqual(ql.canonical_chapter_heading("🔐 Chapter 3 - Secrets"),
                         "🔐 Chapter 3: Secrets")
        self.assertEqual(ql.canonical_chapter_heading("🧙‍♂️ Chapter 1: Done"), "🧙‍♂️ Chapter 1: Done")

    def test_hub_boss_gate_singular_or_plural(self):
        self.assertEqual(reg.section_for_heading("🐉 The Boss Gates", "epic_hub"), ("boss_gate", True))
        self.assertEqual(reg.section_for_heading("🐉 The Boss Gate", "epic_hub"), ("boss_gate", True))

    def test_hub_campaign_heading_matches_by_pattern(self):
        self.assertEqual(reg.section_for_heading("📜 The Campaign — Ten Chapters", "epic_hub"),
                         ("chapters_index", True))

    def test_unknown_heading(self):
        self.assertEqual(reg.section_for_heading("🔁 Reproduce It"), (None, False))


class ProfileTests(unittest.TestCase):
    def test_profile_selection(self):
        self.assertEqual(reg.skeleton_profile({"quest_type": "main_quest"},
                                              "pages/_quests/0001/x.md"), "quest")
        self.assertEqual(reg.skeleton_profile({"quest_type": "side_quest"},
                                              "pages/_quests/0001/x.md"), "side")
        self.assertEqual(reg.skeleton_profile({"quest_type": "epic_quest"},
                                              "pages/_quests/codex/x.md"), "epic_hub")
        self.assertEqual(reg.skeleton_profile({"quest_type": "main_quest"},
                                              "pages/_quests/0000/bashcrawl/cellar.md"), "chamber")

    def test_every_profile_section_is_defined(self):
        for profile, entries in reg.SKELETON_PROFILES.items():
            for entry in entries:
                self.assertIn(entry[0], reg.SECTIONS, f"{profile}: {entry[0]}")
                self.assertIn(entry[1], ("required", "conditional", "recommended", "optional"))

    def test_aliases_do_not_collide(self):
        seen = {}
        for section_id, aliases in reg.SECTION_ALIASES.items():
            for alias in aliases:
                self.assertEqual(alias, reg.heading_key(alias), f"alias not normalized: {alias!r}")
                self.assertNotIn(alias, seen, f"{alias!r} is listed for two sections")
                seen[alias] = section_id


class HeadingScanTests(unittest.TestCase):
    def test_headings_inside_code_fences_are_ignored(self):
        texts = [h.text for h in ql.iter_headings(CANONICAL_BODY)]
        self.assertNotIn("this is a comment, not a heading", texts)
        self.assertEqual(texts[0], "📖 The Legend Behind This Quest")
        self.assertEqual(len(texts), 11)


class FenceTrackerTests(unittest.TestCase):
    def test_deeply_indented_fence_inside_a_block_is_content(self):
        body = ("```python\nPROMPT = \'\'\'\n        ```json\n        {}\n        ```\n\'\'\'\n```\n\n"
                "## Real Heading\n")
        self.assertEqual([h.text for h in ql.iter_headings(body)], ["Real Heading"])
        self.assertEqual([(b.lang, b.line) for b in ql.extract_code_blocks(body)], [("python", 1)])

    def test_fence_inside_a_list_item_opens_and_closes(self):
        body = "1. step\n\n   ```bash\n   ## a comment\n   ```\n\n## After\n"
        self.assertEqual([h.text for h in ql.iter_headings(body)], ["After"])

    def test_longer_fence_wraps_a_shorter_one(self):
        body = "````markdown\n```bash\necho hi\n```\n## inside\n````\n\n## Outside\n"
        self.assertEqual([h.text for h in ql.iter_headings(body)], ["Outside"])
        self.assertEqual(len(ql.extract_code_blocks(body)), 1)


class AnalyzeSkeletonTests(unittest.TestCase):
    def analyze(self, body, fm=None, path="pages/_quests/0001/x.md"):
        return ql.analyze_skeleton(fm or {"quest_type": "main_quest"}, body, path)

    def test_canonical_body_is_conformant(self):
        report = self.analyze(CANONICAL_BODY)
        self.assertTrue(report.conformant, report.as_dict())
        self.assertEqual(report.extra, [])

    def test_missing_required_section(self):
        body = CANONICAL_BODY.replace("## 📚 Resources", "## 🧩 Something Else")
        report = self.analyze(body)
        self.assertEqual(report.missing, ["resources"])
        self.assertEqual(report.extra, ["🧩 Something Else"])

    def test_alias_becomes_a_rename(self):
        body = CANONICAL_BODY.replace("## 📚 Resources", "## 📚 Resource Codex")
        report = self.analyze(body)
        self.assertEqual(report.renames, [("📚 Resource Codex", "📚 Resources")])
        self.assertEqual(report.missing, [])

    def test_chapter_heading_is_rewritten(self):
        body = CANONICAL_BODY.replace("## 🧙‍♂️ Chapter 2: Second Steps", "## Chapter 2 — Second Steps")
        report = self.analyze(body)
        self.assertEqual(report.renames,
                         [("Chapter 2 — Second Steps", "🧙‍♂️ Chapter 2: Second Steps")])

    def test_out_of_order_section(self):
        rewards = "## 🏆 Quest Rewards & Achievements\n\nBadges.\n\n"
        checklist = "## 🤝 Quest Completion Checklist"
        # Move the rewards section down so it follows Resources, which ranks later.
        body = CANONICAL_BODY.replace(rewards, "").replace(checklist, rewards + checklist)
        report = self.analyze(body)
        self.assertEqual(report.out_of_order, ["rewards"])
        self.assertEqual(report.missing, [])

    def test_platform_is_required_only_for_multi_os_quests(self):
        single = self.analyze(CANONICAL_BODY, {"quest_type": "main_quest",
                                               "environment": {"os": ["linux"]}})
        multi = self.analyze(CANONICAL_BODY, {"quest_type": "main_quest",
                                              "environment": {"os": ["linux", "macos"]}})
        self.assertNotIn("platform", single.missing)
        self.assertIn("platform", multi.missing)

    def test_side_quest_does_not_need_challenges(self):
        body = CANONICAL_BODY.replace("## 🎮 Mastery Challenges\n\nTry it.\n\n", "")
        self.assertIn("challenges", self.analyze(body).missing)
        self.assertNotIn("challenges", self.analyze(body, {"quest_type": "side_quest"}).missing)


class FigureAndOutputTests(unittest.TestCase):
    def test_figures_markdown_and_html(self):
        body = ('![A terminal](/assets/images/quests/0001/x/01-a.webp)\n\n'
                '<img src="/assets/images/quests/0001/x/02-b.webp" alt="A browser">\n\n'
                '```markdown\n![not an image](in-a-fence.png)\n```\n')
        figures = ql.extract_figures(body)
        self.assertEqual([f.src for f in figures],
                         ["/assets/images/quests/0001/x/01-a.webp",
                          "/assets/images/quests/0001/x/02-b.webp"])
        self.assertEqual([f.alt for f in figures], ["A terminal", "A browser"])
        self.assertTrue(figures[1].html)

    def test_figure_path_ignores_external_urls(self):
        self.assertIsNone(ql.figure_path("https://example.com/a.png"))
        self.assertIsNone(ql.figure_path("relative/a.png"))
        self.assertEqual(ql.figure_path("/assets/a.png"), ql.REPO_ROOT / "assets" / "a.png")

    def test_expected_output_detection(self):
        self.assertTrue(ql.shows_expected_output(CANONICAL_BODY))  # text fence right after bash
        self.assertTrue(ql.shows_expected_output("Run it.\n\nYou should see a green check.\n"))
        tree_only = "```text\nsrc/\n  app.py\n```\n"
        self.assertFalse(ql.shows_expected_output(tree_only))


if __name__ == "__main__":
    unittest.main(verbosity=1)
