#!/usr/bin/env python3
"""
quest_registry.py — Single source of truth for the IT-Journey quest framework.

Everything taxonomy- and schema-related is defined here exactly once. All quest
tooling (validators, network builder, data/navigation generators, scaffolder)
and — via the generated ``_data/quests/*.yml`` files — every Jekyll layout import
from this module so the framework cannot drift.

What lives here:
  * Level taxonomy   — LEVEL_ORDER, TIERS, LEVELS, TIER_EMOJI, per-level icons
  * Controlled vocab — QUEST_TYPES, FM_CONTENT_TYPES, DIFFICULTIES, SKILL_FOCUS,
                       LEARNING_STYLE
  * Frontmatter schema — REQUIRED_FIELDS, OPTIONAL_FIELDS and the nested sub-key
                       contracts for prerequisites / rewards / quest_dependencies
  * Body skeleton    — SECTIONS, SECTION_ALIASES, SKELETON_PROFILES and the
                       heading_key() / section_for_heading() accessors
  * Collection rules — SKIP_SUBDIRS, SKIP_STEMS, is_quest(), is_scored()
  * Routing          — canonical permalink helpers + slug rules + regexes

Tier model is 4 tiers (Apprentice / Adventurer / Warrior / Master). There is NO
"Legend" tier; level 1111 belongs to Master. The 👑 emoji is reserved for the
epic_quest quest-type icon and must never be used as a tier emoji.
"""

from __future__ import annotations

import re

# ─────────────────────────────────────────────────────────────────────────────
# Level taxonomy
# ─────────────────────────────────────────────────────────────────────────────

# Ordered list of all binary level codes (decimal 0–15).
LEVEL_ORDER = [
    "0000", "0001", "0010", "0011",
    "0100", "0101", "0110", "0111",
    "1000", "1001", "1010", "1011",
    "1100", "1101", "1110", "1111",
]

# Tier groupings (4 tiers — no Legend tier).
TIERS = {
    "Apprentice": ["0000", "0001", "0010", "0011"],
    "Adventurer": ["0100", "0101", "0110", "0111"],
    "Warrior":    ["1000", "1001", "1010", "1011"],
    "Master":     ["1100", "1101", "1110", "1111"],
}

# Tier emoji prefixes. 👑 is intentionally absent — it is the epic_quest icon.
TIER_EMOJI = {
    "Apprentice": "🌱",
    "Adventurer": "⚔️",
    "Warrior":    "🔥",
    "Master":     "⚡",
}

# Canonical level metadata. ``theme`` and ``icon`` (a Bootstrap Icons class) are
# the only per-level strings; everything else (tier emoji, XP) is derived.
LEVELS = {
    "0000": {"theme": "Foundation & Init World",        "tier": "Apprentice", "decimal": 0,  "xp_range": "0-250",    "icon": "bi-emoji-sunglasses"},
    "0001": {"theme": "Web Fundamentals",               "tier": "Apprentice", "decimal": 1,  "xp_range": "250-500",  "icon": "bi-feather"},
    "0010": {"theme": "Terminal Mastery",               "tier": "Apprentice", "decimal": 2,  "xp_range": "500-750",  "icon": "bi-terminal"},
    "0011": {"theme": "AI-Assisted Development",        "tier": "Apprentice", "decimal": 3,  "xp_range": "750-1000", "icon": "bi-stars"},
    "0100": {"theme": "Frontend & Containers",          "tier": "Adventurer", "decimal": 4,  "xp_range": "1000-1500","icon": "bi-box-seam"},
    "0101": {"theme": "CI/CD & DevOps",                 "tier": "Adventurer", "decimal": 5,  "xp_range": "1500-2000","icon": "bi-rocket-takeoff"},
    "0110": {"theme": "Database Mastery",               "tier": "Adventurer", "decimal": 6,  "xp_range": "2000-2500","icon": "bi-database"},
    "0111": {"theme": "API Development",                "tier": "Adventurer", "decimal": 7,  "xp_range": "2500-3000","icon": "bi-cloud-arrow-up"},
    "1000": {"theme": "Cloud Computing",                "tier": "Warrior",    "decimal": 8,  "xp_range": "3000-3750","icon": "bi-cloud"},
    "1001": {"theme": "Kubernetes Orchestration",       "tier": "Warrior",    "decimal": 9,  "xp_range": "3750-4500","icon": "bi-grid-3x3-gap"},
    "1010": {"theme": "Monitoring & Observability",     "tier": "Warrior",    "decimal": 10, "xp_range": "4500-5250","icon": "bi-graph-up"},
    "1011": {"theme": "Security & Compliance",          "tier": "Warrior",    "decimal": 11, "xp_range": "5250-6000","icon": "bi-shield-lock"},
    "1100": {"theme": "Data Engineering",               "tier": "Master",     "decimal": 12, "xp_range": "6000-7000","icon": "bi-diagram-3"},
    "1101": {"theme": "Machine Learning & AI",          "tier": "Master",     "decimal": 13, "xp_range": "7000-8000","icon": "bi-cpu"},
    "1110": {"theme": "Architecture & Design Patterns", "tier": "Master",     "decimal": 14, "xp_range": "8000-9000","icon": "bi-building-gear"},
    "1111": {"theme": "Leadership & Innovation",        "tier": "Master",     "decimal": 15, "xp_range": "9000+",    "icon": "bi-trophy"},
}

