#!/usr/bin/env python3
"""Tests for scripts/content/bashcrawl_resources.py (stdlib + pytest).

Run: python3 -m pytest scripts/content/test_bashcrawl_resources.py -q
"""

from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("bashcrawl_resources", HERE / "bashcrawl_resources.py")
bcr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bcr)

COPY = json.loads(bcr.DATA.read_text(encoding="utf-8"))


def _site(tmp_path: Path, body: str) -> Path:
    (tmp_path / "pages").mkdir()
    (tmp_path / "_includes").mkdir()
    (tmp_path / "_layouts").mkdir()
    (tmp_path / "pages" / "quest.md").write_text(body, encoding="utf-8")
    return tmp_path


def test_the_committed_copy_is_valid() -> None:
    assert bcr.validate(COPY) == []
    assert COPY["schema"] == bcr.SCHEMA


def test_every_page_in_the_repo_names_known_ids() -> None:
    assert bcr.check_pages(COPY) == []
    assert bcr.page_uses(), "at least one page shows Bashcrawl resources"


def test_validate_rejects_a_new_schema_and_duplicate_ids() -> None:
    bad = copy.deepcopy(COPY)
    bad["schema"] = "bashcrawl-learning-resources/v2"
    bad["courses"].append(dict(bad["courses"][0]))
    errors = bcr.validate(bad)
    assert any("schema" in e for e in errors)
    assert any("duplicate id" in e for e in errors)


def test_unknown_ids_and_parameters_fail(tmp_path: Path) -> None:
    root = _site(
        tmp_path,
        '{% include bashcrawl-resources.html courses="navigator, nope" guide="walkthrough" %}\n'
        "text\n"
        '{%- include bashcrawl-resources.html title="x" -%}\n',
    )
    errors = bcr.check_pages(COPY, root)
    assert "pages/quest.md:1: no Bashcrawl courses entry 'nope'" in errors
    assert "pages/quest.md:1: unknown parameter 'guide'" in errors
    assert any(e.startswith("pages/quest.md:3: names no resources") for e in errors)


def test_all_and_options_are_accepted(tmp_path: Path) -> None:
    root = _site(
        tmp_path,
        '{% include bashcrawl-resources.html courses="all" arcade="vim" doors="learn"'
        ' guides="getting-started" title="t" intro="i" heading="h2" %}\n',
    )
    assert bcr.check_pages(COPY, root) == []


def test_raw_examples_are_not_includes(tmp_path: Path) -> None:
    root = _site(
        tmp_path,
        "{% raw %}\n"
        '{% include bashcrawl-resources.html courses="made-up" %}\n'
        "{% endraw %}\n"
        '{% include bashcrawl-resources.html courses="nope" %}\n',
    )
    assert bcr.check_pages(COPY, root) == ["pages/quest.md:4: no Bashcrawl courses entry 'nope'"]
