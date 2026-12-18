#!/usr/bin/env python3
"""
normalize-quest-headings.py — rename quest section headings to the canonical
skeleton. Idempotent and registry-driven: the rename map is
``quest_registry.SECTION_ALIASES`` and nothing here repeats it.

Transforms (body only; frontmatter is left byte-for-byte as it was):
  1. A legacy H2 becomes its canonical heading, emoji included:
         ## 📚 Resource Codex          -> ## 📚 Resources
         ## ✅ Quest Validation        -> ## 🤝 Quest Completion Checklist
  2. A chapter heading takes the canonical form:
         ## Chapter 2 — Agent Health   -> ## 🧙‍♂️ Chapter 2: Agent Health
  3. A "The Quest Begins" wrapper whose chapters are H3s is unwrapped: the
     wrapper line goes, each ``### Chapter N — Title`` is promoted to a canonical
     H2, and deeper headings inside the wrapper move up one level with it.
  4. In-page links to a renamed heading (``](#old-anchor)``) follow the rename.

A rename is skipped, and reported as a conflict, when the canonical heading
already exists in the same quest: two sections would end up with one name, and
merging their content is a writing job, not a rename.

Headings inside fenced code blocks are never touched.

Usage:
  python3 scripts/quest/normalize-quest-headings.py [PATH ...] [--apply] [--json FILE]
  (default PATH = pages/_quests; without --apply it is a dry run)
"""

from __future__ import annotations

import argparse
import collections
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Dict, List, Tuple

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import quest_lib as ql  # noqa: E402
import quest_registry as reg  # noqa: E402

_FRONT_RE = re.compile(r"^(﻿?---[ \t]*\r?\n.*?\r?\n---[ \t]*\r?\n?)(.*)\Z", re.DOTALL)
_FENCE_RE = re.compile(r"^([`~]{3,})(.*)$")
_HEADING_RE = re.compile(r"^(#{1,6})(\s+)(.+?)\s*$")
_WRAPPER_KEY = "the quest begins"


def gfm_anchor(text: str) -> str:
    """The id kramdown's GFM parser gives a heading: lower-case, drop every
    character that is not a word character, hyphen or space, then turn spaces
    into hyphens. An emoji leaves its trailing space behind, hence "-resources"."""
    out = []
    for ch in text.lower():
        cat = unicodedata.category(ch)
        if ch in "- \t" or cat[0] in "LMN" or cat == "Pc":
            out.append(ch)
    return "".join(out).replace(" ", "-").replace("\t", "-")


def _code_lines(lines: List[str]) -> List[bool]:
    """For each line, True when it is a fence line or inside a fenced block."""
    flags = []
    in_block, fence, ticks = False, "", 0
    for line in lines:
        m = _FENCE_RE.match(line.strip())
        if not in_block:
            if m:
                in_block, fence, ticks = True, m.group(1)[0], len(m.group(1))
                flags.append(True)
            else:
                flags.append(False)
        else:
            flags.append(True)
            if m and m.group(1)[0] == fence and len(m.group(1)) >= ticks and not m.group(2).strip():
                in_block = False
    return flags


def _unwrap_quest_begins(lines: List[str], changes: List[Dict]) -> List[str]:
    """Transform 3: promote the H3 chapters under a "The Quest Begins" H2."""
    code = _code_lines(lines)
    start = None
    for i, line in enumerate(lines):
        m = _HEADING_RE.match(line)
        if not code[i] and m and len(m.group(1)) == 2 and reg.heading_key(m.group(3)) == _WRAPPER_KEY:
            start = i
            break
    if start is None:
        return lines
    end = len(lines)
    for i in range(start + 1, len(lines)):
        m = _HEADING_RE.match(lines[i])
        if not code[i] and m and len(m.group(1)) == 2:
            end = i
            break
    chapter_h3 = [
        i for i in range(start + 1, end)
        if not code[i] and (m := _HEADING_RE.match(lines[i])) and len(m.group(1)) == 3
        and re.match(r"^chapter\s+\d+\b", reg.heading_key(m.group(3)))
    ]
    if not chapter_h3:
        return lines
    out = lines[:start]
    skip_blank = True  # drop the blank line that followed the wrapper heading
    for i in range(start + 1, end):
        line = lines[i]
        if skip_blank and not line.strip():
            skip_blank = False
            continue
        skip_blank = False
        m = _HEADING_RE.match(line)
        if not code[i] and m and len(m.group(1)) >= 3:
            line = "#" * (len(m.group(1)) - 1) + m.group(2) + m.group(3)
        out.append(line)
    out.extend(lines[end:])
    changes.append({"kind": "unwrap", "from": lines[start].strip(),
                    "to": f"{len(chapter_h3)} chapter heading(s) promoted to H2"})
    return out


