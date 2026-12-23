---
applyTo: "pages/_quests/**/*.md"
description: "Create gamified IT-Journey quests: frontmatter schema, fantasy theme, learning objectives, and validation rules"
date: 2025-07-21T23:30:21.000Z
lastmod: 2026-12-18T00:00:00.000Z
---

# Quest Creation Instructions

Quests are IT-Journey's gamified, fantasy-themed learning units under `pages/_quests/`. They are validated by `test/quest-validator/quest_validator.py` and `scripts/quest/validate-quest-network.py` — **a quest must pass `make quest-audit` before merge**.

## 0. New Quest Authoring Workflow

Follow this sequence for every new quest so output is consistent and complete:

```mermaid
flowchart LR
  A[README-first] --> B[Plan level + type + slug]
  B --> C[Create file at level dir]
  C --> D[Fill frontmatter + body]
  D --> E["make quest-audit"]
  E --> F{Pass ≥70%?}
  F -->|no| D
  F -->|yes| G[README-last + commit artifacts]
```

| Step | Action | Details |
|---|---|---|
| 1 | **README-first** | Read `pages/_quests/README.md`, level `README.md`, and sibling quests for tone, dependencies, and gaps |
| 2 | **Plan** | Choose binary `level`, `quest_type`, kebab-case slug, difficulty, `estimated_time`, `primary_technology` |
| 3 | **Place file** | `pages/_quests/XXXX/<slug>.md` — flat in level dir, **never** nested `XXXX/slug/slug.md` |
| 4 | **Frontmatter** | All required fields (§1); `fmContentType: quest`; `layout: quest`; `draft: false` for publishable quests |
| 5 | **Permalink** | Must match `quest_type` (§3); dependency URLs use full canonical paths |
| 6 | **Body** | The canonical skeleton (§4); no `[placeholder]` brackets in dependencies or prerequisites |
| 7 | **Validate** | `make quest-data` when frontmatter or dependencies changed (it regenerates the data files), then `make quest-audit` (read-only: content, network and data freshness) |
| 8 | **README-last** | Bump `lastmod`; level hub auto-lists quests via `layout: quest-collection` — update narrative/README only when needed |
| 9 | **Commit artifacts** | Commit every file `make quest-data` rewrote (`_data/quests/*.yml`, `_data/navigation/quests.yml`, `assets/data/quest-network.json`); CI fails on stale data |

**Pre-merge gate:**

```bash
make quest-audit
# or with strict score threshold (matches future CI):
python3 test/quest-validator/quest_validator.py -d pages/_quests/ --fail-threshold 70 --summary
python3 scripts/quest/validate-quest-network.py --strict
```

## 1. Frontmatter

The schema lives in `scripts/quest/quest_registry.py` and nowhere else. This section mirrors it; when the two disagree, the registry wins and this file is the bug.

**Required** (`REQUIRED_FIELDS`; the validator errors when one is missing):

| Field | Rule | Example |
|---|---|---|
| `title` | non-empty | `"Docker Mastery: Container Orchestration"` |
| `description` | non-empty; one or two sentences | `"Learn container orchestration with Docker Compose…"` |
| `date` | ISO 8601 with milliseconds | `2025-12-01T04:21:46.000Z` |
| `level` | 4-bit binary, **quoted in YAML** | `"1100"` |
| `difficulty` | exact emoji + label | `🟢 Easy` \| `🟡 Medium` \| `🔴 Hard` \| `⚔️ Epic` |
| `estimated_time` | `N-M minutes` or `N-M hours` | `6-8 hours` |
| `quest_type` | enum | `main_quest` \| `side_quest` \| `epic_quest` \| `bonus_quest` |
| `permalink` | pattern | see §3 |
| `layout` | playable quests (set by `_config.yml` defaults) | `quest` |
| `fmContentType` | must equal | `quest` |
| `keywords` | object | `{primary: [...], secondary: [...]}` |
| `author` | non-empty | `"IT-Journey Team"` |

**Recommended** (scored, rendered on the page, or both):