# ─────────────────────────────────────────────────────────────────────────────
# Controlled vocabularies
# ─────────────────────────────────────────────────────────────────────────────

# Playable quest types (the value of the ``quest_type`` frontmatter field).
QUEST_TYPES = ["main_quest", "side_quest", "epic_quest", "bonus_quest"]

# Quest-type display icons. 👑 = epic_quest (NOT a tier).
QUEST_TYPE_EMOJI = {
    "main_quest":  "🗡️",
    "side_quest":  "⚔️",
    "epic_quest":  "👑",
    "bonus_quest": "🎁",
}

# fmContentType discriminates what a page IS. Only ``quest`` enters quest
# collections / scoring / the network graph; the rest are support content.
FM_CONTENT_TYPES = ["quest", "documentation", "template", "codex"]

# Difficulty enum — emoji-prefixed, the one vocabulary already consistent across
# content, templates and validator.
DIFFICULTIES = ["🟢 Easy", "🟡 Medium", "🔴 Hard", "⚔️ Epic"]

# Lower-cased keyword → canonical difficulty, for normalization of legacy values.
DIFFICULTY_BY_KEY = {
    "easy":   "🟢 Easy",
    "medium": "🟡 Medium",
    "hard":   "🔴 Hard",
    "epic":   "⚔️ Epic",
}

# skill_focus controlled vocabulary (data-engineering, not data-science).
SKILL_FOCUS = [
    "frontend", "backend", "fullstack", "devops", "security",
    "data-engineering", "cloud", "infrastructure", "ai-ml",
]

# learning_style controlled vocabulary.
LEARNING_STYLE = [
    "hands-on", "conceptual", "project-based",
    "problem-solving", "guided-tutorial", "exploratory",
]

# ─────────────────────────────────────────────────────────────────────────────
# Environment matrix — the axes a quest can vary its instructions along
# ─────────────────────────────────────────────────────────────────────────────
# Quests are written for a learner on a MACHINE: an OS, a shell, an editor, a
# package manager. Historically each quest hard-coded that as four prose sections
# ("🍎 macOS Kingdom Path", "🪟 Windows Empire Path", …) which a reader had to
# scroll past and a validator had to guess at. These axes make the same
# information DATA: declared in frontmatter, rendered as a visible control the
# reader configures, and consumed by the testing framework to decide which steps
# apply to the environment under test.
#
# `default_for` marks the option auto-selected once the reader's OS is known, so
# a first-time visitor lands on instructions that already match their machine.
ENVIRONMENT_AXES = {
    "os": {
        "label": "Operating system", "icon": "bi-laptop", "detectable": True,
        "options": [
            {"value": "macos",   "label": "macOS",          "icon": "🍎"},
            {"value": "windows", "label": "Windows",        "icon": "🪟"},
            {"value": "linux",   "label": "Linux",          "icon": "🐧"},
            {"value": "cloud",   "label": "Cloud / Container", "icon": "☁️"},
        ],
    },
    "shell": {
        "label": "Shell", "icon": "bi-terminal", "detectable": False,
        "options": [
            {"value": "zsh",        "label": "zsh",        "icon": "⚡", "default_for": ["macos"]},
            {"value": "bash",       "label": "bash",       "icon": "🐚", "default_for": ["linux", "cloud"]},
            {"value": "powershell", "label": "PowerShell", "icon": "💠", "default_for": ["windows"]},
            {"value": "fish",       "label": "fish",       "icon": "🐟"},
        ],
    },
    "editor": {
        "label": "Editor", "icon": "bi-code-square", "detectable": False,
        "options": [
            {"value": "vscode",    "label": "VS Code", "icon": "🔵", "default_for": ["macos", "windows", "linux", "cloud"]},
            {"value": "vim",       "label": "Vim",     "icon": "🟩"},
            {"value": "nano",      "label": "nano",    "icon": "📝"},
            {"value": "jetbrains", "label": "JetBrains", "icon": "🟧"},
        ],
    },
    "pkg": {
        "label": "Package manager", "icon": "bi-box", "detectable": False,
        "options": [
            {"value": "brew",   "label": "Homebrew", "icon": "🍺", "default_for": ["macos"]},
            {"value": "apt",    "label": "apt",      "icon": "📦", "default_for": ["linux"]},
            {"value": "winget", "label": "winget",   "icon": "🧰", "default_for": ["windows"]},
            {"value": "choco",  "label": "Chocolatey", "icon": "🍫"},
            {"value": "none",   "label": "None / preinstalled", "icon": "➖", "default_for": ["cloud"]},
        ],
    },
}

