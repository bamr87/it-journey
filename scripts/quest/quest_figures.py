#!/usr/bin/env python3
"""
quest_figures.py — the figures (screenshots) embedded in quests.

    check    lint every figure a quest embeds                (make quest-assets-check)
    emit     turn whole-stack captures into quest figures    (after stack_capture.mjs)
    convert  re-encode a quest's PNG/JPEG figures as WebP and repoint the quest

The rules are in docs/quests/SCREENSHOTS.md; the limits are constants in
quest_registry.py (FIGURE_*).

check — for each quest:
  error    a root-relative image whose file is not in the repo
  error    an image with no alt text, or with Liquid in its alt text
  error    a figure stored in another quest's folder
  error    a captured or authored figure over the per-image budget, or a quest
           whose captured and authored figures exceed the per-quest budget
  error    a file in the quest's figure folder that the quest does not embed
  warning  a captured or authored figure that is not WebP or SVG
  warning  a file name that is not NN-kebab-name.ext
  warning  no caption (the next line of text is not in italics)
  warning  alt text that is a file name, is very short, or starts "Screenshot of"
  warning  an image kept outside assets/images/quests/<level>/<slug>/
  warning  a vendor image over the per-image budget (it is kept unmodified)

A figure is `vendor` when the folder's manifest.yml says so, or when its caption
credits a source or a licence. Vendor images are copied unmodified from openly
licensed documentation, so the format and name rules do not apply to them.

emit — reads the manifest stack_capture.mjs wrote, picks the last desktop
capture of each chapter (or exactly the captures named with --pick), trims the
empty page below the content, converts to WebP and writes the files plus a
manifest.yml into the quest's figure folder. It prints the Markdown to paste;
the alt text and caption are yours to write after looking at each image.

convert — for the quests named: every captured or authored PNG/JPEG figure in
the quest's folder is re-encoded as WebP (lossless when that fits the budget),
the original is removed and the quest's image links follow. Vendor images are
never touched.

Usage:
  python3 scripts/quest/quest_figures.py check [PATH …] [--strict] [--json FILE]
  python3 scripts/quest/quest_figures.py convert PATH … [--dry-run]
  python3 scripts/quest/quest_figures.py emit --steps steps.json --captures captures/ \\
      [--pick 6:desktop,12:mobile] [--scale 2] [--dry-run]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Dict, List, Optional, Tuple

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import quest_lib as ql  # noqa: E402
import quest_registry as reg  # noqa: E402

import yaml  # noqa: E402

REPO_ROOT = ql.REPO_ROOT
FIGURE_ROOT = REPO_ROOT / reg.FIGURE_ROOT
MANIFEST = "manifest.yml"
_CREDIT_RE = re.compile(r"cc[ -]by|creative commons|licen[sc]e|©|\bsource:|wikimedia|microsoft learn", re.I)
_LAZY_ALT_RE = re.compile(r"^(screenshot|screen shot|image|picture|photo) of\b", re.I)


# ── shared ───────────────────────────────────────────────────────────────────

def figure_dir(doc: ql.QuestDoc) -> Path:
    """The folder a quest's figures belong in: FIGURE_ROOT/<level>/<slug>/."""
    slug = reg.slug_from_permalink(doc.permalink) or doc.slug
    return FIGURE_ROOT / (doc.level or "unknown") / slug


def load_manifest(folder: Path) -> Dict[str, Dict]:
    """manifest.yml as ``{file name: entry}`` ({} when there is none)."""
    path = folder / MANIFEST
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return {str(e.get("file")): e for e in data.get("figures") or [] if isinstance(e, dict)}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def caption_after(body: str, line: int) -> str:
    """The first non-blank line after a figure, if it is an italic caption."""
    lines = body.split("\n")
    for text in lines[line:line + 4]:
        stripped = text.strip()
        if not stripped:
            continue
        return stripped if re.match(r"^[*_](?![*_]).+[*_]$", stripped) else ""
    return ""


# ── check ────────────────────────────────────────────────────────────────────