| Field | Rule |
|---|---|
| `primary_technology` | lowercase slug starting with a letter: `docker` |
| `skill_focus` | a YAML list drawn from `frontend`, `backend`, `fullstack`, `devops`, `security`, `data-engineering`, `cloud`, `infrastructure`, `ai-ml` |
| `learning_style` | `hands-on` \| `conceptual` \| `project-based` \| `problem-solving` \| `guided-tutorial` \| `exploratory` |
| `quest_series`, `quest_line`, `quest_arc` | the series, campaign and story arc the quest belongs to |
| `prerequisites` | `knowledge_requirements`, `system_requirements`, `skill_level_indicators`; the first two render in the sidebar |
| `quest_dependencies` | `required_quests`, `recommended_quests`, `unlocks_quests`: full permalinks; they drive the quest graph and the previous/next links |
| `rewards` | `badges`, `skills_unlocked`, `progression_points` (an integer XP value), `unlocks_features`; rendered after the body |
| `validation_criteria` | what completing the quest proves |
| `environment` | the machines the quest is written for; drives the OS and shell switcher ([ENVIRONMENT_MATRIX](../../docs/quests/ENVIRONMENT_MATRIX.md)) |
| `verified` | `date` and `by`, plus `environment`, `versions`, `run_url`: the last time the quest was run as written. Add it only after a real run |
| `lastmod`, `draft`, `excerpt`, `preview`, `tags`, `categories` | as for any page |

**Retired — never add:** `quest_relationships`, `quest_mapping`, `learning_paths`, `related_quests`, `snippet`, `sub-title`. Dependencies go in `quest_dependencies`.

The page renders prerequisites, rewards and the quest graph from this frontmatter. Do not restate those lists in the body.

### Frontmatter skeleton

```yaml
---
title: "Quest Title: Action-Oriented Subtitle"
description: "150–300 character description of what the quest teaches."
date: 2025-12-01T04:21:46.000Z
lastmod: 2025-12-01T04:21:46.000Z
level: "1100"
difficulty: "⚔️ Epic"
estimated_time: "6-8 hours"
primary_technology: docker
quest_type: main_quest
skill_focus: [devops]
learning_style: hands-on
quest_series: "Container Mastery"
author: "IT-Journey Team"
fmContentType: quest
layout: quest
draft: false
permalink: /quests/1100/docker-mastery/
keywords:
  primary: ["docker", "containers", "orchestration"]
  secondary: ["devops", "deployment"]
tags: ["1100", docker, main_quest, devops, hands-on, gamified-learning]
categories: [Quests, DevOps, Containers]
prerequisites:
  knowledge_requirements: ["Basic CLI usage", "Linux fundamentals"]
quest_dependencies:
  required_quests:
    - /quests/0000/terminal-fundamentals/
  recommended_quests:
    - /quests/0010/bash-scripting/
  unlocks_quests:
    - /quests/1100/kubernetes-fundamentals/
rewards:
  badges: ["🏆 Container Captain"]
  progression_points: 100
environment:
  os: [macos, windows, linux]
  shell: [zsh, bash, powershell]
  variables:
    project_dir: docker-mastery
---
```

### Machine-written optional fields (do not author by hand)

`walkthrough_video` references the quest's published, CI-recorded walkthrough video and is **written only by the quest-video lane** (`scripts/quest/video_manifest.py apply`, driven by `quest-video.yml`) after a verified run is uploaded to YouTube — never authored or edited by hand (the id must correspond to a real upload). The quest layout renders it via `_includes/quest/quest-video.html`; leave the block alone when editing a quest, and keep it intact when migrating frontmatter:

```yaml
walkthrough_video:
  provider: youtube
  id: <YouTube video id>
  url: https://www.youtube.com/watch?v=<id>
  recorded: 'YYYY-MM-DD'
  run_url: <the CI run whose sealed evidence the video replays>
```

### Level README frontmatter (not playable quests)

Level hub `README.md` files use different defaults:

| Field | Value |
|---|---|
| `layout` | `quest-collection` |
| `level` | quoted 4-digit binary: `"0001"` — never decimal (`1`, `64`) |
| `permalink` | `/quests/XXXX/` |
| `fmContentType` | omit or use collection-appropriate type — **not** `quest` |