# Axis order for rendering the environment control.
ENVIRONMENT_AXIS_ORDER = ["os", "shell", "editor", "pkg"]

# Frontmatter sub-keys of the optional ``environment:`` block.
ENVIRONMENT_KEYS = ["os", "shell", "editor", "pkg", "variables", "requires"]

# Variables a quest may parameterize its commands with. The reader edits these in
# the environment control and every rendered snippet follows; the testing
# framework substitutes the same values, so page and sandbox never disagree.
ENVIRONMENT_VARIABLES = {
    "project_dir": {
        "label": "Project folder", "default": "quest-project",
        "help": "Where this quest's files are created, under your home directory.",
    },
}

# ── Platform headings ────────────────────────────────────────────────────────
# One rule decides whether a heading opens a per-platform path. The page control
# (assets/js/quest-env.js mirrors it), the frontmatter migration (env_migrate.py)
# and the step planner (quest_steps.py) all follow it, so the reader, the
# generated data and the sandbox agree on which steps belong to which machine.
#
# A heading opens a path only when it is written as a platform label:
#
#   "🍎 macOS Kingdom Path", "🪟 Windows — Winget", "🐧 Linux (Ubuntu/Debian)"
#       it starts with the platform's name, then ends or goes on after a
#       separator (the realm word and "Path" may sit in between);
#   "🍎 Find Your Address on macOS"       an h3 or h4 that ends "on <name>";
#   "Configure Terminal App (macOS)"      an h3 or h4 that ends "(<name> …)".
#
# A heading that only mentions a platform is content for every reader:
# "Chapter 1: Images vs Containers", "Knowledge Check: Time and Windows",
# "1. Windows" in a comparison, "Enabling Windows Subsystem for Linux".
# Matching on the mention alone hid whole chapters from readers and from the
# sandbox, which is why the rule is this narrow. `realm` is the fantasy word the
# platform section's path headings carry.
PLATFORM_LABELS = {
    "macos":   {"names": ["macos", "mac os"], "realm": "kingdom"},
    "windows": {"names": ["windows"],         "realm": "empire"},
    "linux":   {"names": ["linux"],           "realm": "territory"},
    "cloud":   {"names": ["cloud"],           "realm": "realms"},
}
# After the name: the end of the heading, or a separator. A hyphen separates only
# after a space, so "Linux-based images" is not a label.
PLATFORM_LABEL_SEPARATORS = "\u2014\u2013:(/,"   # em dash, en dash, colon, "(", "/", ","
# "on <name>" and "(<name> …)" are how a step inside a chapter names its
# platform. Cloud is a topic far more often than a machine, so only the label
# form counts for it.
PLATFORM_SUFFIX_FORMS = ("macos", "windows", "linux")


def _platform_label_res():
    out = []
    for os_value, spec in PLATFORM_LABELS.items():
        for name in spec["names"]:
            n = re.escape(name)
            start = re.compile(
                rf"^{n}(?: {spec['realm']})?(?: path)?"
                rf"(?:\s*$|\s*[{PLATFORM_LABEL_SEPARATORS}]|\s+-)")
            ends = None
            if os_value in PLATFORM_SUFFIX_FORMS:
                ends = re.compile(rf"(?:\bon {n}|\({n}\b[^()]*\))$")
            out.append((os_value, re.compile(rf"\b{n}\b"), start, ends))
    return out


_PLATFORM_LABEL_RES = _platform_label_res()
_HEADING_MARKUP_RE = re.compile(r"[*_`]")


