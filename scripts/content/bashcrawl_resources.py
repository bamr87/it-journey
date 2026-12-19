#!/usr/bin/env python3
"""Sync and check the Bashcrawl learning-resource catalogue in _data/bashcrawl/.

Bashcrawl (github.com/bamr87/bashcrawl) publishes its courses, arcade games,
web doors and guides as one catalogue with stable ids:
docs/generated/learning-resources.json, whose contract is
docs/schemas/learning-resources.v1.md in that repository. This site keeps a
copy in _data/bashcrawl/resources.json, and a page shows the entries that fit
its topic through the bashcrawl-resources.html include, for example
``courses="navigator,reading" guides="getting-started"``.

  sync   fetch the catalogue (default: bashcrawl's main branch, or --source
         PATH|URL), validate it and write it verbatim into _data/
  check  offline: the copy in _data/ is valid, and every id a page passes to
         the include exists in it (part of `make content-audit`)

`make bashcrawl-resources` runs sync; `make bashcrawl-resources-check` runs
check. Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "_data/bashcrawl/resources.json"
UPSTREAM = (
    "https://raw.githubusercontent.com/bamr87/bashcrawl/main/docs/generated/learning-resources.json"
)
SCHEMA = "bashcrawl-learning-resources/v1"
SECTIONS = ("doors", "courses", "arcade", "guides")
OPTIONS = ("title", "intro", "heading")
SCAN = ("pages", "_includes", "_layouts")
_INCLUDE = re.compile(r"\{%-?\s*include\s+bashcrawl-resources\.html\b(?P<args>.*?)-?%\}", re.S)
_ARG = re.compile(r'([a-z_]+)\s*=\s*"([^"]*)"')
_RAW = re.compile(r"\{%-?\s*raw\s*-?%\}.*?\{%-?\s*endraw\s*-?%\}", re.S)


def validate(catalog: Any) -> list[str]:
    """Problems with a catalogue, or [] when a page can rely on it."""
    if not isinstance(catalog, dict):
        return ["the catalogue must be a JSON object"]
    errors = []
    if catalog.get("schema") != SCHEMA:
        errors.append(f"schema is {catalog.get('schema')!r}, this site reads {SCHEMA!r}")
    for key in ("site", "repo"):
        if not str(catalog.get(key, "")).startswith("https://"):
            errors.append(f"{key} must be an https URL")
    for section in SECTIONS:
        entries = catalog.get(section)
        if not isinstance(entries, list) or not entries:
            errors.append(f"{section} must be a non-empty list")
            continue
        seen: set[str] = set()
        for i, entry in enumerate(entries):
            where = f"{section}[{i}]"
            if not isinstance(entry, dict):
                errors.append(f"{where} must be an object")
                continue
            for field in ("id", "title", "summary", "url"):
                if not isinstance(entry.get(field), str) or not entry[field].strip():
                    errors.append(f"{where} needs a {field}")
            if entry.get("id") in seen:
                errors.append(f"{where}: duplicate id {entry['id']!r}")
            seen.add(entry.get("id"))
            if not str(entry.get("url", "")).startswith("https://"):
                errors.append(f"{where}: url must be https")
    return errors


def ids(catalog: dict[str, Any]) -> dict[str, set[str]]:
    return {s: {e["id"] for e in catalog.get(s, []) if isinstance(e, dict)} for s in SECTIONS}


def page_uses(root: Path = ROOT) -> list[tuple[str, int, dict[str, str]]]:
    """Every bashcrawl-resources.html include under pages/, _includes/ and _layouts/."""
    uses = []
    for base in SCAN:
        for path in sorted((root / base).rglob("*")):
            if path.suffix not in (".md", ".html") or not path.is_file():
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            # Examples inside {% raw %} are text, not includes; keep line numbers.
            text = _RAW.sub(lambda m: "\n" * m.group(0).count("\n"), text)
            for match in _INCLUDE.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                args = dict(_ARG.findall(match.group("args")))
                uses.append((path.relative_to(root).as_posix(), line, args))
    return uses


def check_pages(catalog: dict[str, Any], root: Path = ROOT) -> list[str]:
    known = ids(catalog)
    errors = []
    for rel, line, args in page_uses(root):
        where = f"{rel}:{line}"
        if not any(args.get(s) for s in SECTIONS):
            errors.append(f"{where}: names no resources (use {', '.join(SECTIONS)})")
        for key, value in args.items():
            if key in OPTIONS:
                continue
            if key not in SECTIONS:
                errors.append(f"{where}: unknown parameter {key!r}")
                continue
            for item in (v.strip() for v in value.split(",")):
                if item and item != "all" and item not in known[key]:
                    errors.append(f"{where}: no Bashcrawl {key} entry {item!r}")
    return errors


def _read(source: str) -> str:
    if re.match(r"^https?://", source):
        with urllib.request.urlopen(source, timeout=30) as resp:  # noqa: S310 (fixed https source)
            return resp.read().decode("utf-8")
    return Path(source).read_text(encoding="utf-8")


def sync(source: str) -> int:
    try:
        text = _read(source)
        catalog = json.loads(text)
    except (OSError, ValueError) as exc:
        print(f"❌ could not read {source}: {exc}", file=sys.stderr)
        return 1
    errors = validate(catalog)
    if errors:
        print(f"❌ {source} is not a catalogue this site can use:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    if not text.endswith("\n"):
        text += "\n"
    old = DATA.read_text(encoding="utf-8") if DATA.is_file() else None
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(text, encoding="utf-8")
    counts = ", ".join(f"{len(catalog[s])} {s}" for s in SECTIONS)
    state = "unchanged" if old == text else "updated"
    print(f"✅ {DATA.relative_to(ROOT)} {state} from {source} ({counts})")
    missing = check_pages(catalog)
    for error in missing:
        print(f"⚠️  {error}", file=sys.stderr)
    return 1 if missing else 0


def check() -> int:
    if not DATA.is_file():
        print(f"❌ {DATA.relative_to(ROOT)} is missing — run `make bashcrawl-resources`", file=sys.stderr)
        return 1
    try:
        catalog = json.loads(DATA.read_text(encoding="utf-8"))
    except ValueError as exc:
        print(f"❌ {DATA.relative_to(ROOT)} is not JSON: {exc}", file=sys.stderr)
        return 1
    errors = validate(catalog) or check_pages(catalog)
    if errors:
        for error in errors:
            print(f"❌ {error}", file=sys.stderr)
        return 1
    uses = page_uses()
    print(f"✅ Bashcrawl resources: catalogue valid, {len(uses)} include(s) name only known ids")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sync_p = sub.add_parser("sync", help="fetch, validate and write the catalogue")
    sync_p.add_argument("--source", default=UPSTREAM, help="a path or URL (default: bashcrawl main)")
    sub.add_parser("check", help="offline check of the data file and every include")
    args = parser.parse_args(argv)
    return sync(args.source) if args.command == "sync" else check()


if __name__ == "__main__":
    raise SystemExit(main())
