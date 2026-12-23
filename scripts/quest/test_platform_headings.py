#!/usr/bin/env python3
"""Unit tests for the platform-heading rule (which headings open a per-OS path).

The rule is ``quest_registry.platform_for_heading``. The page control
(assets/js/quest-env.js) carries a copy, and the last test here runs that copy
on the same cases with Node, so the two cannot drift apart unnoticed.

Run:  python3 scripts/quest/test_platform_headings.py
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import env_migrate  # noqa: E402
import quest_lib as ql  # noqa: E402
import quest_registry as reg  # noqa: E402
import quest_steps  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
QUEST_ENV_JS = REPO_ROOT / "assets" / "js" / "quest-env.js"

# (heading text, level, platform). "" means the heading is for every reader.
CASES = [
    # The platform section's own path headings.
    ("🍎 macOS Kingdom Path", 3, "macos"),
    ("🪟 Windows Empire Path", 3, "windows"),
    ("🪟 Windows Empire Path (WSL)", 3, "windows"),
    ("🐧 Linux Territory Path", 3, "linux"),
    ("☁️ Cloud Realms Path", 3, "cloud"),
    ("☁️ Cloud / Container", 3, "cloud"),
    # Per-OS steps inside a chapter, written as a label.
    ("🍎 macOS", 4, "macos"),
    ("Mac OS", 3, "macos"),
    ("macOS:", 3, "macos"),
    ("🪟 Windows — Winget", 3, "windows"),
    ("🪟 Windows - Winget", 3, "windows"),
    ("**Windows** (PowerShell)", 4, "windows"),
    ("🐧 Linux (Ubuntu/Debian)", 4, "linux"),
    ("Linux — cron", 3, "linux"),
    ("🍎 macOS Kingdom", 3, "macos"),
    ("🍎 Find Your Address on macOS", 3, "macos"),
    ("🪟 Enable WSL2 on Windows", 3, "windows"),
    ("Configure Terminal App (macOS)", 4, "macos"),
    # A chapter is never a path because of a suffix.
    ("⏰ Chapter 2: Schedule It (macOS — launchd)", 2, ""),
    ("🧙‍♂️ Chapter 3: Docker on Windows", 2, ""),
    # Headings that only mention a platform: content for everyone.
    ("🧙‍♂️ Chapter 1: Images vs Containers - The Blueprint and the Building", 2, ""),
    ("🧙‍♂️ Chapter 1: IAM - The Keys to the Kingdom", 2, ""),
    ("🧙‍♂️ Chapter 2: Geography of the Cloud - Regions and Zones", 2, ""),
    ("🧰 Chapter 2: Forge Your Cloud Wand (CLI Install)", 2, ""),
    ("🔍 Knowledge Check: Time and Windows", 3, ""),
    ("1. **Windows**", 3, ""),
    ("6. **The Cloud Engineer (Mystic)**", 3, ""),
    ("🐧 Step 3: Install Linux Distribution", 3, ""),
    ("🚀 Windows Terminal Enhancement", 3, ""),
    ("☁️ Cloud & DevOps Fortress", 3, ""),
    ("Why Docker for Development?", 3, ""),
    ("Linux-Based Images", 3, ""),
    ("🪟 A Batch Spell for Windows", 3, ""),
    # A heading that names two platforms belongs to neither.
    ("🧙‍♂️ Chapter 2: Enabling Windows Subsystem for Linux", 2, ""),
    ("Install Windows Subsystem for Linux", 3, ""),
    ("🐧 Linux / macOS", 3, ""),
    ("Running Linux on Windows", 3, ""),
]

BODY = """Intro.

## 🌍 Choose Your Adventure Platform

### 🍎 macOS Kingdom Path

```bash
brew install git
```

### 🐧 Linux Territory Path

```bash
sudo apt install git
# ## 🪟 Windows is a comment here, not a heading
```

### ✅ Check your tools

```bash
git --version
```