def platform_for_heading(text: str, level: int = 3) -> str:
    """The platform a heading opens a path for; "" when it is for every reader.

    ``text`` is the heading without its ``#`` marks and ``level`` its depth (2-4).
    See PLATFORM_LABELS for the rule. A heading that names two platforms
    ("Windows Subsystem for Linux", "macOS / Linux") belongs to neither.
    """
    plain = _HEADING_MARKUP_RE.sub("", text or "").lower()
    plain = re.sub(r"\s+", " ", plain).strip().rstrip(" :.!?#")
    label = re.sub(r"^[^a-z0-9]+", "", plain)
    named = {os_value for os_value, mention, _, _ in _PLATFORM_LABEL_RES if mention.search(plain)}
    if len(named) != 1:
        return ""
    for os_value, _, start, ends in _PLATFORM_LABEL_RES:
        if start.match(label):
            return os_value
        if ends is not None and level >= 3 and ends.search(plain):
            return os_value
    return ""


def env_options(axis: str) -> list:
    """Option values for one environment axis ([] for an unknown axis)."""
    return [o["value"] for o in ENVIRONMENT_AXES.get(axis, {}).get("options", [])]


def env_default(axis: str, os_value: str):
    """The option an axis defaults to for a given OS (None when undecided)."""
    for opt in ENVIRONMENT_AXES.get(axis, {}).get("options", []):
        if os_value in (opt.get("default_for") or []):
            return opt["value"]
    return None


# ─────────────────────────────────────────────────────────────────────────────
# Frontmatter schema
# ─────────────────────────────────────────────────────────────────────────────
# Required fields every published quest must carry. ``layout`` and ``author``
# are typically supplied by _config.yml collection defaults, so validators
# should treat a config-default as satisfying the requirement.
REQUIRED_FIELDS = [
    "title", "description", "date", "level", "difficulty",
    "estimated_time", "quest_type", "permalink", "layout",
    "fmContentType", "keywords", "author",
]

# Recommended-but-optional scalar fields.
OPTIONAL_FIELDS = [
    "lastmod", "categories", "tags", "excerpt", "sub_title", "preview",
    "primary_technology", "skill_focus", "learning_style", "quest_series",
    "draft", "comments", "walkthrough_video", "environment",
]

# Structured-optional fields with one canonical shape each.
PREREQUISITES_KEYS = ["knowledge_requirements", "system_requirements", "skill_level_indicators"]
REWARDS_KEYS = ["badges", "skills_unlocked", "progression_points", "unlocks_features"]
QUEST_DEPENDENCIES_KEYS = ["required_quests", "recommended_quests", "unlocks_quests"]
# walkthrough_video: the published, CI-recorded walkthrough of this quest.
# WRITTEN by the quest-video lane (scripts/quest/video_manifest.py apply);
# rendered by _includes/quest/quest-video.html. `provider` is youtube-only today.
WALKTHROUGH_VIDEO_KEYS = ["provider", "id", "url", "recorded", "run_url"]

# Fields retired from the canonical schema (migrate then drop). Kept here so the
# normalizer and validator know what to strip / migrate.
RETIRED_FIELDS = [
    "quest_relationships", "quest_mapping", "learning_paths",
    "related_quests", "snippet", "sub-title",
]

# verified: the record of the last time the quest was run as written (ADR 0003,
# decision D7). Written by whoever verified it; rendered as the "verified" badge.
#   date        ISO date of the run
#   by          who or what ran it (a person, "quest-walker", a workflow)
#   environment the OS / shell the run used (matches the `environment:` axes)
#   versions    tool → version actually used, e.g. {git: "2.43.0", python: "3.12"}
#   run_url     optional link to the CI run or evidence
VERIFIED_KEYS = ["date", "by", "environment", "versions", "run_url"]
VERIFIED_REQUIRED_KEYS = ["date", "by"]