def check_quest(doc: ql.QuestDoc) -> Tuple[List[str], List[str], Dict]:
    """Return ``(errors, warnings, stats)`` for one quest."""
    errors: List[str] = []
    warnings: List[str] = []
    folder = figure_dir(doc)
    manifest = load_manifest(folder)
    embedded = set()
    budget_bytes = 0
    figures = ql.extract_figures(doc.body)
    for fig in figures:
        where = f"line {fig.line}"
        if not fig.alt:
            errors.append(f"{where}: image has no alt text ({fig.src})")
        elif "{{" in fig.alt or "{%" in fig.alt:
            errors.append(f"{where}: alt text contains Liquid ({fig.src})")
        else:
            stem = Path(fig.src).stem.replace("-", " ").lower()
            if _LAZY_ALT_RE.match(fig.alt):
                warnings.append(f"{where}: alt text should describe what is visible, not start "
                                f"\"{fig.alt.split()[0]} of\"")
            elif len(fig.alt) < 15 or fig.alt.lower().replace("-", " ") in (stem, Path(fig.src).name):
                warnings.append(f"{where}: alt text \"{fig.alt}\" does not describe the image")
        target = ql.figure_path(fig.src)
        if target is None:
            continue  # external URL or a relative path this repo does not resolve
        if not target.exists():
            errors.append(f"{where}: image file not found: {fig.src}")
            continue
        caption = caption_after(doc.body, fig.line)
        if not caption:
            warnings.append(f"{where}: no caption line after {target.name}")
        try:
            target.relative_to(FIGURE_ROOT)
        except ValueError:
            if not fig.src.startswith("/assets/images/previews/"):
                warnings.append(f"{where}: {fig.src} is outside {reg.FIGURE_ROOT}/<level>/<slug>/")
            continue
        if target.parent != folder:
            errors.append(f"{where}: {fig.src} is in another quest's folder "
                          f"(expected {folder.relative_to(REPO_ROOT)}/)")
            continue
        embedded.add(target.name)
        entry = manifest.get(target.name, {})
        cls = entry.get("class") or ("vendor" if _CREDIT_RE.search(caption) else "authored")
        size = target.stat().st_size
        ext = target.suffix.lstrip(".").lower()
        if cls == "vendor":
            if size > reg.FIGURE_MAX_BYTES:
                warnings.append(f"{target.name}: vendor image is {size // 1000} KB "
                                f"(budget {reg.FIGURE_MAX_BYTES // 1000} KB; kept unmodified)")
            if not _CREDIT_RE.search(caption):
                warnings.append(f"{target.name}: vendor image needs its source and licence in the caption")
            continue
        budget_bytes += size
        if ext not in reg.FIGURE_FORMATS:
            warnings.append(f"{target.name}: convert to WebP ({ext.upper()} is not a figure format)")
        if not reg.FIGURE_NAME_RE.match(target.name):
            warnings.append(f"{target.name}: name it NN-kebab-description.{ext}")
        if size > reg.FIGURE_MAX_BYTES:
            errors.append(f"{target.name}: {size // 1000} KB is over the "
                          f"{reg.FIGURE_MAX_BYTES // 1000} KB per-image budget")
    if budget_bytes > reg.QUEST_FIGURES_MAX_BYTES:
        errors.append(f"figures total {budget_bytes // 1000} KB, over the "
                      f"{reg.QUEST_FIGURES_MAX_BYTES // 1000} KB per-quest budget")
    if folder.is_dir():
        for path in sorted(folder.iterdir()):
            if path.is_file() and path.name != MANIFEST and path.name not in embedded:
                errors.append(f"{path.relative_to(REPO_ROOT)} is not embedded in the quest")
        for name, entry in manifest.items():
            if not (folder / name).exists():
                errors.append(f"{MANIFEST} lists {name}, which is not in the folder")
            elif entry.get("sha256") and entry["sha256"] != sha256(folder / name):
                warnings.append(f"{MANIFEST} is stale for {name} (the file changed)")
            if entry.get("class") not in reg.FIGURE_CLASSES:
                errors.append(f"{MANIFEST}: {name} has class {entry.get('class')!r}; "
                              f"use one of {', '.join(reg.FIGURE_CLASSES)}")
    return errors, warnings, {"figures": len(figures), "bytes": budget_bytes}


def collect(paths: List[str]) -> List[Path]:
    files: List[Path] = []
    for raw in paths or [str(ql.QUESTS_DIR)]:
        p = Path(raw)
        if not p.is_absolute():
            p = (REPO_ROOT / p).resolve()
        if p.is_dir():
            files.extend(ql.iter_quest_files(p))
        elif p.suffix == ".md":
            files.append(p)
    return sorted(set(files))