def normalize_body(fm: Dict, body: str, path) -> Tuple[str, List[Dict]]:
    """Return ``(new_body, changes)``; ``changes`` is empty when nothing moved."""
    profile = reg.skeleton_profile(fm, path)
    newline = "\r\n" if "\r\n" in body else "\n"
    lines = body.split(newline)
    changes: List[Dict] = []
    if profile in ("quest", "side"):
        lines = _unwrap_quest_begins(lines, changes)

    code = _code_lines(lines)
    headings = [(i, m) for i, line in enumerate(lines)
                if not code[i] and (m := _HEADING_RE.match(line)) and len(m.group(1)) == 2]
    taken = collections.Counter(m.group(3) for _, m in headings)
    anchors: Dict[str, str] = {}
    for i, m in headings:
        text = m.group(3)
        section_id, is_canonical = reg.section_for_heading(text, profile)
        if section_id is None or is_canonical:
            continue
        target = (ql.canonical_chapter_heading(text) if section_id == "chapter"
                  else reg.canonical_heading(section_id, profile))
        if target == text:
            continue
        if taken[target]:
            changes.append({"kind": "conflict", "from": text, "to": target})
            continue
        taken[target] += 1
        taken[text] -= 1
        lines[i] = f"{m.group(1)}{m.group(2)}{target}"
        anchors[gfm_anchor(text)] = gfm_anchor(target)
        changes.append({"kind": "rename", "from": text, "to": target})

    if anchors:
        code = _code_lines(lines)
        link = re.compile(r"\]\(#([^)\s]+)\)")
        for i, line in enumerate(lines):
            if code[i] or "](#" not in line:
                continue
            fixed = link.sub(lambda mm: f"](#{anchors.get(mm.group(1), mm.group(1))})", line)
            if fixed != line:
                lines[i] = fixed
                changes.append({"kind": "anchor", "from": line.strip()[:80], "to": fixed.strip()[:80]})
    return newline.join(lines), changes


def normalize_file(path: Path, apply: bool) -> List[Dict]:
    raw = path.read_text(encoding="utf-8")
    match = _FRONT_RE.match(raw)
    if not match:
        return []
    doc = ql.read_quest(path)
    if doc.fm_error or not doc.is_quest():
        return []
    front, body = match.group(1), match.group(2)
    new_body, changes = normalize_body(doc.fm, body, path)
    if apply and new_body != body:
        path.write_text(front + new_body, encoding="utf-8")
    return changes


def collect(paths: List[str]) -> List[Path]:
    files: List[Path] = []
    for raw in paths or [str(ql.QUESTS_DIR)]:
        p = Path(raw)
        if not p.is_absolute():
            p = (ql.REPO_ROOT / p).resolve()
        if p.is_dir():
            files.extend(ql.iter_quest_files(p))
        elif p.suffix == ".md":
            files.append(p)
    return sorted(set(files))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("paths", nargs="*", help="quest files or folders (default: pages/_quests)")
    parser.add_argument("--apply", action="store_true", help="write the changes (default: dry run)")
    parser.add_argument("--json", metavar="FILE", help="write every change as JSON")
    args = parser.parse_args(argv)

    report: Dict[str, List[Dict]] = {}
    for path in collect(args.paths):
        changes = normalize_file(path, args.apply)
        if changes:
            report[str(path.relative_to(ql.REPO_ROOT))] = changes

    kinds = collections.Counter(c["kind"] for cs in report.values() for c in cs)
    pairs = collections.Counter(
        (c["from"], c["to"]) for cs in report.values() for c in cs
        if c["kind"] == "rename" and not c["to"].startswith(reg.canonical_heading("chapter")))
    changed = sum(1 for cs in report.values() if any(c["kind"] != "conflict" for c in cs))
    verb = "changed" if args.apply else "would change"
    print(f"{verb}: {changed} file(s) — {kinds['rename']} heading rename(s), "
          f"{kinds['unwrap']} wrapper(s) unwrapped, {kinds['anchor']} in-page link(s), "
          f"{kinds['conflict']} conflict(s) left alone")
    for (old, new), n in pairs.most_common():
        print(f"  {n:4d}  {old}  ->  {new}")
    for file, changes in sorted(report.items()):
        for c in changes:
            if c["kind"] == "conflict":
                print(f"  conflict  {file}: '{c['from']}' and '{c['to']}' both present")
    if args.json:
        Path(args.json).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                                   encoding="utf-8")
    if not args.apply and changed:
        print("\ndry run — re-run with --apply to write")
    return 0


if __name__ == "__main__":
    sys.exit(main())