# ─────────────────────────────────────────────────────────────────────────────
# Figures — images embedded in a quest body (ADR 0003, D5 and D6)
# ─────────────────────────────────────────────────────────────────────────────
# A quest's figures live in FIGURE_ROOT/<level>/<slug>/ (an epic hub in codex/
# uses its `level` too). The rules are in docs/quests/SCREENSHOTS.md and are
# enforced by scripts/quest/quest_figures.py (make quest-assets-check).
FIGURE_ROOT = "assets/images/quests"
FIGURE_FORMATS = ("webp", "svg")          # what a captured or authored figure may be
FIGURE_MAX_BYTES = 150_000                # one image
QUEST_FIGURES_MAX_BYTES = 1_500_000       # all of one quest's images (ten at the per-image cap)
FIGURE_MAX_EDGE = 1600                    # long edge, in pixels
# Where a figure came from. `vendor` images are copied unmodified from openly
# licensed documentation, so they keep their original format and are credited.
FIGURE_CLASSES = ("captured", "authored", "vendor")
FIGURE_NAME_RE = re.compile(r"^\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.[a-z0-9]+$")

# ─────────────────────────────────────────────────────────────────────────────
# Body skeleton — the canonical, ordered H2 sections of a quest (ADR 0003, D2)
# ─────────────────────────────────────────────────────────────────────────────
# The ONE definition of a quest body's shape. The validator reports against it,
# the normalizer renames legacy headings to it, and the template, the scaffolder
# and quest.instructions.md are written from it.
#
# A section has an id, its canonical heading (emoji + title) and the legacy
# titles it replaces. Titles are compared after heading_key(): emoji and
# punctuation stripped, whitespace collapsed, lower-cased.
SECTIONS = {
    "legend":          {"emoji": "📖", "title": "The Legend Behind This Quest"},
    "objectives":      {"emoji": "🎯", "title": "Quest Objectives"},
    "prerequisites":   {"emoji": "🗺️", "title": "Quest Prerequisites"},
    "platform":        {"emoji": "🌍", "title": "Choose Your Adventure Platform"},
    "chapter":         {"emoji": "🧙‍♂️", "title": "Chapter"},  # "Chapter N: <title>", repeats
    "challenges":      {"emoji": "🎮", "title": "Mastery Challenges"},
    "rewards":         {"emoji": "🏆", "title": "Quest Rewards & Achievements"},
    "next":            {"emoji": "🗺️", "title": "Next Steps in Your Journey"},
    "resources":       {"emoji": "📚", "title": "Resources"},
    "checklist":       {"emoji": "🤝", "title": "Quest Completion Checklist"},
    "knowledge_graph": {"emoji": "🕸️", "title": "Knowledge Graph"},
    # Epic campaign hubs (pages/_quests/codex/, quest_type: epic_quest).
    "metadata":        {"emoji": "📜", "title": "Quest Metadata"},
    "campaign":        {"emoji": "🧭", "title": "The Shape of the Campaign"},
    "chapters_index":  {"emoji": "📖", "title": "The Chapters"},
    "boss_gate":       {"emoji": "🐉", "title": "The Boss Gate"},
    "network":         {"emoji": "🔍", "title": "Quest Network"},
    # Bashcrawl chambers (a walkthrough wrapped around the embedded game).
    "play":            {"emoji": "🕹️", "title": "Play This Chamber"},
    "cheatsheet":      {"emoji": "⚡", "title": "Command Cheatsheet"},
    "walkthrough":     {"emoji": "🗺️", "title": "Walkthrough"},
    "pitfalls":        {"emoji": "💡", "title": "Common Pitfalls"},
}

# Legacy titles folded into each section, as heading_key() values. This is the
# rename map `normalize-quest-headings.py` applies; add a title here, never in a
# second place.
SECTION_ALIASES = {
    "prerequisites": ["prerequisites", "prerequisites & preparation"],
    "platform": ["choose your platform", "choose your platform realm"],
    "challenges": [
        "mastery challenge", "implementation challenge", "implementation challenges",
        "quest implementation challenges",
    ],
    "rewards": [
        "rewards", "quest rewards", "rewards & progression", "rewards and progression",
        "quest rewards and achievements",
    ],
    "next": [
        "next steps", "next adventures", "your next epic adventures",
        "continue your journey",
    ],
    "resources": [
        "resource codex", "quest resource codex", "resource library",
        "references & resources", "external resources", "additional resources",
    ],
    "checklist": [
        "quest validation", "quest completion validation", "validation",
        "quest validation checklist", "validation & knowledge checks",
    ],
}

# H2 titles that count as a chapter even though they are not named "Chapter N".
# They satisfy the "at least one chapter" rule and are never renamed.
CHAPTER_LIKE_RE = re.compile(r"^(chapter|part|phase|step|stage|act|lesson|module)\s+\d+\b")