def cmd_check(args) -> int:
    report: Dict[str, Dict] = {}
    quests = with_figures = images = 0
    claimed = set()
    for path in collect(args.paths):
        doc = ql.read_quest(path)
        if doc.fm_error or not doc.is_quest():
            continue
        quests += 1
        claimed.add(figure_dir(doc))
        errors, warnings, stats = check_quest(doc)
        with_figures += bool(stats["figures"])
        images += stats["figures"]
        if errors or warnings:
            report[doc.rel_path] = {"errors": errors, "warnings": warnings}
    orphans: List[str] = []
    if not args.paths and FIGURE_ROOT.is_dir():
        for folder in sorted(p for p in FIGURE_ROOT.glob("*/*") if p.is_dir()):
            if folder not in claimed:
                orphans.append(f"{folder.relative_to(REPO_ROOT)}/ belongs to no quest")
    total = sum(f.stat().st_size for f in FIGURE_ROOT.rglob("*") if f.is_file()) if FIGURE_ROOT.is_dir() else 0
    n_err = sum(len(r["errors"]) for r in report.values()) + len(orphans)
    n_warn = sum(len(r["warnings"]) for r in report.values())
    print(f"quest figures: {quests} quest(s), {with_figures} with figures, {images} image(s), "
          f"{total / 1e6:.1f} MB in {reg.FIGURE_ROOT}/ — {n_err} error(s), {n_warn} warning(s)")
    for rel, found in sorted(report.items()):
        if found["errors"] or not args.quiet:
            print(f"\n{rel}")
            for e in found["errors"]:
                print(f"  ✗ {e}")
            if not args.quiet:
                for w in found["warnings"]:
                    print(f"  ~ {w}")
    for o in orphans:
        print(f"  ✗ {o}")
    if args.json:
        Path(args.json).write_text(json.dumps(
            {"quests": quests, "with_figures": with_figures, "images": images, "bytes": total,
             "errors": n_err, "warnings": n_warn, "report": report, "orphans": orphans},
            indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if n_err or (args.strict and n_warn) else 0


# ── emit ─────────────────────────────────────────────────────────────────────

def _slug(text: str, limit: int = 40) -> str:
    """A file-name slug from a chapter heading: the chapter number and any
    " - subtitle" are dropped, so "Chapter 2: Flexbox & Grid - Modern Layout"
    becomes "flexbox-grid"."""
    text = re.sub(r"(?i)^chapter\s+\d+\s*[:\-–—]?\s*", "", text or "")
    text = re.split(r"\s+[-–—]\s+", text, maxsplit=1)[0]
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:limit].rstrip("-") or "result"


def trim_and_encode(src: Path, dest: Path, trim: bool = True) -> Tuple[int, Tuple[int, int]]:
    """Cap the long edge and write WebP; with ``trim``, first cut the empty page
    below the content. Returns ``(bytes, (width, height))``."""
    from PIL import Image, ImageChops  # imported here: only emit/convert need Pillow

    image = Image.open(src).convert("RGB")
    if trim:
        background = Image.new("RGB", image.size, image.getpixel((image.width - 1, image.height - 1)))
        bbox = ImageChops.difference(image, background).getbbox()
        if bbox:
            pad = max(16, image.width // 60)
            image = image.crop((0, 0, image.width, min(image.height, bbox[3] + pad)))
    edge = max(image.size)
    if edge > reg.FIGURE_MAX_EDGE:
        ratio = reg.FIGURE_MAX_EDGE / edge
        image = image.resize((round(image.width * ratio), round(image.height * ratio)), Image.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    image.save(dest, "WEBP", lossless=True, method=6)
    for quality in (92, 86, 80):
        if dest.stat().st_size <= reg.FIGURE_MAX_BYTES:
            break
        image.save(dest, "WEBP", quality=quality, method=6)
    return dest.stat().st_size, image.size


def pick_captures(captures: List[Dict], steps: List[Dict], pick: Optional[str]) -> List[Dict]:
    """The captures to turn into figures, in reading order."""
    chapter_of = {s.get("index"): (s.get("chapter") or "") for s in steps}
    for cap in captures:
        cap["chapter"] = chapter_of.get(cap.get("step"), "")
    if pick:
        wanted = []
        for item in pick.split(","):
            step, _, viewport = item.strip().partition(":")
            wanted.append((int(step), viewport or "desktop"))
        chosen = [c for w in wanted for c in captures
                  if (c.get("step"), c.get("viewport")) == w]
        missing = [w for w in wanted if not any((c.get("step"), c.get("viewport")) == w for c in captures)]
        if missing:
            raise SystemExit(f"no capture for {missing}")
        return chosen
    last: Dict[str, Dict] = {}
    for cap in captures:                      # later steps overwrite earlier ones
        if cap.get("viewport") == "desktop" and cap.get("chapter"):
            last[cap["chapter"]] = cap
    return sorted(last.values(), key=lambda c: c.get("step", 0))


def cmd_emit(args) -> int:
    steps_doc = json.loads(Path(args.steps).read_text(encoding="utf-8"))
    cap_doc = json.loads((Path(args.captures) / "manifest.json").read_text(encoding="utf-8"))
    quest_path = REPO_ROOT / cap_doc["quest"]["path"]
    doc = ql.read_quest(quest_path)
    folder = figure_dir(doc)
    chosen = pick_captures(cap_doc.get("captures") or [], steps_doc.get("steps") or [], args.pick)
    if not chosen:
        print("no captures to emit (the quest builds nothing a browser can render)")
        return 1
    existing = load_manifest(folder)
    start = len([n for n in existing if reg.FIGURE_NAME_RE.match(n)]) + 1 if args.append else 1
    entries: List[Dict] = [] if not args.append else list(existing.values())
    snippets: List[str] = []
    for offset, cap in enumerate(chosen):
        number = start + offset
        name = f"{number:02d}-{_slug(cap['chapter'])}-{cap['viewport']}.webp"
        dest = folder / name
        src = Path(cap["file"])
        if args.dry_run:
            print(f"would write {dest.relative_to(REPO_ROOT)}  (step {cap['step']}, {cap['viewport']})")
            continue
        size, (width, height) = trim_and_encode(src, dest)
        entries.append({
            "file": name, "class": "captured", "tool": "scripts/quest/stack_capture.mjs",
            "step": cap["step"], "chapter": cap["chapter"], "viewport": cap["viewport"],
            "scale": args.scale, "platform": cap_doc.get("platform", ""),
            "captured": date.today().isoformat(), "width": width, "height": height,
            "bytes": size, "sha256": sha256(dest),
        })
        rel = "/" + str(dest.relative_to(REPO_ROOT))
        snippets.append(f"![ALT TEXT: describe what is visible]({rel})\n\n"
                        f"*Figure {number}. {cap['chapter']}: SAY WHAT TO CHECK.*")
        print(f"wrote {dest.relative_to(REPO_ROOT)}  {width}x{height}  {size // 1000} KB")
    if args.dry_run:
        return 0
    header = ("# Figures of this quest. Entries with class `captured` are written by\n"
              "# scripts/quest/quest_figures.py emit and can be regenerated; `authored` and\n"
              "# `vendor` entries are written by hand (docs/quests/SCREENSHOTS.md).\n")
    (folder / MANIFEST).write_text(
        header + yaml.safe_dump({"quest": doc.permalink, "figures": entries},
                                sort_keys=False, allow_unicode=True, width=120),
        encoding="utf-8")
    print(f"wrote {(folder / MANIFEST).relative_to(REPO_ROOT)}")
    print("\nPaste where each chapter's checkpoint is, then write the alt text and caption:\n")
    print("\n\n".join(snippets))
    return 0


# ── convert ──────────────────────────────────────────────────────────────────

def cmd_convert(args) -> int:
    changed = 0
    for path in collect(args.paths):
        doc = ql.read_quest(path)
        if doc.fm_error or not doc.is_quest():
            continue
        folder = figure_dir(doc)
        manifest = load_manifest(folder)
        text = ql.read_text(path)
        before = after = 0
        for fig in ql.extract_figures(doc.body):
            target = ql.figure_path(fig.src)
            if target is None or not target.exists() or target.parent != folder:
                continue
            if target.suffix.lower() not in (".png", ".jpg", ".jpeg"):
                continue
            caption = caption_after(doc.body, fig.line)
            cls = manifest.get(target.name, {}).get("class") or (
                "vendor" if _CREDIT_RE.search(caption) else "authored")
            if cls == "vendor":
                continue
            dest = target.with_suffix(".webp")
            if args.dry_run:
                print(f"would convert {target.relative_to(REPO_ROOT)}")
                continue
            size, _ = trim_and_encode(target, dest, trim=False)
            before += target.stat().st_size
            after += size
            target.unlink()
            text = text.replace(fig.src, fig.src[: -len(target.suffix)] + ".webp")
            changed += 1
        if before:
            path.write_text(text, encoding="utf-8")
            print(f"{doc.rel_path}: {before // 1000} KB -> {after // 1000} KB")
    print(f"converted {changed} image(s)" if not args.dry_run else "dry run")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="lint the figures quests embed")
    check.add_argument("paths", nargs="*", help="quest files or folders (default: every quest)")
    check.add_argument("--strict", action="store_true", help="warnings fail too")
    check.add_argument("--quiet", action="store_true", help="print errors only")
    check.add_argument("--json", metavar="FILE", help="write the findings as JSON")
    check.set_defaults(func=cmd_check)
    emit = sub.add_parser("emit", help="turn stack_capture output into quest figures")
    emit.add_argument("--steps", default="steps.json", help="the step plan from quest_steps.py")
    emit.add_argument("--captures", default="captures", help="the folder stack_capture.mjs wrote")
    emit.add_argument("--pick", help="captures to use, e.g. 6:desktop,12:mobile "
                                     "(default: the last desktop capture of each chapter)")
    emit.add_argument("--scale", type=int, default=1, help="the device scale factor the captures used")
    emit.add_argument("--append", action="store_true", help="add to the folder's existing figures")
    emit.add_argument("--dry-run", action="store_true", help="list what would be written")
    emit.set_defaults(func=cmd_emit)
    convert = sub.add_parser("convert", help="re-encode a quest's PNG/JPEG figures as WebP")
    convert.add_argument("paths", nargs="+", help="quest files")
    convert.add_argument("--dry-run", action="store_true", help="list what would be converted")
    convert.set_defaults(func=cmd_convert)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