Template: `pages/_quests/templates/level-readme-template.md`

## 2. Binary Level System

Levels are 4-bit binary (`0000`–`1111`) encoding difficulty:

| Range | Tier | Audience |
|---|---|---|
| `0000`–`0011` | 🌱 Apprentice | Foundation skills |
| `0100`–`0111` | ⚔️ Adventurer | Applied skills |
| `1000`–`1011` | 🔥 Warrior | Professional skills |
| `1100`–`1111` | ⚡ Master | Advanced expertise, leadership and innovation |

There are four tiers and sixteen levels. There is no "Legend" tier and no 5-bit level; 👑 is the `epic_quest` icon, not a tier.

## 3. Permalink Convention

Every quest must have a `permalink` that follows the canonical pattern, and it **must match** the page's `quest_type` (or `fmContentType`). Side quests are **flattened**: they live at `/quests/XXXX/<slug>/` like main quests — there is no `/side-quests/` segment. This is the rule `test/quest-validator/quest_validator.py` enforces and `scripts/quest/quest_registry.py` (`canonical_permalink`) generates; it matches the table in the root `AGENTS.md`.

### Mapping table

| Page | Permalink pattern | Example |
|---|---|---|
| `main_quest` / `side_quest` / `epic_quest` in a level directory | `/quests/XXXX/<slug>/` | `/quests/0001/docker-fundamentals/`, `/quests/0000/bash-run/` |
| `bonus_quest`, `fmContentType: codex`, or any page in `pages/_quests/codex/` (quest-forge epic hubs and chapters) | `/quests/codex/<slug>/` | `/quests/codex/relic-raisers/` |
| Level README (`layout: quest-collection`) | `/quests/XXXX/` | `/quests/0001/` |
| `fmContentType: documentation` / `template` | `/quests/docs/<slug>/` / `/quests/templates/<slug>/` | — |

Where `XXXX` is the 4-digit binary level (e.g. `0000`, `0001`, `0100`), and `<slug>` is lowercase kebab-case derived from the filename (without `.md`).

### Full regex (used by the validator)

```
^/quests/([01]{4}/[a-z0-9][a-z0-9-]*|[01]{4}|codex/[a-z0-9][a-z0-9-]*|templates/[a-z0-9][a-z0-9-]*|tools/[a-z0-9][a-z0-9-]*|docs/[a-z0-9][a-z0-9-]*)/$
```

### Filesystem layout

Quest `.md` files live directly inside their level directory:

```
pages/_quests/
  0000/                       # level directory
    README.md                 # permalink: /quests/0000/  layout: quest-collection
    terminal-fundamentals.md  # permalink: /quests/0000/terminal-fundamentals/
    bash-run.md               # side_quest → /quests/0000/bash-run/ (flattened)
  codex/
    relic-raisers.md          # epic_quest hub → /quests/codex/relic-raisers/
  0001/
    docker-fundamentals.md    # permalink: /quests/0001/docker-fundamentals/
```

Do **not** create single-file subdirectories like `0000/hello-cloud/hello-cloud.md` — the file belongs directly at `0000/hello-cloud.md`.

Asset files (scripts, images) may remain in subdirectories (e.g. `0000/hello-cloud/install.sh`).

### `redirect_from` policy

Canonical URLs are the source of truth. Add `redirect_from:` entries **only** when migrating a quest's permalink (slug or level change) to preserve external inbound links and any in-flight bookmarks during the transition. **New quests must not ship with `redirect_from`.**

When migrating, add the old permalink to `redirect_from` by hand in the same commit. After the migration commit, audit internal references and update them to the new canonical URL; `redirect_from` is a safety net for outside-the-repo callers, not a substitute for fixing internal links.

### Dependency URLs

URLs in `quest_dependencies.required_quests`, `recommended_quests`, and `unlocks_quests` must use **full canonical paths** (leading slash, trailing slash). Never use bare slugs or legacy `gh-600` paths.

Use `# planned quest` suffix for quests that do not exist yet — the network validator skips these:

```yaml
quest_dependencies:
  required_quests:
    - /quests/0000/terminal-fundamentals/
  unlocks_quests:
    - /quests/0010/advanced-networking/ # planned quest
```

## 4. Body Structure

The canonical skeleton is data: `SKELETON_PROFILES` in `scripts/quest/quest_registry.py`. Print it with `python3 scripts/quest/quest_registry.py`. Sections appear in this order, with these exact headings:

| # | Heading | Main quest | Side quest |
|---:|---|---|---|
| 0 | *Opening hook: one italic paragraph, no heading* | required | required |
| 1 | `## 📖 The Legend Behind This Quest` | optional | optional |
| 2 | `## 🎯 Quest Objectives` | **required** (validator error) | **required** |
| 3 | `## 🗺️ Quest Prerequisites` | required | required |
| 4 | `## 🌍 Choose Your Adventure Platform` | required when `environment.os` lists more than one OS | same |
| 5 | `## 🧙‍♂️ Chapter N: <title>` | at least one | at least one |
| 6 | `## 🎮 Mastery Challenges` | required | optional |
| 7 | `## 🏆 Quest Rewards & Achievements` | optional | optional |
| 8 | `## 🗺️ Next Steps in Your Journey` | optional | optional |
| 9 | `## 📚 Resources` | required | required |
| 10 | `## 🤝 Quest Completion Checklist` | required | required |
| 11 | `## 🕸️ Knowledge Graph` | generated | generated |

Epic campaign hubs in `pages/_quests/codex/` and the Bashcrawl chambers have their own profiles (`epic_hub`, `chamber`) in the registry. A series may add sections of its own between the canonical ones; it may not rename a canonical one.

The validator reports skeleton findings as **advisories**: they are listed but do not change the score while the existing quests are being harmonized. Write new quests to the skeleton anyway.

Rules that apply inside the sections:

1. **Objectives** are `- [ ]` checkboxes, and every one is delivered by a chapter or a challenge. If nothing in the quest teaches it, remove it.
2. **Every code fence has a language tag** (` ```bash `, ` ```python `). No bare ` ``` `.
3. **Every chapter ends with a checkpoint:** the command to run and, in a ` ```text ` block, the output it printed when you ran it. Paste real output; never write it from memory.
4. **Prerequisites, rewards and next steps:** the page renders the lists from frontmatter. Use the body section only for what a list cannot carry, such as a pre-flight command or a sentence of advice.
5. **The completion checklist** holds at least one check the learner can run and compare.
6. **Platform paths** go under `### 🍎 macOS Kingdom Path`, `### 🪟 Windows Empire Path`, `### 🐧 Linux Territory Path` and `### ☁️ Cloud Realms Path`, each in a `<details markdown="1">` block. List only the platforms you provide, and match `environment.os`. The page hides a heading's section from readers on another platform only when the heading is written as a platform label: it starts with the platform's name (`### 🪟 Windows — Winget`), or is an h3 or h4 that ends `on macOS` or `(macOS)`. Use that form for a per-OS step inside a chapter. A heading that only mentions a platform stays visible to everyone; the rule is `platform_for_heading()` in `quest_registry.py` ([ENVIRONMENT_MATRIX](../../docs/quests/ENVIRONMENT_MATRIX.md)).
7. **Fantasy framing** wraps the content and never replaces it: RPG metaphors and the heading emoji above.

Start from `pages/_quests/templates/main-quest-template.md`, or scaffold a draft:

```bash
./scripts/quest/generate-placeholder-quest.sh 0110 sql-sorcery "SQL Sorcery" --difficulty medium --skill backend
```

## 5. Figures and Diagrams

