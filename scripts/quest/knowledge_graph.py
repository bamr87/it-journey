#!/usr/bin/env python3
"""
knowledge_graph.py — write each quest's "🕸️ Knowledge Graph" footer from its
frontmatter.

The footer is a line of Obsidian wiki-links. The theme resolves ``[[Title]]``
against page titles, file basenames and aliases, so a link written by hand
breaks as soon as its target is retitled. This script rebuilds the groups it
owns from data, using each target's CURRENT title:

    Level hub      the level's README                (frontmatter ``level``)
    Overworld      pages/_quests/home.md
    Prerequisites  quest_dependencies.required_quests
    Recommended    quest_dependencies.recommended_quests
    Unlocks        quest_dependencies.unlocks_quests
    Obsidian docs  pages/_notes/obsidian/index.md

Any other labelled group a series added by hand (Campaign hub, Previous, Next,
Study track, …) is kept where it was. A link in such a group that no longer
resolves is repaired only when exactly one quest matches it by the part of the
title before the colon ("IT Fundamentals" -> "IT Fundamentals: The Bedrock…");
otherwise it is left alone and reported.

Usage:
  python3 scripts/quest/knowledge_graph.py            # dry run: what would change
  python3 scripts/quest/knowledge_graph.py --write    # rewrite the footers
  python3 scripts/quest/knowledge_graph.py --check    # exit 1 if any footer is stale
  python3 scripts/quest/knowledge_graph.py PATH …     # limit to files or folders
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import quest_lib as ql  # noqa: E402
import quest_registry as reg  # noqa: E402

PAGES = ql.REPO_ROOT / "pages"
INTRO = ("*Structured wiki-links connect this quest to the IT-Journey knowledge graph. "
         "Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*")
HEADING = f"## {reg.canonical_heading('knowledge_graph')}"

# label -> (frontmatter source, labels an older footer used for the same group)
OWNED = {
    "Level hub": ("level_hub", ["Level home"]),
    "Overworld": ("overworld", []),
    "Prerequisites": ("required_quests", ["Requires", "Required"]),
    "Recommended": ("recommended_quests", []),
    "Unlocks": ("unlocks_quests", []),
    "Obsidian docs": ("obsidian", []),
}
_LABEL_TO_OWNED = {alias: label for label, (_, aliases) in OWNED.items()
                   for alias in [label, *aliases]}
_GROUP_RE = re.compile(r"\*\*([^*:]+):\*\*\s*")
_LINK_RE = re.compile(r"\[\[([^\]\n|#]+)(?:[#|][^\]\n]*)?\]\]")
_FRONT_RE = re.compile(r"^(﻿?---[ \t]*\r?\n.*?\r?\n---[ \t]*\r?\n?)(.*)\Z", re.DOTALL)


def wiki_key(text: str) -> str:
    """The lookup key the theme's resolver uses: lower-case, whitespace collapsed."""
    return re.sub(r"\s+", " ", str(text).lower().strip())


class Index:
    """What a wiki-link can resolve to: every page title, basename and alias."""

    def __init__(self) -> None:
        self.keys = set()
        self.title_by_permalink: Dict[str, str] = {}
        self.quest_titles = set()
        for path in sorted(PAGES.rglob("*.md")):
            try:
                fm, _ = ql.parse_frontmatter(ql.read_text(path))
            except ql.FrontmatterError:
                continue
            if not fm:
                continue
            self.keys.add(wiki_key(path.stem))
            for alias in fm.get("aliases") or []:
                self.keys.add(wiki_key(alias))
            title = fm.get("title")
            if title:
                self.keys.add(wiki_key(title))
                if fm.get("permalink"):
                    self.title_by_permalink[str(fm["permalink"])] = str(title)
                if str(fm.get("permalink") or "").startswith("/quests/"):
                    self.quest_titles.add(str(title))

    def resolves(self, target: str) -> bool:
        return wiki_key(target) in self.keys

    def repair(self, target: str) -> Optional[str]:
        """The one quest title a stale link plainly meant, or None.

        Titles here are "Name: subtitle". A link breaks when either half is
        edited, so match on the name alone and accept only a unique answer."""
        name = wiki_key(target).split(":")[0].strip()
        if not name:
            return None
        matches = {title for title in self.quest_titles
                   if wiki_key(title).split(":")[0].strip() == name}
        if len(matches) == 1:
            title = matches.pop()
            return title if _safe(title) else None
        return None

    def title(self, permalink: str) -> Optional[str]:
        return self.title_by_permalink.get(str(permalink).split("#")[0].strip())


def _safe(title: str) -> bool:
    """A title that can sit inside ``[[…]]`` without ending or splitting the link."""
    return not any(mark in title for mark in ("]]", "|", "#", "\n"))


def owned_groups(fm: Dict, index: Index) -> Dict[str, List[str]]:
    """The owned groups for one quest: label -> list of target titles."""
    groups: Dict[str, List[str]] = {}
    level = str(fm.get("level") or "")
    hub = index.title(reg.canonical_level_permalink(level)) if reg.is_valid_level(level) else None
    if hub:
        groups["Level hub"] = [hub]
    overworld = index.title("/quests/home/")
    if overworld:
        groups["Overworld"] = [overworld]
    deps = fm.get("quest_dependencies") if isinstance(fm.get("quest_dependencies"), dict) else {}
    for label, (key, _) in OWNED.items():
        if not key.endswith("_quests"):
            continue
        titles = []
        for permalink in deps.get(key) or []:
            title = index.title(permalink)
            if title and _safe(title) and title not in titles:
                titles.append(title)
        if titles:
            groups[label] = titles
    docs = index.title("/notes/obsidian/")
    if docs:
        groups["Obsidian docs"] = [docs]
    return groups


