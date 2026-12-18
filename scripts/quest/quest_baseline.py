#!/usr/bin/env python3
"""
quest_baseline.py — measure the quest corpus against the overhaul scorecard.

One deterministic, read-only pass over ``pages/_quests`` that reports the
numbers in docs/quests/QUEST_OVERHAUL_PLAN.md §12, so a pull request can show
them before and after its change:

    python3 scripts/quest/quest_baseline.py                 # table
    python3 scripts/quest/quest_baseline.py --markdown      # table for a PR body
    python3 scripts/quest/quest_baseline.py --json out.json # full data
    python3 scripts/quest/quest_baseline.py --compare old.json

"Playable quests" are pages with ``fmContentType: quest`` outside the registry's
skip folders, leaving out hub pages (README / home). Tier-1 numbers come from
the validator and the network audit themselves, never from a second copy of
their rules.
"""

from __future__ import annotations

import argparse
import collections
import contextlib
import io
import json
import re
import sys
from pathlib import Path
from typing import Dict, List

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import quest_lib as ql  # noqa: E402
import quest_registry as reg  # noqa: E402

REPO_ROOT = ql.REPO_ROOT
THIN_WORDS = 600
LEDGER = REPO_ROOT / ".quests" / "ledger.json"


def _words(body: str) -> int:
    """Words of prose: the body with fenced code removed."""
    prose = "\n".join(line for _, line in ql._lines_outside_code(body))
    return len(re.findall(r"\b\w+\b", prose))


def _preview_state(fm: Dict) -> str:
    preview = fm.get("preview")
    if not preview:
        return "none"
    rel = str(preview).lstrip("/")
    for candidate in (REPO_ROOT / rel, REPO_ROOT / "assets" / rel):
        if candidate.exists():
            return "working"
    return "missing"


def _has_dependencies(fm: Dict) -> bool:
    deps = fm.get("quest_dependencies")
    if not isinstance(deps, dict):
        return False
    return any(deps.get(key) for key in reg.QUEST_DEPENDENCIES_KEYS)


def _tier1() -> Dict:
    """Run the tier-1 content and network layers of the unified audit."""
    import quest_audit  # noqa: WPS433 - local import keeps --help fast

    with contextlib.redirect_stdout(io.StringIO()):
        content = quest_audit.run_content(None, 70, False, False)
        network = quest_audit.run_network(False)
    return {
        "scored": content.detail["total"],
        "passed": content.detail["passed"],
        "average_score": content.detail["average_score"],
        "orphans": network.detail.get("orphaned_quests", 0),
        "broken_dependencies": network.detail.get("broken_dependencies", 0),
        "dangling_edges": network.detail.get("dangling_edges", 0),
    }


def _ledger() -> Dict:
    if not LEDGER.exists():
        return {}
    data = json.loads(LEDGER.read_text(encoding="utf-8"))
    slices = list((data.get("slices") or {}).values())
    return {
        "slices": len(slices),
        "perfect": sum(1 for s in slices if s.get("perfect")),
        "stuck": sum(1 for s in slices if s.get("stuck")),
        "open_issues": sum(int(s.get("open_issues") or 0) for s in slices),
        "last_run": max((str(s.get("last_run_date") or "") for s in slices), default=""),
        "fixes_recorded": sum(1 for s in slices if s.get("last_fixed")),
    }


def measure() -> Dict:
    docs = [d for d in ql.load_quests() if not d.fm_error]
    playable = len(docs)
    by_type = collections.Counter(d.quest_type or "(none)" for d in docs)
    per_level = collections.Counter(d.level or "(none)" for d in docs)

    skeletons = collections.Counter()
    heading_keys = collections.Counter()
    variants = collections.defaultdict(set)
    conformant = thin = with_check = with_output = verified = with_env = 0
    with_figure = with_visual = no_deps = slug_mismatch = off_level = 0
    previews = collections.Counter()
    thin_quests: List[Dict] = []

    for doc in docs:
        report = ql.analyze_skeleton(doc.fm, doc.body, doc.path)
        conformant += report.conformant
        keys = []
        for section_id, heading in report.sections:
            key = reg.heading_key(heading)
            key = re.sub(r"^(chapter|part|phase|step)\s+\d+.*", r"\1 n", key)
            if not keys or keys[-1] != key:
                keys.append(key)
            if section_id and section_id != "chapter":
                variants[section_id].add(key)
        for key in set(keys):
            heading_keys[key] += 1
        skeletons[tuple(keys)] += 1

        words = _words(doc.body)
        if words < THIN_WORDS:
            thin += 1
            thin_quests.append({"file": doc.rel_path, "words": words})
        present = {section_id for section_id, _ in report.sections if section_id}
        with_check += "checklist" in present
        with_output += ql.shows_expected_output(doc.body)
        ver = doc.fm.get("verified")
        verified += isinstance(ver, dict) and all(ver.get(k) for k in reg.VERIFIED_REQUIRED_KEYS)
        with_env += bool(doc.fm.get("environment"))
        figures = ql.extract_figures(doc.body)
        has_mermaid = any(b.lang == "mermaid" for b in ql.extract_code_blocks(doc.body))
        with_figure += bool(figures)
        with_visual += bool(figures) or has_mermaid
        no_deps += not _has_dependencies(doc.fm)
        previews[_preview_state(doc.fm)] += 1
        slug_mismatch += doc.slug != reg.slug_from_permalink(doc.permalink)
        off_level += doc.dir_level != doc.level or doc.path.parent.name != doc.level

    sections = {
        section_id: len(keys) for section_id, keys in sorted(variants.items())
        if section_id in reg.profile_sections("quest")
    }
    return {
        "playable": playable,
        "by_type": dict(sorted(by_type.items())),
        "per_level": {level: per_level.get(level, 0) for level in reg.LEVEL_ORDER},
        "tier1": _tier1(),
        "ledger": _ledger(),
        "skeleton": {
            "conformant": conformant,
            "distinct_skeletons": len(skeletons),
            "largest_skeleton": max(skeletons.values()) if skeletons else 0,
            "singleton_skeletons": sum(1 for n in skeletons.values() if n == 1),
            "distinct_headings": len(heading_keys),
            "max_variants_per_section": max(sections.values()) if sections else 0,
            "variants_per_section": sections,
        },
        "content": {
            "thin": thin,
            "with_check_section": with_check,
            "with_expected_output": with_output,
            "with_verified_block": verified,
            "with_environment_block": with_env,
            "with_figure": with_figure,
            "with_figure_or_diagram": with_visual,
        },
        "previews": {state: previews.get(state, 0) for state in ("working", "missing", "none")},
        "metadata": {
            "no_dependencies": no_deps,
            "filename_slug_mismatch": slug_mismatch,
            "outside_level_folder": off_level,
        },
        "thin_quests": sorted(thin_quests, key=lambda q: (q["words"], q["file"])),
    }