- **A figure shows the state the learner should be in after a step.** Put one at a chapter checkpoint when the result is something to look at, and one in the completion checklist showing the finished result. A figure with no step attached is decoration; leave it out.
- **Terminal text stays text.** Commands and output go in fenced blocks. Use a terminal image only when layout or color is the point (a prompt theme, `tmux` panes, a TUI).
- **Files** live at `assets/images/quests/<level>/<slug>/NN-kebab-description.webp`, numbered in reading order.
- **Markup** is plain Markdown: the image, a blank line, then one italic caption line that names the step and says what to check.
- **Alt text** describes what is visible. It does not start with "Screenshot of", and it never contains `{{` or `{%`.
- **Third-party screens** (GitHub, a cloud console, an OS installer) are captured with a demo identity, or taken from openly licensed vendor documentation and credited in the caption with the source and license.
- **Diagrams stay Mermaid**, and a page with one needs `mermaid: true`. Do not add a diagram that only restates `quest_dependencies`: the page already draws the quest graph from the registry.

The full specification is in [`docs/quests/SCREENSHOTS.md`](../../docs/quests/SCREENSHOTS.md).

## 6. Quest Types

| Type | Icon | Scope | Permalink |
|---|---|---|---|
| `main_quest` | 🗡️ | Core storyline for a level | `/quests/XXXX/slug/` |
| `side_quest` | ⚔️ | Focused enhancement, 15–60 min | `/quests/XXXX/slug/` |
| `bonus_quest` | 🎁 | Optional advanced exploration | `/quests/codex/slug/` |
| `epic_quest` | 👑 | Multi-session campaign | `/quests/XXXX/slug/` in a level folder; `/quests/codex/slug/` for a campaign hub that lives in `codex/` |

## 7. Difficulty Targeting

| Difficulty | Time | Prerequisites | Validation |
|---|---|---|---|
| 🟢 Easy | 15–45 min | Minimal | Basic functionality demo |
| 🟡 Medium | 45–120 min | One related easy quest | Working integration |
| 🔴 Hard | 2–4 h | Multiple foundation quests | Production-quality solution |
| ⚔️ Epic | 4+ h, multi-session | Demonstrated proficiency | Portfolio artifact |

## 8. Fantasy-to-Technical Glossary

Use this mapping consistently for narrative cohesion:

| Technical | Fantasy framing |
|---|---|
| Programming | Binary incantation / algorithm weaving |
| IDE / Editor | Processing crystal / bit forge |
| Debugging | Error-bit hunting / logic correction |
| Deployment | Digital manifestation / binary summoning |
| Git | Chronicle branching / timeline weaving |
| Testing | Truth-table trials / binary verification |
| Database | Information vault / memory archive |
| API | Interface protocol / service gateway |
| Documentation | Digital codex |

Keep technical accuracy intact — fantasy is a wrapper, never a substitute.

This table is only the authoring quick-reference. The **complete canonical lexicon** (~120 entries: geography, classes, spellcraft, chronomancy, bestiary, artifacts, great works, law, words of power) lives at `pages/_quests/codex/glossary.md` (rendered at `/quests/codex/glossary/`) and is the single source of naming truth for quest narrative:

- **Don't mint synonyms** for anything the glossary already names — one realm, one dragon.
- **New coinages land in the glossary first**: add the entry there in the same PR, then use it in your quest.

## 9. Validation Workflow

Run before every commit:

```bash
# Regenerate the generated data after frontmatter or dependency edits, then commit it
make quest-data

# Full audit (read-only: content + network + data freshness)
make quest-audit

# Individual steps
make quest-validate        # content validator across pages/_quests/
make quest-network         # dependency graph check (quest-network-strict fails on warnings)
make quest-baseline        # the overhaul scorecard: skeleton, figures, expected output, …

# Single file
python3 test/quest-validator/quest_validator.py pages/_quests/1100/docker.md

# Docker (preferred in containerized dev)
docker-compose run --rm quest-validator \
  python3 /app/test/quest-validator/quest_validator.py -d /app/pages/_quests/
```

### Score thresholds

| Score | Status | Action |
|---|---|---|
| 90–100% | ✅ Excellent | Commit |
| 80–89% | ⚠️ Good | Optional polish |
| 70–79% | ⚠️ Acceptable | Address warnings; meets merge threshold |
| < 70% | ❌ Failing | **Must fix before commit/merge** |

CI will enforce `--fail-threshold 70` and block on validator/network errors.

## 10. Common Validation Errors