# A skeleton profile is the ordered list of sections for one kind of page:
#   (section id, rule[, heading override])
# rule: required | conditional | recommended | optional.
#   conditional — required only when the page needs it (platform: when the
#   `environment.os` list has more than one OS).
# A heading override keeps a profile's own wording for a shared section, so the
# normalizer leaves it alone.
SKELETON_PROFILES = {
    # main_quest (and any quest type without a profile of its own)
    "quest": [
        ("legend", "optional"),
        ("objectives", "required"),
        ("prerequisites", "required"),
        ("platform", "conditional"),
        ("chapter", "required"),
        ("challenges", "required"),
        ("rewards", "optional"),
        ("next", "optional"),
        ("resources", "required"),
        ("checklist", "required"),
        ("knowledge_graph", "optional"),
    ],
    # side_quest and bonus_quest: shorter, no challenge ladder required
    "side": [
        ("legend", "optional"),
        ("objectives", "required"),
        ("prerequisites", "required"),
        ("platform", "conditional"),
        ("chapter", "required"),
        ("challenges", "optional"),
        ("rewards", "optional"),
        ("next", "optional"),
        ("resources", "required"),
        ("checklist", "required"),
        ("knowledge_graph", "optional"),
    ],
    # epic campaign hub: a map of chapters that live on the level hubs. Two
    # layouts are in use, so this profile checks presence, not order (see
    # UNORDERED_PROFILES).
    "epic_hub": [
        ("legend", "optional"),
        ("metadata", "optional"),
        ("objectives", "required"),
        ("prerequisites", "optional"),
        ("platform", "optional"),
        ("campaign", "optional"),
        ("chapters_index", "required"),
        ("boss_gate", "optional"),
        ("network", "optional"),
        ("rewards", "optional", "🎁 Rewards & Progression"),
        ("next", "optional", "🔮 Next Adventures"),
        ("resources", "required", "📚 Resource Codex"),
        ("checklist", "optional", "🤝 Campaign Completion Checklist"),
        ("knowledge_graph", "optional"),
    ],
    # Bashcrawl chamber: play, then a walkthrough
    "chamber": [
        ("play", "recommended"),
        ("objectives", "required"),
        ("prerequisites", "required"),
        ("cheatsheet", "recommended"),
        ("walkthrough", "required"),
        ("pitfalls", "optional"),
        ("checklist", "required", "✅ Validation"),
        ("next", "optional", "➡️ Next Steps"),
        ("resources", "required", "📚 External Resources"),
        ("knowledge_graph", "optional"),
    ],
}

# Profiles whose sections may appear in any order.
UNORDERED_PROFILES = {"epic_hub"}

# Titles matched by pattern and accepted as written (the count in a hub's
# "The Campaign — Seven Chapters" changes from campaign to campaign).
SECTION_PATTERNS = {
    "epic_hub": {
        "chapters_index": re.compile(r"^the campaign\b.*\b(chapters?|acts?)$"),
        "boss_gate": re.compile(r"^the boss gates?$"),  # a two-exam campaign has two
    },
}

# ─────────────────────────────────────────────────────────────────────────────
# Collection rules
# ─────────────────────────────────────────────────────────────────────────────
# Subdirectories under pages/_quests/ that never contain scored quests.
SKIP_SUBDIRS = {"templates", "docs", "inventory"}

# Subdirectories whose quests the tier-1 validator does not score YET. This is
# transitional: a directory leaves the set once its quests pass, and the set is
# meant to end up empty (quest overhaul plan, P0.8).
UNSCORED_SUBDIRS: set = set()

# File stems (any directory) that are not quests.
SKIP_STEMS = {"home", "README", "QUEST_BUILD_PLAN", "NETWORK_REPORT"}

# ─────────────────────────────────────────────────────────────────────────────
# Regexes
# ─────────────────────────────────────────────────────────────────────────────
LEVEL_RE = re.compile(r"^[01]{4}$")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
# estimated_time: "N minutes", "N-M minutes", "N hours", "N-M hours".
ESTIMATED_TIME_RE = re.compile(r"^\d+(?:-\d+)?\s+(?:minutes?|hours?)$")
# primary_technology: a slug starting with a letter (rejects corrupted numerics).
PRIMARY_TECH_RE = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
PLACEHOLDER_MARKER = "Placeholder (Content to be developed)"
PLACEHOLDER_TOKEN_RE = re.compile(r"\[(?:technology|advanced topic|specific[^\]]*|real-world[^\]]*)\]", re.IGNORECASE)


# ─────────────────────────────────────────────────────────────────────────────
# Derived accessors
# ─────────────────────────────────────────────────────────────────────────────

