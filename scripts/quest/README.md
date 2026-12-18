---
title: Quest Framework & Tooling
description: The single source of truth, schema, data pipeline, and tooling for IT-Journey quests.
permalink: /scripts/quest/readme/
lastmod: 2026-08-29T00:00:00.000Z
date: 2026-01-14T22:23:32.000Z
---

# Quest Framework & Tooling

Everything about the quest taxonomy and schema is defined exactly once, in [`quest_registry.py`](quest_registry.py). Every data file, validator, template, and generator derives from it, so the framework cannot drift.

## The quest system as an MCP server

`mcp_server.py` serves this framework over the Model Context Protocol, so an agent asked to *execute* a campaign can fetch the method instead of being told it in a prompt. It is stdlib-only (no SDK, no install), speaks newline-delimited JSON-RPC 2.0 on stdio, and is backed by `quest_lib.py` — so it can never disagree with the validators about what a quest is.

| Tool | What it answers |
|---|---|
| `list_campaigns` | Every epic campaign, with chapter counts. The entry point. |
| `get_campaign` | One campaign: objectives, then every chapter in order with its own objectives and section headings. |
| `get_quest` | One chapter in full, or a single named section of it. |
| `get_method` | The campaign distilled to what an agent must DO: per chapter, the objectives and every runnable snippet, prose stripped. |
| `search_quests` | Ranked full-text search across quests and codex pages, with context. |
| `get_glossary` | The canonical fantasy-to-technical lexicon, whole or filtered by term. |

```bash
make quest-mcp-check      # self-test (protocol, tools, resolution, errors, auditing)
make quest-mcp-tools      # print the tool catalogue

# Wire it into an agent. The allow-list lives at the call site — omission is denial.
claude --mcp-config scripts/quest/mcp.json --strict-mcp-config \
       --allowedTools "mcp__it-journey-quests__get_quest,mcp__it-journey-quests__get_campaign" \
       -p "Execute chapter 1 of the relic-raisers campaign."
```

`mcp.json` uses a repo-relative command path so it stays portable; an agent whose working directory is elsewhere needs a config with the absolute path to `mcp_server.py`.

### Proving an agent actually consulted the quest

Set `QUEST_MCP_LOG` to a file path and the server appends one JSON line per served call — timestamp, tool name, and truncated arguments. It is off unless the variable is set, and a failure to write never breaks the server.

```bash
QUEST_MCP_LOG=/tmp/quest-calls.jsonl claude --mcp-config scripts/quest/mcp.json ...
```

This exists because of a specific failure. A server pointed at a checkout that lacks the campaign still starts, still answers, and answers `no campaign matches` — so an agent runs the chapter without the method, produces plausible work, and any gate that only inspects output passes it. Nothing is visibly wrong.

A harness should therefore do two things: call `get_campaign` before the run and refuse to start if the campaign does not resolve, and fail any chapter whose audit log is empty. That turns "the agent had the method" from an assumption into a recorded fact.

## Single source of truth

`quest_registry.py` owns:

- **Taxonomy** — 4 tiers (Apprentice 🌱 / Adventurer ⚔️ / Warrior 🔥 / Master ⚡;
there is **no** "Legend" tier — level 1111 is Master), the 16 binary levels (`0000`–`1111`), their themes, XP ranges, and Bootstrap icons.
- **Controlled vocabularies** — `QUEST_TYPES` (`main_quest`, `side_quest`,
`epic_quest`, `bonus_quest`), `FM_CONTENT_TYPES` (`quest`, `documentation`, `template`, `codex`), `DIFFICULTIES` (🟢 Easy / 🟡 Medium / 🔴 Hard / ⚔️ Epic), `SKILL_FOCUS`, `LEARNING_STYLE`.
- **Frontmatter schema** — `REQUIRED_FIELDS`, `OPTIONAL_FIELDS`, and the nested contracts for `prerequisites`, `rewards`, `quest_dependencies`.
- **Collection rules** — `SKIP_SUBDIRS`, `SKIP_STEMS`, `is_quest()`, `is_draft()`.
- **Routing** — canonical permalink helpers + slug rules + regexes.

`👑` is the `epic_quest` icon, never a tier emoji.

## Quest type vs content type