| Error | Fix |
|---|---|
| Missing `fmContentType` | Add `fmContentType: quest` |
| Missing `layout` | Add `layout: quest` for playable quest pages |
| Bad `difficulty` format | Use exact `"⚔️ Epic"` (emoji + label, quoted) |
| Code block without language | Change ` ``` ` to ` ```bash ` (or appropriate) |
| Missing `## 🎯 Quest Objectives` | Add the section with `- [ ]` checkboxes |
| Bad `permalink` | Match the pattern in §3: a level-folder quest → `/quests/XXXX/slug/`; a page in `codex/` or a `bonus_quest` → `/quests/codex/slug/` |
| `quest_type` / permalink mismatch | `main_quest`/`side_quest` → `/quests/XXXX/slug/` (no `/side-quests/` segment); `bonus_quest` → `/quests/codex/slug/` |
| Broken dependency URL | Use full path `/quests/XXXX/slug/`; add `# planned quest` if not yet authored |
| `undefined method 'gsub' for Integer` | Quote numeric tags — `- "1100"` not `- 1100` |
| Stale generated data | Run `make quest-data` and commit what it rewrote |
| Decimal `level` on README | Use quoted binary `"0001"` not `1` or `64` |

## 11. Integration Requirements

When you add a quest, also:

1. Run `make quest-data` if frontmatter or dependencies changed and commit what it rewrote, then run `make quest-audit`.
2. Verify the quest appears on its level hub (`/quests/XXXX/`) — level READMEs use `layout: quest-collection`.
3. Use canonical permalinks in all cross-links (body, Mermaid, `quest_dependencies`) — not relative `../slug.md` paths in published content when a permalink exists.
4. For new levels or nav gaps, run `make quest-nav` to refresh `_data/navigation/quests.yml`.
5. Bump `lastmod` on any quest or README you modify.
6. Run `make quest-knowledge-graph` to write the `## 🕸️ Knowledge Graph` footer from frontmatter. It links the level hub and the quest's dependencies by their current page titles, which is what a `[[wiki link]]` resolves against; do not write those links by hand.
7. Optionally reference the quest from `pages/_quests/home.md` character-path sections when it fits a learning path.

### New quest checklist (copy before opening PR)

- [ ] File at `pages/_quests/XXXX/<slug>.md` (flat, not nested)
- [ ] `fmContentType: quest`, `layout: quest`, `draft: false`
- [ ] `permalink` matches `quest_type` pattern
- [ ] `level` quoted; numeric tags quoted in YAML lists
- [ ] `quest_dependencies` use full canonical URLs (no placeholders)
- [ ] `rewards.progression_points` set
- [ ] Body follows the canonical skeleton (§4), in order, with the exact headings
- [ ] `## 🎯 Quest Objectives` with checkboxes, each delivered by a chapter or challenge
- [ ] Code blocks have language tags; multi-platform sections match `environment.os`
- [ ] Every chapter ends with a checkpoint showing real output
- [ ] Figures (§5) where the result is visual, each with alt text and a caption
- [ ] `make quest-audit` passes (≥70% score, zero network errors)
- [ ] Generated data committed if frontmatter or the graph changed (`make quest-data`)
- [ ] `lastmod` updated

## Voice & brand

Quests use the `quest-fantasy` voice profile — gamified, encouraging, emoji-rich. **Structure** stays governed by this file; **voice/tone** and the discouraged-terms list live in the brand store: [`_data/brand/sections/quest.md`](../../_data/brand/sections/quest.md) and [`brand.instructions.md`](brand.instructions.md). The CMS engine flags brand drift advisorily (`make cms-all`); emoji density is **not** policed for quests, and `powerful` is relaxed as fantasy flavor.

---

**Related:** [`features.instructions.md`](features.instructions.md) · [`docs.instructions.md`](docs.instructions.md) · [`brand.instructions.md`](brand.instructions.md) · [`../prompts/write-quest.prompt.md`](../prompts/write-quest.prompt.md) · canonical frontmatter schema in [`../FRONTMATTER.md`](../FRONTMATTER.md) · script runbook in [`../../scripts/quest/README.md`](../../scripts/quest/README.md).