def rows(data: Dict) -> List[tuple]:
    """(measure, value) pairs in scorecard order."""
    t1, led, sk, ct, pv, md = (data["tier1"], data["ledger"], data["skeleton"],
                               data["content"], data["previews"], data["metadata"])
    n = data["playable"]
    out = [
        ("Playable quests", n),
        ("Quests scored by tier 1", t1["scored"]),
        ("Tier-1 pass / average", f"{t1['passed']} / {t1['average_score']}%"),
    ]
    if led:
        out += [
            ("Perfect slices in the ledger", f"{led['perfect']} of {led['slices']}"),
            ("Open tier-2 issues", led["open_issues"]),
            ("Last walk", led["last_run"] or "never"),
        ]
    out += [
        ("Quests on the canonical skeleton", sk["conformant"]),
        ("Distinct skeletons (largest)", f"{sk['distinct_skeletons']} ({sk['largest_skeleton']})"),
        ("Distinct section headings", sk["distinct_headings"]),
        ("Most heading variants for one section", sk["max_variants_per_section"]),
        (f"Thin quests (under {THIN_WORDS} words)", ct["thin"]),
        ("Quests with a check-your-work section", ct["with_check_section"]),
        ("Quests showing expected output", ct["with_expected_output"]),
        ("Quests with a verified: block", ct["with_verified_block"]),
        ("Quests with an environment: block", ct["with_environment_block"]),
        ("Quests with at least one figure", ct["with_figure"]),
        ("Quests with a figure or diagram", ct["with_figure_or_diagram"]),
        ("Working preview banners", pv["working"]),
        ("Preview set but file missing", pv["missing"]),
        ("Orphaned quests", t1["orphans"]),
        ("Quests with no dependencies", md["no_dependencies"]),
        ("Filename differs from permalink slug", md["filename_slug_mismatch"]),
        ("Quests outside a flat level folder", md["outside_level_folder"]),
    ]
    return out


def render(data: Dict, markdown: bool, previous: Dict | None = None) -> str:
    current = rows(data)
    before = dict(rows(previous)) if previous else {}
    lines = []
    if markdown:
        head = "| Measure | Before | After |" if previous else "| Measure | Value |"
        lines += [head, "| --- | ---: | ---: |" if previous else "| --- | ---: |"]
        for name, value in current:
            if previous:
                lines.append(f"| {name} | {before.get(name, '')} | {value} |")
            else:
                lines.append(f"| {name} | {value} |")
        return "\n".join(lines)
    width = max(len(name) for name, _ in current)
    lines.append("Quest baseline")
    lines.append("=" * (width + 24))
    for name, value in current:
        was = f"   (was {before[name]})" if previous and str(before.get(name)) != str(value) else ""
        lines.append(f"{name:<{width}}  {value}{was}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--json", metavar="FILE", help="write the full measurements as JSON")
    parser.add_argument("--markdown", action="store_true", help="print a markdown table")
    parser.add_argument("--compare", metavar="FILE",
                        help="a JSON file from an earlier run; show what changed")
    args = parser.parse_args()

    data = measure()
    previous = None
    if args.compare:
        previous = json.loads(Path(args.compare).read_text(encoding="utf-8"))
    print(render(data, args.markdown, previous))
    if args.json:
        Path(args.json).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                                   encoding="utf-8")
        print(f"\nwrote {args.json}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