## 🧙‍♂️ Chapter 1: Images vs Containers

```bash
docker run hello-world
```

### 🪟 Windows — Winget

```powershell
winget install Git.Git
```

#### Notes

Still the Windows step.

### Everyone again

```bash
echo done
```
"""


class PlatformForHeadingTests(unittest.TestCase):
    def test_cases(self):
        for text, level, expected in CASES:
            with self.subTest(heading=text):
                self.assertEqual(reg.platform_for_heading(text, level), expected)

    def test_every_os_option_has_a_label(self):
        self.assertEqual(sorted(reg.PLATFORM_LABELS), sorted(reg.env_options("os")))


class PlatformRegionTests(unittest.TestCase):
    def setUp(self):
        self.lines = BODY.split("\n")
        self.regions = ql.platform_regions(BODY)

    def region_of(self, needle: str) -> str:
        return self.regions[next(i for i, line in enumerate(self.lines) if needle in line)]

    def test_a_path_ends_at_the_next_heading_of_its_level(self):
        self.assertEqual(self.region_of("brew install git"), "macos")
        self.assertEqual(self.region_of("sudo apt install git"), "linux")
        self.assertEqual(self.region_of("git --version"), "")

    def test_a_heading_inside_a_fence_is_code(self):
        self.assertEqual(self.region_of("is a comment here"), "linux")

    def test_a_chapter_that_mentions_a_platform_is_for_everyone(self):
        self.assertEqual(self.region_of("docker run hello-world"), "")

    def test_a_deeper_heading_stays_in_its_path(self):
        self.assertEqual(self.region_of("winget install"), "windows")
        self.assertEqual(self.region_of("Still the Windows step."), "windows")
        self.assertEqual(self.region_of("echo done"), "")

    def test_paths_are_listed_in_registry_order(self):
        self.assertEqual(ql.platform_paths(BODY), ["macos", "windows", "linux"])


class ConsumerTests(unittest.TestCase):
    def test_migration_does_not_declare_a_platform_from_a_mention(self):
        body = "## 🧙‍♂️ Chapter 1: Docker Foundation\n\n### Why the Cloud?\n\n```bash\ndocker ps\n```\n"
        self.assertEqual(env_migrate.detect_os_paths(body), [])
        self.assertEqual(env_migrate.build_environment(body), {})

    def test_planner_walks_a_chapter_that_mentions_a_platform(self):
        chapters, platforms = quest_steps._context_map(BODY)
        lines = BODY.split("\n")
        docker = next(i for i, line in enumerate(lines) if "docker run" in line)
        self.assertEqual(platforms[docker], "")
        self.assertEqual(chapters[docker], "Chapter 1: Images vs Containers")
        apt = next(i for i, line in enumerate(lines) if "sudo apt" in line)
        self.assertEqual(platforms[apt], "linux")


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class PageScriptParityTests(unittest.TestCase):
    """assets/js/quest-env.js must classify every case as the registry does."""

    def test_page_script_agrees_with_the_registry(self):
        src = QUEST_ENV_JS.read_text(encoding="utf-8")
        start = src.index("  var PLATFORM_LABELS = [")
        end = src.index("  // ---- state ----")
        program = (
            "const cases = JSON.parse(process.argv[1]);\n"
            "const platformForHeading = new Function("
            + json.dumps(src[start:end] + "\nreturn platformForHeading;")
            + ")();\n"
            "console.log(JSON.stringify(cases.map(c => platformForHeading(c[0], c[1]))));\n"
        )
        # The page reads a heading's rendered text, so emphasis marks are gone.
        plain = [[text.replace("*", "").replace("`", ""), level] for text, level, _ in CASES]
        done = subprocess.run(["node", "-e", program, json.dumps(plain)],
                              capture_output=True, text=True, check=True)
        got = json.loads(done.stdout)
        for (text, _, expected), actual in zip(CASES, got):
            with self.subTest(heading=text):
                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
