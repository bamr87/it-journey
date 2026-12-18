#!/usr/bin/env python3
"""
scaffold_quest.py — create a new draft quest from the canonical template.

    python3 scripts/quest/scaffold_quest.py 0110 sql-sorcery "SQL Sorcery" \
        --difficulty medium --time "45-60 minutes" --tech postgresql --skill backend

The template is ``pages/_quests/templates/main-quest-template.md``. Every value
written into the new file is checked against ``quest_registry`` first, so a
scaffold can never start life with a level, type, skill or time the validator
rejects. The quest is created with ``draft: true``; it stays a placeholder
until its bracketed tokens are replaced with real content.

Nothing is committed and nothing else is edited. ``generate-placeholder-quest.sh``
is a thin wrapper around this script.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import quest_lib as ql  # noqa: E402
import quest_registry as reg  # noqa: E402

TEMPLATE = ql.QUESTS_DIR / "templates" / "main-quest-template.md"
SCAFFOLD_TYPES = ["main_quest", "side_quest", "epic_quest"]


class ScaffoldError(ValueError):
    """A value the registry does not accept."""


def _yaml_single_quoted(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def _set_key(front: str, key: str, value: str) -> str:
    """Replace the scalar value of a top-level frontmatter key, keeping comments."""
    pattern = re.compile(rf"^{re.escape(key)}:.*$", re.MULTILINE)
    if not pattern.search(front):
        raise ScaffoldError(f"template has no '{key}:' line")
    return pattern.sub(lambda _m: f"{key}: {value}", front, count=1)


def validate_inputs(level: str, slug: str, title: str, difficulty: str, quest_type: str,
                    time: str, tech: str | None, skill: str | None) -> None:
    if not reg.is_valid_level(level):
        raise ScaffoldError(f"level {level!r} is not one of {', '.join(reg.LEVEL_ORDER)}")
    if not reg.SLUG_RE.match(slug):
        raise ScaffoldError(f"slug {slug!r} must be lowercase words joined by hyphens")
    if not title.strip():
        raise ScaffoldError("title is empty")
    if difficulty not in reg.DIFFICULTY_BY_KEY:
        raise ScaffoldError(f"difficulty must be one of {', '.join(reg.DIFFICULTY_BY_KEY)}")
    if quest_type not in SCAFFOLD_TYPES:
        raise ScaffoldError(
            f"type must be one of {', '.join(SCAFFOLD_TYPES)} "
            "(bonus quests and epic hubs live in codex/ and are forged, not scaffolded)")
    if not reg.ESTIMATED_TIME_RE.match(time):
        raise ScaffoldError(f"time {time!r} must look like '30-45 minutes' or '2-3 hours'")
    if tech and not reg.PRIMARY_TECH_RE.match(tech):
        raise ScaffoldError(f"tech {tech!r} must be a lowercase slug such as 'docker'")
    if skill and skill not in reg.SKILL_FOCUS:
        raise ScaffoldError(f"skill must be one of {', '.join(reg.SKILL_FOCUS)}")


def render(template: str, *, level: str, slug: str, title: str, difficulty: str = "easy",
           quest_type: str = "main_quest", time: str = "30-45 minutes",
           tech: str | None = None, skill: str | None = None,
           now: datetime | None = None, hub_title: str | None = None) -> str:
    """Return the text of a new quest built from ``template``."""
    validate_inputs(level, slug, title, difficulty, quest_type, time, tech, skill)
    match = re.match(r"^---\n(.*?)\n---\n(.*)\Z", template, re.DOTALL)
    if not match:
        raise ScaffoldError("template has no frontmatter block")
    front, body = match.group(1), match.group(2)
    stamp = (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%S.000Z")

    front = _set_key(front, "title", _yaml_single_quoted(title))
    front = _set_key(front, "description", _yaml_single_quoted(
        f"[One or two sentences, 120 to 160 characters, on what {title} teaches and why it matters.]"))
    front = _set_key(front, "date", f"'{stamp}'")
    front = _set_key(front, "lastmod", f"'{stamp}'")
    front = _set_key(front, "preview", f"/images/previews/{slug}.webp")
    front = _set_key(front, "level", f"'{level}'")
    front = _set_key(front, "difficulty", reg.DIFFICULTY_BY_KEY[difficulty])
    front = _set_key(front, "estimated_time", time)
    front = _set_key(front, "quest_type", quest_type)
    front = _set_key(front, "permalink", reg.canonical_quest_permalink(level, slug))
    front = front.replace("- 'XXXX'", f"- '{level}'")
    front = front.replace("- main_quest", f"- {quest_type}")
    front = front.replace("project_dir: quest-slug", f"project_dir: {slug}")
    if tech:
        front = front.replace("main-tech", tech)
    if skill:
        front = front.replace("skill_focus:\n- fullstack", f"skill_focus:\n- {skill}")

    body = body.replace("/assets/images/quests/XXXX/quest-slug/",
                        f"/assets/images/quests/{level}/{slug}/")
    body = body.replace("test/quest-solutions/<LEVEL>/<quest-slug>/",
                        f"test/quest-solutions/{level}/{slug}/")
    body = body.replace("/quests/XXXX/", f"/quests/{level}/")
    body = body.replace("[Quest Name]", title)
    body = body.replace("[[Level hub title]]", f"[[{hub_title or reg.level_title(level)}]]")
    return f"---\n{front}\n---\n{body}"


def target_path(level: str, slug: str, root: Path | None = None) -> Path:
    return (root or ql.QUESTS_DIR) / level / f"{slug}.md"


def level_hub_title(level: str) -> str | None:
    """The title of the level's hub page, which is what a wiki-link resolves to."""
    hub = ql.QUESTS_DIR / level / "README.md"
    if not hub.exists():
        return None
    return ql.read_quest(hub).fm.get("title")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("level", help="binary level, e.g. 0110")
    parser.add_argument("slug", help="URL slug, e.g. sql-sorcery")
    parser.add_argument("title", help="quest title")
    parser.add_argument("--difficulty", default="easy", choices=list(reg.DIFFICULTY_BY_KEY))
    parser.add_argument("--type", dest="quest_type", default="main_quest")
    parser.add_argument("--time", default="30-45 minutes")
    parser.add_argument("--tech", help="primary technology slug, e.g. docker")
    parser.add_argument("--skill", help=f"skill focus: {', '.join(reg.SKILL_FOCUS)}")
    parser.add_argument("--dry-run", action="store_true", help="print the target path and stop")
    parser.add_argument("--force", action="store_true", help="overwrite an existing file")
    parser.add_argument("--root", type=Path, help=argparse.SUPPRESS)  # tests write elsewhere
    args = parser.parse_args(argv)

    try:
        text = render(TEMPLATE.read_text(encoding="utf-8"), level=args.level, slug=args.slug,
                      title=args.title, difficulty=args.difficulty, quest_type=args.quest_type,
                      time=args.time, tech=args.tech, skill=args.skill,
                      hub_title=level_hub_title(args.level) if reg.is_valid_level(args.level) else None)
    except ScaffoldError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    path = target_path(args.level, args.slug, args.root)
    if args.dry_run:
        print(f"would create {path}")
        return 0
    if path.exists() and not args.force:
        print(f"error: {path} already exists (use --force to overwrite)", file=sys.stderr)
        return 1
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"created {path}")
    print("next: replace every [bracketed] token, set draft: false, then run")
    print(f"  python3 test/quest-validator/quest_validator.py {path}")
    print("  make quest-data && make quest-audit")
    return 0


if __name__ == "__main__":
    sys.exit(main())