- `quest_type` (a playable quest's kind) is one of `QUEST_TYPES`.
- `fmContentType` decides whether a page **is** a quest. Only `fmContentType: quest`
enters quest collections, scoring, and the dependency graph. Support pages use `documentation` / `template` / `codex` and are excluded.

## Canonical permalinks

| kind | pattern |
|---|---|
| main / side / epic quest | `/quests/{level}/{slug}/` |
| bonus quest / codex | `/quests/codex/{slug}/` |
| documentation | `/quests/docs/{slug}/` |
| template | `/quests/templates/{slug}/` |

The filename slug must equal the permalink slug. Side quests are **flattened** (no `/side-quests/` segment).

## Quest lifecycle

`placeholder → draft → published`

A quest containing placeholder scaffolding (`[technology]` tokens or the "🔮 Placeholder" footer) **fails validation** unless it declares `draft: true`. Drafts are allowed through CI; remove `draft` only when the quest is real and passes the validator at ≥ 70%.

## Generated data (never hand-edit)

These are regenerated from the registry + quest files by `make quest-data`:

| file | accessor | generator |
|---|---|---|
| `_data/quests/levels.yml` | `site.data.quests.levels[code]` | `generate-quest-levels-data.py` |
| `_data/quests/tiers.yml` | `site.data.quests.tiers[name]` | `generate-quest-levels-data.py` |
| `_data/quests/order.yml` | `site.data.quests.order` | `generate-quest-levels-data.py` |
| `_data/navigation/quests.yml` | sidebar nav | `generate-quest-navigation.py` |
| `_data/quests/network.yml` + `assets/data/quest-network.json` | dependency graph | `build-quest-network.py` |

> Jekyll keys data files by path, so the three files above split what used to be
> one nested file — that's why the accessors are shallow (`site.data.quests.tiers`,
> not `site.data.quests.levels.tiers`). The network output is deterministic so CI
> can detect stale data.

## The toolset

| script | purpose |
|---|---|
| `quest_registry.py` | the single source of truth (imported by everything) |
| `quest_lib.py` | the ONE frontmatter parser + quest-file iterator + `QuestDoc` + code-snippet extractor (`extract_code_blocks`); every validator imports it so parsing/discovery can't drift |
| `quest_audit.py` | **the unified validation system** — runs content + network + data-freshness (+ optional Claude tier-2) in one report and exit code |
| `generate-quest-levels-data.py` | emit `levels.yml` / `tiers.yml` / `order.yml` |
| `generate-quest-navigation.py` | emit `_data/navigation/quests.yml` |
| `build-quest-network.py` | emit the dependency graph (JSON + YAML) |
| `validate-quest-network.py` | graph integrity: required-cycle, broken-dep, duplicate-permalink, dangling-edge, orphan, retired-field checks (registry-driven) |
| `normalize-quest-frontmatter.py` | the ONE idempotent frontmatter normalizer |
| `normalize-quest-headings.py` | renames legacy section headings to the canonical skeleton (`SKELETON_PROFILES`); idempotent, dry run by default (`make quest-normalize-headings`) |
| `knowledge_graph.py` | writes each quest's Knowledge Graph footer from frontmatter, using every target's current title (`make quest-knowledge-graph`, `…-check`) |
| `quest_baseline.py` | measures the corpus against the overhaul scorecard; `--compare` shows what a change moved (`make quest-baseline`) |
| `quest_figures.py` | quest figures: `check` lints them (`make quest-assets-check`), `emit` turns `stack_capture.mjs` output into WebP figures, `convert` re-encodes older PNG/JPEG figures ([SCREENSHOTS](../../docs/quests/SCREENSHOTS.md)) |
| `scaffold_quest.py` | creates a draft quest from the template, checking every value against the registry; `generate-placeholder-quest.sh` is a wrapper around it |
| `test_skeleton.py`, `test_scaffold_quest.py`, `test_normalizers.py`, `test_validator_rules.py`, `test_platform_headings.py` | unit tests for the skeleton, the scaffolder, the normalizers, the validator's rules and the platform-heading rule (the last also runs the page script's copy with Node) (`make quest-selftest`) |
| `docker-entrypoint.sh` | runs `quest_audit.py` inside the `quest-audit` Docker service |
| `walkthrough_plan.py` | deterministic walkthrough planner: one (character, level) slice → dependency-ordered quest list (`walk-plan.json`) |
| `character_skills.py` | generator + drift check for the per-character skills (`.claude/skills/quest-character-*/SKILL.md`): regenerates each sheet's roadmap block from `paths.yml` + the registry, verifies path↔skill coverage and per-level exercise headings (see `docs/quests/CHARACTER_SKILLS.md`) |
| `walkthrough_screenshots.mjs` | session screenshots: rendered quest pages (mobile + desktop) + a terminal render of the recorded transcript |
| `walkthrough_video.mjs` | side-by-side walkthrough VIDEO: rendered quest page ⇄ animated terminal replay of the sealed evidence transcript, recorded with Playwright (the quest-video lane's renderer) |
| `video_manifest.py` | deterministic quest-video arm: `build` composes the YouTube upload plan (title/description/chapters/tags); `apply` writes `walkthrough_video:` frontmatter + the `.quests/videos.yml` catalog (tests: `test_video_manifest.py`) |
| `youtube_upload.py` | stdlib-only YouTube Data API v3 resumable uploader (catalog-idempotent; `--verify-only` checks credentials) |
| `ledger.py` | the quest-perfection loop's deterministic ledger (`.quests/ledger.json` + dashboard) |

Quest **content quality** is validated by [`test/quest-validator/quest_validator.py`](../../test/quest-validator/quest_validator.py), which imports its schema from the registry. An **optional Claude Code tier-2** (`test/quest-validator/agentic_validate.py`) reads/plays quests for a deeper quality verdict; it's advisory and opt-in (see that directory's README).

