#!/usr/bin/env python3
"""
quest_lib.py — Shared parsing + discovery for the IT-Journey quest tooling.

This is the *one* place that knows how to turn a markdown file on disk into a
parsed quest. Before this module existed, the same frontmatter regex + YAML
load was reimplemented five times (quest_validator, validate-quest-network,
build-quest-network, generate-quest-navigation, agentic/loader) with subtly
different error handling, and the network validator re-hardcoded the taxonomy
instead of importing the registry. Every validator now shares these helpers so
they can never disagree about *what a quest is* or *how to read one*.

Design rules:
  * Taxonomy/schema constants live in ``quest_registry`` (the data SSOT). This
    module owns *behaviour* (parse, discover), never *vocabulary*.
  * Parsing is tolerant: a BOM, CRLF line endings, or trailing whitespace after
    the closing ``---`` must not turn a real quest into "Failed to parse
    frontmatter". A YAML error is reported as a structured signal, not a crash.
  * Discovery is deterministic (sorted) so callers that feed generated, diffable
    data files stay stable.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Tuple

try:
    import yaml
except ImportError:  # pragma: no cover - environment guard
    print("Error: PyYAML is required but not installed (pip install pyyaml).",
          file=sys.stderr)
    raise

# The registry is the single source of truth for taxonomy + collection rules.
_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
import quest_registry as reg  # noqa: E402

REPO_ROOT = _HERE.parents[1]
QUESTS_DIR = REPO_ROOT / "pages" / "_quests"

# Frontmatter delimiter. Tolerant of an optional UTF-8 BOM, CRLF endings, and
# trailing whitespace on the fence lines. Body is captured as the remainder.
_FM_RE = re.compile(
    r"^﻿?---[ \t]*\r?\n(?P<fm>.*?)\r?\n---[ \t]*\r?\n?(?P<body>.*)\Z",
    re.DOTALL,
)


class FrontmatterError(ValueError):
    """Raised (or attached to a result) when YAML frontmatter cannot be parsed."""


def parse_frontmatter(text: str) -> Tuple[Optional[Dict], str]:
    """Split ``text`` into (frontmatter_dict, body).

    Returns ``(None, original_text)`` when there is no frontmatter block at all.
    Raises :class:`FrontmatterError` when a block exists but the YAML inside it
    is invalid — callers decide whether that is fatal or a reported finding.
    Normalises CRLF to LF in the returned body so downstream regexes that match
    on ``\n`` behave identically across platforms.
    """
    if text is None:
        return None, ""
    m = _FM_RE.match(text)
    if not m:
        return None, text
    raw_fm = m.group("fm")
    body = m.group("body").replace("\r\n", "\n")
    try:
        fm = yaml.safe_load(raw_fm)
    except yaml.YAMLError as e:
        raise FrontmatterError(str(e)) from e
    if fm is None:
        fm = {}
    if not isinstance(fm, dict):
        raise FrontmatterError(
            f"frontmatter is a {type(fm).__name__}, expected a mapping"
        )
    return fm, body


def read_text(path: Path) -> str:
    """Read a markdown file as UTF-8, replacing undecodable bytes rather than
    failing the whole run on one mojibake file."""
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="replace")


@dataclass
class QuestDoc:
    """A parsed quest-tree markdown file.

    ``fm`` is the frontmatter mapping (``{}`` when absent), ``body`` the content
    after the closing fence. Derived attributes use the registry so they match
    every other tool. ``fm_error`` is set when frontmatter YAML was invalid.
    """

    path: Path
    fm: Dict = field(default_factory=dict)
    body: str = ""
    fm_error: Optional[str] = None

    @property
    def rel_path(self) -> str:
        try:
            return str(self.path.relative_to(REPO_ROOT))
        except ValueError:
            return str(self.path)

    @property
    def title(self) -> str:
        return str(self.fm.get("title") or self.path.stem)

    @property
    def level(self) -> str:
        return str(self.fm.get("level") or "")

    @property
    def quest_type(self) -> str:
        return str(self.fm.get("quest_type") or "")

    @property
    def permalink(self) -> str:
        return str(self.fm.get("permalink") or "")

    @property
    def slug(self) -> str:
        return reg.slug_from_filename(self.path.name)

    @property
    def theme(self) -> str:
        return reg.theme_of(self.level) if self.level else ""

    def is_quest(self) -> bool:
        return reg.is_quest(self.fm)

    def is_draft(self) -> bool:
        return reg.is_draft(self.fm)

    def is_scored(self) -> bool:
        return reg.is_scored(self.fm)

    def has_placeholder_marker(self) -> bool:
        return reg.has_placeholder_marker(self.body)

    # Directory level (the 4-bit dir a file lives under, if any) — used to
    # cross-check the frontmatter ``level`` and to bucket reports.
    @property
    def dir_level(self) -> Optional[str]:
        for part in self.path.parts:
            if reg.LEVEL_RE.match(part):
                return part
        return None


def read_quest(path) -> QuestDoc:
    """Parse one file into a :class:`QuestDoc` (never raises on bad YAML — the
    error is captured in ``fm_error`` so a single broken file can't abort a
    whole-corpus audit)."""
    p = Path(path)
    if not p.is_absolute():
        p = (REPO_ROOT / p).resolve()
    text = read_text(p)
    try:
        fm, body = parse_frontmatter(text)
    except FrontmatterError as e:
        return QuestDoc(path=p, fm={}, body=text, fm_error=str(e))
    return QuestDoc(path=p, fm=fm or {}, body=body)


def is_meta_file(path: Path) -> bool:
    """True when a file is collection scaffolding, not a quest page.

    Mirrors the registry skip rules plus the ALL_CAPS report convention
    (NETWORK_REPORT.md, QUEST_BUILD_PLAN.md, …). One predicate, used by every
    tool and the CI changed-file filter, so they can never disagree.
    """
    stem = path.stem
    if stem in reg.SKIP_STEMS:
        return True
    if stem.upper() in ("README", "INDEX", "HOME"):
        return True
    if stem.isupper() and "_" in stem:
        return True
    return False


def is_quest_index_readme(path: Path) -> bool:
    """True when a README/index is the *hub page* of a multi-file quest, e.g.
    ``0000/bashcrawl/README.md`` which Jekyll serves at ``/quests/0000/bashcrawl/``.

    Such a page is a real, linkable node (other quests legitimately list it as a
    prerequisite), unlike a level-index README (``0000/README.md``) or a section
    README (``tools/README.md``). The rule: name is README/index, the immediate
    parent is NOT a 4-bit level dir, and the grandparent IS one.
    """
    if path.stem.upper() not in ("README", "INDEX"):
        return False
    parent = path.parent
    grandparent = parent.parent
    return (not reg.LEVEL_RE.match(parent.name)) and bool(reg.LEVEL_RE.match(grandparent.name))


def iter_quest_files(
    root=None,
    *,
    skip_subdirs: Optional[set] = None,
    include_meta: bool = False,
    include_index_readmes: bool = False,
) -> Iterator[Path]:
    """Yield quest-tree ``.md`` files in deterministic (sorted) order.

    ``skip_subdirs`` defaults to the registry's ``SKIP_SUBDIRS`` (templates,
    docs, inventory). Pass an explicit set to widen/narrow the exclusion (e.g.
    the network graph historically also walks ``tools/`` and ``codex/`` because
    those carry permalinks). When ``include_meta`` is False (default), README /
    HOME / ALL_CAPS report files are skipped — except that
    ``include_index_readmes`` re-admits multi-file quest *hub* READMEs
    (``0000/bashcrawl/README.md``), which are real linkable nodes.
    """
    base = Path(root) if root else QUESTS_DIR
    if not base.is_absolute():
        base = (REPO_ROOT / base).resolve()
    skip = reg.SKIP_SUBDIRS if skip_subdirs is None else skip_subdirs
    for md in sorted(base.rglob("*.md")):
        rel_parts = md.relative_to(base).parts[:-1]
        if any(part in skip for part in rel_parts):
            continue
        if not include_meta and is_meta_file(md):
            if include_index_readmes and is_quest_index_readme(md):
                yield md
            continue
        yield md


def load_quests(
    root=None,
    *,
    scored_only: bool = False,
    quests_only: bool = True,
    include_drafts: bool = True,
    skip_subdirs: Optional[set] = None,
) -> List[QuestDoc]:
    """Discover and parse quest documents under ``root``.

    * ``quests_only`` (default True): keep only pages with ``fmContentType: quest``.
    * ``scored_only``: keep only published (non-draft) quests.
    * ``include_drafts`` is ignored when ``scored_only`` is True.
    """
    out: List[QuestDoc] = []
    for path in iter_quest_files(root, skip_subdirs=skip_subdirs):
        doc = read_quest(path)
        if doc.fm_error:
            # Surface parse failures as documents with no frontmatter so the
            # caller can report them rather than silently dropping the file.
            out.append(doc)
            continue
        if quests_only and not doc.is_quest():
            continue
        if scored_only and not doc.is_scored():
            continue
        if not include_drafts and doc.is_draft():
            continue
        out.append(doc)
    return out


# ─────────────────────────────────────────────────────────────────────────────
# Code-snippet extraction (for "actually run the snippets" validation)
# ─────────────────────────────────────────────────────────────────────────────
# Languages whose fenced blocks are commands/programs an agent can RUN.
RUNNABLE_LANGS = {
    "bash", "sh", "shell", "zsh", "console", "shell-session", "sh-session",
    "python", "py", "python3", "javascript", "js", "node", "nodejs",
    "typescript", "ts", "ruby", "rb", "go", "golang", "rust", "rs",
    "sql", "powershell", "ps1", "fish",
}
# Languages that are config / markup / output — SHOWN, never executed.
NONRUNNABLE_LANGS = {
    "yaml", "yml", "json", "json5", "toml", "ini", "markdown", "md", "mdx",
    "text", "txt", "plaintext", "mermaid", "html", "xml", "liquid", "handlebars",
    "css", "scss", "less", "diff", "patch", "csv", "tsv", "dockerfile", "docker",
    "makefile", "make", "gitignore", "env", "dotenv", "properties", "log",
    "http", "graphql", "regex", "ascii", "",
}


class FenceTracker:
    """Tracks fenced code blocks line by line.

    A block opens on a ```/~~~ fence (optionally with a language tag) at any
    indentation, so a fence inside a list item counts. It closes on a fence of
    the same character, at least as long, with no trailing text AND indented no
    more than three spaces past its opener. That last rule is CommonMark's: a
    deeper-indented ``` inside a Python string or a YAML block scalar is
    content, not the end of the block that contains it.

    ``feed(line)`` returns one of "open", "close", "code" or "text".
    """

    _FENCE = re.compile(r"^([ \t]*)([`~]{3,})(.*)$")

    def __init__(self) -> None:
        self.in_block = False
        self.fence = ""
        self.ticks = 0
        self.indent = 0
        self.info = ""

    def feed(self, line: str) -> str:
        m = self._FENCE.match(line)
        indent = len(m.group(1).expandtabs(4)) if m else 0
        if not self.in_block:
            if m:
                self.in_block = True
                self.fence, self.ticks = m.group(2)[0], len(m.group(2))
                self.indent, self.info = indent, m.group(3).strip()
                return "open"
            return "text"
        if (m and m.group(2)[0] == self.fence and len(m.group(2)) >= self.ticks
                and not m.group(3).strip() and indent <= self.indent + 3):
            self.in_block = False
            return "close"
        return "code"


def code_line_flags(lines: List[str]) -> List[bool]:
    """For each line, True when it is a fence line or sits inside a fenced block."""
    tracker = FenceTracker()
    return [tracker.feed(line) != "text" for line in lines]


_PLATFORM_HEADING_RE = re.compile(r"^(#{2,4})\s+(.+?)\s*$")


def platform_regions(body: str) -> List[str]:
    """For each line of ``body``: the platform whose path it sits in, or "".

    A path starts at a heading that ``quest_registry.platform_for_heading``
    recognizes and runs to the next heading of the same or a higher level, which
    is how the page control (assets/js/quest-env.js) hides sections. Paths nest,
    and the innermost one names the line. Headings inside code fences are code.
    """
    lines = (body or "").split("\n")
    flags = code_line_flags(lines)
    stack: List[Tuple[int, str]] = []          # (heading level, platform)
    out: List[str] = []
    for line, in_code in zip(lines, flags):
        m = None if in_code else _PLATFORM_HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            while stack and stack[-1][0] >= level:
                stack.pop()
            platform = reg.platform_for_heading(m.group(2), level)
            if platform:
                stack.append((level, platform))
        out.append(stack[-1][1] if stack else "")
    return out


def platform_paths(body: str) -> List[str]:
    """The platforms a body has a path for, in registry order."""
    found = set(platform_regions(body)) - {""}
    return [o for o in reg.env_options("os") if o in found]


@dataclass
class CodeBlock:
    """A fenced code block lifted from a quest body."""
    lang: str
    code: str
    runnable: bool
    line: int  # 1-based line of the opening fence in the body


def is_runnable_lang(lang: str) -> bool:
    """Whether a fenced-block language tag denotes something runnable.

    Known runnable → True; known display/config → False; unknown/empty → False
    (conservative: don't claim a fragment is runnable when we can't tell)."""
    return (lang or "").lower() in RUNNABLE_LANGS


def extract_code_blocks(body: str) -> List[CodeBlock]:
    """Return the TOP-LEVEL fenced code blocks in ``body``, in order.

    A block opens on a ```/~~~ fence (optionally with a language tag) and closes
    on a fence of at least the same length with no trailing text — so a longer
    fence used to *display* nested backticks is treated as content, not a close.
    This mirrors the fence handling in quest_validator's code-block check.
    """
    blocks: List[CodeBlock] = []
    tracker = FenceTracker()
    lang = ""
    start = 0
    buf: List[str] = []
    for idx, line in enumerate((body or "").split("\n"), start=1):
        state = tracker.feed(line)
        if state == "open":
            lang = tracker.info.split()[0].lower() if tracker.info else ""
            start, buf = idx, []
        elif state == "close":
            blocks.append(CodeBlock(lang=lang, code="\n".join(buf),
                                    runnable=is_runnable_lang(lang), line=start))
        elif state == "code":
            buf.append(line)
    if tracker.in_block:  # unclosed fence — keep what we captured
        blocks.append(CodeBlock(lang=lang, code="\n".join(buf),
                                runnable=is_runnable_lang(lang), line=start))
    return blocks


def runnable_snippets(body: str) -> List[CodeBlock]:
    """The subset of code blocks an agent should attempt to run."""
    return [b for b in extract_code_blocks(body) if b.runnable]


def snippet_summary(body: str) -> Dict:
    """A compact, deterministic inventory of a quest's code blocks.

    Returns {total, runnable, by_lang: {lang: count}} — used to tell the execute
    agent what to run and to report execution coverage.
    """
    blocks = extract_code_blocks(body)
    by_lang: Dict[str, int] = {}
    for b in blocks:
        by_lang[b.lang or "(none)"] = by_lang.get(b.lang or "(none)", 0) + 1
    return {
        "total": len(blocks),
        "runnable": sum(1 for b in blocks if b.runnable),
        "by_lang": dict(sorted(by_lang.items())),
    }


if __name__ == "__main__":
    # Smoke test: parse the whole corpus and report shape.
    docs = load_quests(quests_only=False)
    quests = [d for d in docs if d.is_quest()]
    broken = [d for d in docs if d.fm_error]
    print(f"quest-tree files scanned : {len(docs)}")
    print(f"  fmContentType == quest : {len(quests)}")
    print(f"  scored (published)     : {sum(1 for d in quests if d.is_scored())}")
    print(f"  drafts                 : {sum(1 for d in quests if d.is_draft())}")
    print(f"  frontmatter errors     : {len(broken)}")
    for d in broken:
        print(f"    ! {d.rel_path}: {d.fm_error}")


# ─────────────────────────────────────────────────────────────────────────────
# Body skeleton analysis (the canonical section order lives in the registry)
# ─────────────────────────────────────────────────────────────────────────────

@dataclass
class Heading:
    """A markdown ATX heading found outside fenced code."""
    level: int
    text: str
    line: int  # 1-based line in the body


def iter_headings(body: str, levels: Tuple[int, ...] = (2,)) -> List[Heading]:
    """Return the headings of the given levels that are NOT inside a fenced code
    block. A ``## comment`` in a bash block is a comment, not a section, and
    counting it inflates every structure metric."""
    out: List[Heading] = []
    tracker = FenceTracker()
    for idx, line in enumerate((body or "").split("\n"), start=1):
        if tracker.feed(line) != "text":
            continue
        h = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if h and len(h.group(1)) in levels:
            out.append(Heading(level=len(h.group(1)), text=h.group(2).strip(), line=idx))
    return out


@dataclass
class SkeletonReport:
    """How one quest body compares with its skeleton profile."""
    profile: str
    sections: List[Tuple[str, str]] = field(default_factory=list)  # (section id or "", heading)
    missing: List[str] = field(default_factory=list)       # required section ids that are absent
    renames: List[Tuple[str, str]] = field(default_factory=list)   # (heading as written, canonical)
    out_of_order: List[str] = field(default_factory=list)  # section ids placed before an earlier one
    extra: List[str] = field(default_factory=list)         # headings that belong to no section

    @property
    def conformant(self) -> bool:
        return not (self.missing or self.renames or self.out_of_order)

    def as_dict(self) -> Dict:
        return {
            "profile": self.profile, "conformant": self.conformant,
            "missing": self.missing,
            "renames": [{"from": a, "to": b} for a, b in self.renames],
            "out_of_order": self.out_of_order, "extra": self.extra,
        }


def _needs_platform_section(fm: Dict) -> bool:
    """The platform section is required only when the quest declares more than
    one operating system in its ``environment:`` block."""
    env = (fm or {}).get("environment")
    os_list = env.get("os") if isinstance(env, dict) else None
    return isinstance(os_list, list) and len(os_list) > 1


def canonical_chapter_heading(text: str) -> str:
    """Rewrite a chapter heading into "<emoji> Chapter N: <title>". A heading
    keeps the emoji it already has; one without an emoji gets the default 🧙‍♂️."""
    text = text.strip()
    lead = re.match(r"^([^\w\s]\S*)\s+", text, flags=re.UNICODE)
    emoji = lead.group(1) if lead else reg.SECTIONS["chapter"]["emoji"]
    rest = text[lead.end():] if lead else text
    m = re.match(r"(?i)^chapter\s+(\d+)\s*[:\-–—.]?\s*(.*)$", rest)
    if not m:
        return text
    title = m.group(2).strip()
    return f"{emoji} Chapter {m.group(1)}: {title}" if title else f"{emoji} Chapter {m.group(1)}"


def analyze_skeleton(fm: Dict, body: str, path=None) -> SkeletonReport:
    """Compare a quest body with the skeleton profile the registry assigns it."""
    profile = reg.skeleton_profile(fm, path)
    report = SkeletonReport(profile=profile)
    order = reg.profile_sections(profile)
    rank = {section_id: i for i, section_id in enumerate(order)}
    present = set()
    highest = -1
    for heading in iter_headings(body, levels=(2,)):
        section_id, is_canonical = reg.section_for_heading(heading.text, profile)
        report.sections.append((section_id or "", heading.text))
        if section_id is None:
            report.extra.append(heading.text)
            continue
        present.add(section_id)
        if not is_canonical:
            canon = (canonical_chapter_heading(heading.text) if section_id == "chapter"
                     else reg.canonical_heading(section_id, profile))
            if canon != heading.text:
                report.renames.append((heading.text, canon))
        if (profile not in reg.UNORDERED_PROFILES and rank[section_id] < highest
                and section_id not in report.out_of_order):
            report.out_of_order.append(section_id)
        highest = max(highest, rank[section_id])
    for section_id in order:
        rule = reg.section_rule(section_id, profile)
        required = rule == "required" or (rule == "conditional" and _needs_platform_section(fm))
        if required and section_id not in present:
            report.missing.append(section_id)
    return report


# ─────────────────────────────────────────────────────────────────────────────
# Figures and expected output
# ─────────────────────────────────────────────────────────────────────────────

@dataclass
class Figure:
    """An image embedded in a quest body (markdown or HTML), outside code."""
    src: str
    alt: str
    line: int
    html: bool = False


_MD_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
_HTML_IMAGE_RE = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
# Fence languages that show what a command prints rather than something to run.
OUTPUT_LANGS = {"text", "console", "output", "plaintext", "log", "txt"}
_EXPECTED_OUTPUT_RE = re.compile(
    r"expected output|you should see|you(?:'ll| will) see|should (?:print|show|display|return)",
    re.IGNORECASE)


def _lines_outside_code(body: str) -> Iterator[Tuple[int, str]]:
    tracker = FenceTracker()
    for idx, line in enumerate((body or "").split("\n"), start=1):
        if tracker.feed(line) == "text":
            yield idx, line


def extract_figures(body: str) -> List[Figure]:
    """Every image a reader would see: markdown ``![alt](src)`` and ``<img>``."""
    figures: List[Figure] = []
    for idx, line in _lines_outside_code(body):
        for m in _MD_IMAGE_RE.finditer(line):
            figures.append(Figure(src=m.group(2), alt=m.group(1).strip(), line=idx))
        for tag in _HTML_IMAGE_RE.findall(line):
            src = re.search(r"""\bsrc\s*=\s*["']([^"']+)["']""", tag, re.IGNORECASE)
            alt = re.search(r"""\balt\s*=\s*["']([^"']*)["']""", tag, re.IGNORECASE)
            figures.append(Figure(src=src.group(1) if src else "",
                                  alt=alt.group(1).strip() if alt else "", line=idx, html=True))
    return figures


def figure_path(src: str) -> Optional[Path]:
    """Resolve a root-relative image ``src`` to a file in the repo, or None for
    an external URL or a path this repo does not serve from disk."""
    if not src or re.match(r"^[a-z][a-z0-9+.-]*:", src, re.IGNORECASE) or src.startswith("//"):
        return None
    clean = src.split("#", 1)[0].split("?", 1)[0]
    if not clean.startswith("/"):
        return None
    return REPO_ROOT / clean.lstrip("/")


def shows_expected_output(body: str) -> bool:
    """True when the quest shows the learner what a command should print: prose
    that says what they should see, or an output-language fence that opens
    within a few lines of a runnable block closing.

    A bare ``text`` fence is not enough on its own — quests also use it for
    directory trees and diagrams.
    """
    if any(_EXPECTED_OUTPUT_RE.search(line) for _, line in _lines_outside_code(body)):
        return True
    blocks = extract_code_blocks(body)
    for prev, block in zip(blocks, blocks[1:]):
        if block.lang in OUTPUT_LANGS and prev.runnable:
            prev_end = prev.line + prev.code.count("\n") + 2
            if block.line - prev_end <= 6:
                return True
    return False