def tier_of(level: str) -> str | None:
    """Return the tier name for a level code, or None if unknown."""
    meta = LEVELS.get(level)
    return meta["tier"] if meta else None


def tier_emoji_of(level: str) -> str:
    """Return the tier emoji for a level code (empty string if unknown)."""
    tier = tier_of(level)
    return TIER_EMOJI.get(tier, "") if tier else ""


def theme_of(level: str) -> str:
    return LEVELS.get(level, {}).get("theme", "Unknown")


def is_valid_level(level: str) -> bool:
    return level in LEVELS


# ─────────────────────────────────────────────────────────────────────────────
# Skeleton accessors
# ─────────────────────────────────────────────────────────────────────────────
_HEADING_STRIP_RE = re.compile(r"[^\w\s&/-]", re.UNICODE)
_CHAPTER_RE = re.compile(r"^chapter\s+(\d+)\b")
# The canonical chapter heading: an emoji, then "Chapter 3: A Title". 🧙‍♂️ is the
# default; a chapter may keep an emoji of its own ("🔐 Chapter 3: Secrets").
CHAPTER_HEADING_RE = re.compile(r"^[^\w\s]\S* Chapter \d+: \S", re.UNICODE)


def heading_key(text: str) -> str:
    """Comparison key for a heading: emoji and punctuation dropped, lower-cased.

    "🎁 Rewards & Progression" and "Rewards & progression:" share one key, so a
    heading matches its section whatever emoji or trailing colon it carries.
    """
    key = _HEADING_STRIP_RE.sub(" ", text or "")
    return re.sub(r"\s+", " ", key).strip().lower()


def skeleton_profile(fm: dict, path=None) -> str:
    """Which SKELETON_PROFILES entry governs a page."""
    parts = set(str(path).replace("\\", "/").split("/")) if path else set()
    quest_type = (fm or {}).get("quest_type")
    if "bashcrawl" in parts:
        return "chamber"
    if quest_type == "epic_quest" and "codex" in parts:
        return "epic_hub"
    if quest_type in ("side_quest", "bonus_quest"):
        return "side"
    return "quest"


def profile_sections(profile: str) -> list:
    """Section ids of a profile, in canonical order."""
    return [entry[0] for entry in SKELETON_PROFILES.get(profile, SKELETON_PROFILES["quest"])]


def section_rule(section_id: str, profile: str = "quest") -> str:
    """required | conditional | recommended | optional ('' if not in the profile)."""
    for entry in SKELETON_PROFILES.get(profile, SKELETON_PROFILES["quest"]):
        if entry[0] == section_id:
            return entry[1]
    return ""


def canonical_heading(section_id: str, profile: str = "quest") -> str:
    """The canonical H2 text (emoji + title) of a section in a profile.

    For "chapter" this is only the default stem ("🧙‍♂️ Chapter"); a real chapter
    heading is "<emoji> Chapter N: <title>" (see CHAPTER_HEADING_RE).
    """
    for entry in SKELETON_PROFILES.get(profile, []):
        if entry[0] == section_id and len(entry) > 2:
            return entry[2]
    section = SECTIONS[section_id]
    return f"{section['emoji']} {section['title']}"


def section_for_heading(text: str, profile: str = "quest"):
    """Map an H2 title to ``(section_id, is_canonical)``; ``(None, False)`` if it
    belongs to no section of the profile.

    ``is_canonical`` is False for a legacy title, a wrong emoji or a chapter
    heading that is not in the "<emoji> Chapter N: <title>" form — the cases the
    normalizer rewrites.
    """
    text = (text or "").strip()
    key = heading_key(text)
    ids = profile_sections(profile)
    if "chapter" in ids:
        if _CHAPTER_RE.match(key):
            return "chapter", bool(CHAPTER_HEADING_RE.match(text))
        if CHAPTER_LIKE_RE.match(key):
            return "chapter", True  # "Phase 2: …" is accepted as written
    for section_id in ids:
        if section_id == "chapter":
            continue
        canon = canonical_heading(section_id, profile)
        if key == heading_key(canon):
            return section_id, text == canon
    for section_id, pattern in SECTION_PATTERNS.get(profile, {}).items():
        if pattern.match(key):
            return section_id, True
    for section_id in ids:
        if section_id == "chapter":
            continue
        if key == heading_key(SECTIONS[section_id]["title"]) or key in SECTION_ALIASES.get(section_id, []):
            return section_id, False
    return None, False