def parse_groups(line: str) -> List[Tuple[str, str]]:
    """Split a footer line into ``(label, text)`` pairs, in order."""
    marks = list(_GROUP_RE.finditer(line))
    return [(m.group(1).strip(), line[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(line))].strip())
            for i, m in enumerate(marks)]


def render_groups(existing: List[Tuple[str, str]], owned: Dict[str, List[str]],
                  index: Optional["Index"] = None) -> str:
    """Rebuild the groups line: owned groups from data, foreign ones as written
    (with a stale link repaired when the index offers exactly one answer)."""
    def links(titles: List[str]) -> str:
        return " · ".join(f"[[{t}]]" for t in titles)

    def repaired(text: str) -> str:
        if index is None:
            return text

        def fix(match: "re.Match") -> str:
            target = match.group(1)
            if index.resolves(target):
                return match.group(0)
            better = index.repair(target)
            return match.group(0).replace(target, better, 1) if better else match.group(0)
        return _LINK_RE.sub(fix, text)

    out: List[Tuple[str, str]] = []
    placed = set()
    for label, text in existing:
        canon = _LABEL_TO_OWNED.get(label)
        if canon is None:
            out.append((label, repaired(text)))  # a series' own group: keep
        elif canon in owned and canon not in placed:
            out.append((canon, links(owned[canon])))
            placed.add(canon)
    missing = [label for label in OWNED if label in owned and label not in placed]
    for label in missing:
        entry = (label, links(owned[label]))
        tail = [i for i, (lab, _) in enumerate(out) if lab == "Obsidian docs"]
        if label != "Obsidian docs" and tail:
            out.insert(tail[0], entry)          # keep "Obsidian docs" last
        else:
            out.append(entry)
    return " ".join(f"**{label}:** {text}" for label, text in out)


def rebuild(fm: Dict, body: str, index: Index) -> Tuple[str, List[str]]:
    """Return ``(new_body, unresolved)`` for one quest body."""
    owned = owned_groups(fm, index)
    newline = "\r\n" if "\r\n" in body else "\n"
    lines = body.split(newline)
    headings = ql.iter_headings(body, levels=(2,))
    start = next((h.line - 1 for h in headings if reg.heading_key(h.text) == "knowledge graph"), None)

    if start is None:
        block = [HEADING, "", INTRO, "", render_groups([], owned, index)]
        trimmed = newline.join(lines).rstrip()
        new_body = trimmed + newline * 2 + newline.join(block) + newline
        return new_body, []

    end = next((h.line - 1 for h in headings if h.line - 1 > start), len(lines))
    section = lines[start + 1:end]
    group_at = next((i for i, line in enumerate(section) if _GROUP_RE.match(line.strip())), None)
    existing = parse_groups(section[group_at].strip()) if group_at is not None else []
    rendered = render_groups(existing, owned, index)
    if group_at is not None:
        section[group_at] = rendered
    else:
        insert = next((i + 1 for i, line in enumerate(section) if line.strip().startswith("*")), 0)
        section[insert:insert] = ["", rendered] if insert else [rendered, ""]
    unresolved = [target.strip() for label, text in parse_groups(rendered)
                  if label not in OWNED for target in _LINK_RE.findall(text)
                  if not index.resolves(target)]
    lines[start + 1:end] = section
    return newline.join(lines), unresolved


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
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="rewrite stale footers")
    mode.add_argument("--check", action="store_true", help="exit 1 if any footer is stale")
    args = parser.parse_args(argv)

    index = Index()
    stale: List[str] = []
    unresolved_total: List[Tuple[str, str]] = []
    scanned = 0
    for path in collect(args.paths):
        raw = ql.read_text(path)
        match = _FRONT_RE.match(raw)
        doc = ql.read_quest(path)
        if not match or doc.fm_error or not doc.is_quest():
            continue
        scanned += 1
        front, body = match.group(1), match.group(2)
        new_body, unresolved = rebuild(doc.fm, body, index)
        rel = str(path.relative_to(ql.REPO_ROOT))
        unresolved_total.extend((rel, target) for target in unresolved)
        if new_body != body:
            stale.append(rel)
            if args.write:
                path.write_text(front + new_body, encoding="utf-8")

    verb = "rewrote" if args.write else "stale"
    print(f"knowledge graph: {scanned} quest(s) scanned, {len(stale)} footer(s) {verb}")
    if not args.write:
        for rel in stale[:20]:
            print(f"  {rel}")
        if len(stale) > 20:
            print(f"  … and {len(stale) - 20} more")
    if unresolved_total:
        print(f"{len(unresolved_total)} link(s) in series-owned groups do not resolve to a page:")
        for rel, target in unresolved_total[:20]:
            print(f"  {rel}: [[{target}]]")
        if len(unresolved_total) > 20:
            print(f"  … and {len(unresolved_total) - 20} more")
    if args.check and stale:
        print("run `make quest-knowledge-graph` to rewrite them")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