## Runbook

```bash
make quest-data        # regenerate all derived data from the registry + files
make quest-normalize   # idempotently normalize quest frontmatter
make quest-validate    # content-quality validation (quest_validator.py)
make quest-network     # dependency-graph validation
make quest-audit       # UNIFIED audit: content + network + data-freshness (one report)
make quest-baseline    # the overhaul scorecard (skeleton, figures, expected output, …)
make quest-assets-check  # lint quest figures: files, alt text, captions, format, budget
make quest-knowledge-graph  # rewrite Knowledge Graph footers from frontmatter
make quest-selftest    # unit tests for the skeleton, scaffolder, normalizers and validator rules
make quest-skills      # regenerate the character-skill roadmap blocks (.claude/skills/quest-character-*)
make quest-skills-check  # verify the character skills match paths.yml + the registry
make docker-validate   # the same unified audit, in Docker (CI-parity, no host Python)
make docker-audit-tier2 MODE=review   # + Claude tier-2 in a container (needs token)
make quest-execute QUEST=pages/_quests/0001/terminal-mastery.md  # Claude RUNS the quest's snippets, isolated
```

### Running a quest's code snippets (execute mode)

`make quest-execute` has a Claude Code agent **walk a quest and actually run its runnable code snippets** (`bash`/`python`/`node`/…) in a disposable Docker container, then report which worked. The container is the isolation boundary — the agent's commands never touch the host. `quest_lib.extract_code_blocks()` deterministically inventories the runnable snippets, and the report shows `ran N/M` coverage with per-snippet `passed`/`failed`/`skipped`/`reasoned` status. It is **opt-in and advisory** (it costs money and needs `CLAUDE_CODE_OAUTH_TOKEN`); without a token it falls back to a no-cost mock. Pass `SAMPLE=N` instead of `QUEST=` to run a spread across levels, or `make quest-execute-host` to run on the host sandbox (no container — riskier).

`make quest-audit` only **validates** (it never writes files); if its freshness layer reports stale data, run `make quest-data` to regenerate, then commit.

Scaffold a new quest, then fill and validate it:

```bash
./scripts/quest/generate-placeholder-quest.sh 0110 sql-sorcery "SQL Sorcery"
# write real content, then:
python3 test/quest-validator/quest_validator.py pages/_quests/0110/sql-sorcery.md --fail-threshold 70
```

## CI gate

`.github/workflows/quest-validation.yml` enforces, on every quest PR:

- **content quality** — `quest_validator.py` on changed files (`--fail-threshold 70`); placeholders fail unless `draft: true`.
- **graph integrity** — `validate-quest-network.py` (errors fail the job).
- **non-stale data** — regenerates all derived data and fails if the committed copies differ (so a registry change must ship with regenerated data).

These should be marked **required** in branch protection (see [`.github/workflows/README.md`](../../.github/workflows/README.md)).