# ─────────────────────────────────────────────────────────────────────────────
# Content-set predicates
# ─────────────────────────────────────────────────────────────────────────────

def is_quest(fm: dict) -> bool:
    """True if a frontmatter dict represents a playable quest page."""
    return isinstance(fm, dict) and fm.get("fmContentType") == "quest"


def is_draft(fm: dict) -> bool:
    """True if a quest is marked draft (draft: true)."""
    return bool(fm.get("draft")) is True and fm.get("draft") not in (False, "false", "False", None)


def is_scored(fm: dict) -> bool:
    """True if a quest should be quality-scored and gated (published quests)."""
    return is_quest(fm) and not is_draft(fm)


def has_placeholder_marker(body: str) -> bool:
    """True if a quest body still contains placeholder scaffolding."""
    if not body:
        return False
    return PLACEHOLDER_MARKER in body or bool(PLACEHOLDER_TOKEN_RE.search(body))


# ─────────────────────────────────────────────────────────────────────────────
# Routing helpers
# ─────────────────────────────────────────────────────────────────────────────

def canonical_level_permalink(level: str) -> str:
    """Return canonical permalink for a level hub: /quests/XXXX/"""
    return f"/quests/{level}/"


def canonical_quest_permalink(level: str, slug: str) -> str:
    """Return canonical permalink for a level quest: /quests/XXXX/slug/"""
    return f"/quests/{level}/{slug}/"


def canonical_permalink(slug: str, *, level: str | None = None,
                        quest_type: str = "main_quest",
                        content_type: str = "quest") -> str:
    """Return the canonical permalink for any quest-tree page.

    Routing model (side quests are flattened — no /side-quests/ segment):
        main_quest / side_quest / epic_quest  -> /quests/{level}/{slug}/
        bonus_quest                            -> /quests/codex/{slug}/
        fmContentType codex                    -> /quests/codex/{slug}/
        fmContentType documentation            -> /quests/docs/{slug}/
        fmContentType template                 -> /quests/templates/{slug}/
    """
    if content_type == "documentation":
        return f"/quests/docs/{slug}/"
    if content_type == "template":
        return f"/quests/templates/{slug}/"
    if content_type == "codex" or quest_type == "bonus_quest":
        return f"/quests/codex/{slug}/"
    if level and is_valid_level(level):
        return f"/quests/{level}/{slug}/"
    return f"/quests/{slug}/"


def slug_from_filename(filename: str) -> str:
    """Derive a URL slug from a quest markdown filename.

    Strips a leading date prefix (YYYY-MM-DD-) and the .md extension.
    """
    stem = filename[:-3] if filename.endswith(".md") else filename
    return re.sub(r"^\d{4}-\d{2}-\d{2}-", "", stem)


def slug_from_permalink(permalink: str) -> str:
    """Return the final slug segment of a permalink (no trailing slash)."""
    return permalink.strip("/").rsplit("/", 1)[-1]


def previous_level(level: str):
    idx = LEVEL_ORDER.index(level)
    return LEVEL_ORDER[idx - 1] if idx > 0 else None


def next_level(level: str):
    idx = LEVEL_ORDER.index(level)
    return LEVEL_ORDER[idx + 1] if idx < len(LEVEL_ORDER) - 1 else None


def level_title(level: str) -> str:
    """Return formatted title: 'Level XXXX - Theme Name'."""
    return f"Level {level} - {theme_of(level)}"


if __name__ == "__main__":
    print("Quest Registry — Level Metadata")
    print("=" * 60)
    for lvl in LEVEL_ORDER:
        meta = LEVELS[lvl]
        print(f"  {lvl} ({meta['decimal']:>2d}) | {TIER_EMOJI[meta['tier']]} {meta['tier']:<11s} "
              f"| {meta['xp_range']:>9s} | {meta['theme']}")
    print("=" * 60)
    print(f"Tiers: {', '.join(TIERS)} (no Legend tier — 1111 is Master)")
    print(f"Quest types: {', '.join(QUEST_TYPES)}")
    print(f"Difficulties: {', '.join(DIFFICULTIES)}")
    print(f"Required fields ({len(REQUIRED_FIELDS)}): {', '.join(REQUIRED_FIELDS)}")
    print("=" * 60)
    print("Body skeleton (quest profile)")
    for entry in SKELETON_PROFILES["quest"]:
        print(f"  {entry[1]:<12s} ## {canonical_heading(entry[0])}"
              f"{' N: <title>' if entry[0] == 'chapter' else ''}")
