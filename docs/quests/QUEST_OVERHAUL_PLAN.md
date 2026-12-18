# Quest System Overhaul Plan

> A measured review of all 231 playable quests and the tooling around them, and a six-phase plan to rewrite, harmonize, enhance, validate and illustrate them with screenshots.

**Status:** proposed; waiting on the maintainer's decisions in [§4](#4-decisions-needed-before-work-starts). **Baseline:** commit `5d4a8e3`, measured 2026-12-18. **Supersedes:** [`QUEST_BUILD_PLAN.md`](QUEST_BUILD_PLAN.md), whose placeholder-building phases are finished.

## 1. The short version

The review found five things that shape the rest of this plan.

1. **The gate that blocks pull requests is saturated.** The tier-1 validator passes 216 of 216 quests at an average of 94.8%. The execute-mode walkthroughs, which run each quest's commands in a sandbox, report 0 of 27 slices perfect, 11 failing, 14 warning and 380 open issues. The quests are well-formed, and many do not run as written.
2. **The loop finds problems and nothing fixes them.** The last walk ran on 2026-09-09. The ledger has never recorded a fix. The evidence is now far older than the 7 days the fix lane accepts.
3. **The quests come in 95 shapes.** 81 quests share one section skeleton, 83 skeletons are used by exactly one quest, and there are 238 distinct section headings. The rewards section has 13 names and the challenge section has 15.
4. **The written rules contradict the code.** The quest instructions, the template, the generator script and the validator's README disagree with the registry and the validator on required fields, tiers, permalinks and section names. They also point at 12 files that do not exist.
5. **Quests have almost no screenshots.** 5 of 231 quests contain an image. The capture scripts write to gitignored folders, the fix lane may not add image files, and there is no figure styling, image lint or size budget.

The plan runs in this order: make the rules true (Phase 0), harmonize every quest mechanically (Phase 1), build the screenshot system and pilot it (Phase 2), re-walk everything for fresh evidence (Phase 3), rewrite and illustrate in six waves from level `0000` upward (Phase 4), then keep it fresh (Phase 5).

The documentation fixes in Phase 0 and the tooling in Phase 2 can start now. Anything that encodes the skeleton or edits quests waits for the eight decisions in §4.

## 2. Baseline: what the review measured

Appendix C says how each number was produced. All counts are for the **231 playable quests** unless a row says otherwise: files with `fmContentType: quest`, leaving out the Overworld hub page, the quest template and the one level-folder README that carries that type.

### 2.1 Inventory

| Measure | Value |
| --- | --- |
| Markdown files under `pages/_quests/` | 258 |
| Playable quests | 231 (201 main, 23 side, 7 epic) |
| Level hubs (`layout: quest-collection`) | 17 |
| Quests the tier-1 validator scores | 216 (it skips the 8 in `tools/` and the 7 epic hubs in `codex/`) |
| Nodes in the dependency network | 234 |
| Body length, in words | median 1,678; 10th percentile 493; 90th percentile 2,510 |
| Quests per level, `0000` to `1111` | 27, 26, 18, 6, 9, 16, 10, 13, 13, 12, 19, 12, 17, 10, 13, 10 |

### 2.2 Two validators, two different answers

| | Tier 1: `quest_validator.py` | Tier 2: execute-mode walk |
| --- | --- | --- |
| What it checks | Frontmatter, plus whether certain sections, checkboxes, fence languages and fantasy keywords are present | Runs the quest's commands in a disposable sandbox and scores six dimensions (commands 30%, accuracy 25%, completeness 15%, clarity 15%, safety 10%, structure 5%) |
| Coverage | 216 quests | 27 slices (a slice is one character at one level); level `1111` and `codex/` are in no slice |
| Result | 216 pass, average 94.8%, 0 placeholders | 0 perfect; 2 pass, 14 warn, 11 fail; slice averages 62.0 to 93.0, mean 77.3; 380 open issues; 3 slices stuck |
| Last run | Every pull request | 2026-09-09 (130 reports from June to September, 104 runs) |
| Blocks a merge | Yes, below 70% | No |

Tier 1 cannot separate a good quest from a weak one, because every quest it scores passes. It also misses whole folders: `tools/planting-seeds.md` has 46 words of body and no objectives, and it is never scored because `tools/` is skipped.

A keyword tally over the "Issues Found" sections of the 130 reports gives the order of the recurring problems. It is a rough count and only the order should be trusted: commands that fail or cannot run as shown; placeholders the learner cannot resolve; missing steps and undefined names; objectives that are promised and never delivered; stale versions and facts; no expected output to compare against.

### 2.3 Structure drift

| Section | Distinct headings in use | The most common ones (quests) |
| --- | ---: | --- |
| Challenges | 15 | Mastery Challenges (89), Mastery Challenge (31), Quest Implementation Challenges (13), Implementation Challenge (12) |
| Rewards | 13 | Quest Rewards & Achievements (86), Rewards & Progression (51), Quest Rewards (21), Quest Rewards and Achievements (15) |
| Check your work | 11 | Quest Completion Checklist (89), Quest Validation (19), Quest Completion Validation (17), Validation (13) |
| Resources | 8 | Resources (86), Resource Codex (53), Quest Resource Codex (13), References & Resources (11), External Resources (10) |
| Next steps | 8 | Next Steps in Your Journey (85), Next Adventures (50), Your Next Epic Adventures (14), Next Steps (9) |
| Quest network | 4 | Knowledge Graph (226), Quest Network (47), Quest Network Position (34) |

- 95 distinct ordered skeletons exist. The largest covers 81 quests, the next five cover 13, 13, 11, 7 and 7, and 83 are used once.
- 67 quests have no `Chapter` heading. 80 have no validation or checklist section. 7 have no `Quest Objectives` heading, and all 7 are in `tools/`.
- Four things appear twice on the page. The layout renders the prerequisites (in the sidebar), the rewards, the quests this one unlocks and a "Quest Network" graph from frontmatter and generated data, and most bodies restate the same lists by hand. The walkthrough reports record cases where the two disagree.
- 226 quests end with a generated `Knowledge Graph` footer of wiki-links. The theme's `obsidian-wiki-links.js` turns them into links, but the generator the instructions name (`scripts/quest/add-obsidian-wiki-references.py`) is not in the repo, so the footer cannot be regenerated when dependencies change.

### 2.4 Depth, freshness and metadata

| Measure | Value |
| --- | --- |
| Thin quests (under 600 words) | 34: nine in `0010`, seven in `1010`, four each in `0000` and `0001`, three each in `1011` and `1100`, two each in `1000` and `1001` |
| Quests that mention expected output anywhere | 43 |
| Quests that record tested tool versions or a last-verified date | 0 |
| Quests whose `lastmod` is older than six months | 161 |
| Quests with an `environment:` block (drives the OS and shell switcher) | 145 |
| Quests with no dependencies declared in any direction | 33 |
| Orphaned quests (nothing links to them) | 21 |
| Dangling network edges | 12, all to the Bashcrawl hub (issue #985, PR #994 in flight) |
| Filename does not match the permalink slug | 20 |
| `author` values | 10 variants; `IT-Journey Team` on 197 |
| Quests outside a flat level folder | 8 in `tools/`, 7 in `codex/`, 10 nested under `0000/bashcrawl/` |

### 2.5 Screenshots and banners

| Measure | Value |
| --- | --- |
| Quests with at least one image in the body | 5 (36 images; 33 files under `assets/images/quests/`, 4.6 MB) |
| Quests with no visual of any kind (no image, no Mermaid diagram) | 126 |
| Quests with a `walkthrough_video` | 0 |
| Quests with a working preview banner | 91 (159 set `preview:`; 68 of those point at a file that does not exist; 72 set none) |

What exists to build on:

- `scripts/quest/walkthrough_screenshots.mjs` captures the live quest page at 390×844 and 1440×900 and renders the evidence transcript as a terminal-style image. It runs only in the dispatch-only walkthrough workflow.
- `scripts/quest/stack_capture.mjs` replays the step plan from `quest_steps.py` and screenshots the HTML the quest builds, at desktop, tablet and mobile widths, with no model call.
- The three hand-illustrated quests (`0000/install-windows-11`, `1000/forge-your-own-dev-server`, `1000/pxe-boot-server`) already follow one convention: `/assets/images/quests/<level>/<slug>/NN-kebab-name.png`, long descriptive alt text, and an italic caption line.

What is missing:

- Both capture scripts write to `/screenshots/` and `/captures/`, which are gitignored. Nothing reaches a quest.
- The fix lane may add files only under `pages/_quests/**` and `_data/quests/**`.
- There is no rule for alt text, captions, format, size or credit. `.markdownlint.json` turns MD045 (image alt text) off. The validator warns on empty Markdown alt text and checks nothing else about images.
- `assets/css/quest-system.css` has no image rules, and there is no zoom. A 1,280-pixel capture shown at 390 pixels is unreadable.
- `.lychee.toml` resolves root-relative paths against the production site, so a new image can read as a broken link until it deploys.

### 2.6 Rules that contradict the code

`AGENTS.md` says the registry and the validator win when documents disagree. These are the places they do.

| Document | What it says | What the code does |
| --- | --- | --- |
| `.github/instructions/quest.instructions.md` | Five tiers including `1111` Legend, and 5-bit levels | Four tiers, no Legend, and levels must match `^[01]{4}$` |
| Same | `epic_quest` permalinks are `/quests/codex/slug/` | The validator's pattern for `epic_quest` is `/quests/XXXX/slug/`; it never applies, because all 7 epic quests are in `codex/`, which is skipped |
| Same | `primary_technology`, `skill_focus`, `learning_style`, `quest_series` and `draft` are required; `quest_relationships` and `learning_paths` are recommended | The registry requires 12 other fields and lists those two as retired |
| Same | `make quest-audit` rebuilds the network | The audit is read-only |
| Same | The body skeleton uses `Choose Your Platform` and has no prerequisites section | The validator scores `Choose Your Adventure Platform` and `Quest Prerequisites` |
| `AGENTS.md` | Sends permalink migrations to `scripts/quest/migrate-permalinks.py` | The script is not in the repo. Agents read this file first, so this is the dead reference that reaches the most readers |
| `pages/_quests/templates/main-quest-template.md` | Carries `quest_relationships`, `learning_paths` and `quest_mapping` | All three are retired fields |
| `scripts/quest/generate-placeholder-quest.sh` | Replaces a date string and a `[quest-slug]` token | Neither string is in the template, so new quests keep the template's date and slug |
| `test/quest-validator/README.md` | Version 1.0.0, a percentage scoring split, `tool-mastery` quest types | The validator is 2.0.0 and scores points per check |
| `QUEST_BUILD_PLAN.md` (now marked superseded) | Phase 6 in progress, 147 quests | The phases are done and there are 231 quests |

Files these documents reference that do not exist: `scripts/quest/migrate-permalinks.py`, `add-obsidian-wiki-references.py`, `update-quest-links.py`, `remove-placeholder-deps.py`, `fix-quest-types.py`, `generate-network-report.sh`, `scripts/cleanup-placeholder-deps.sh`, `docs/PHASE6_PLAN.md`, the side, bonus and epic quest templates, and `.github/workflows/validate-quests.yml`.

### 2.7 What is already good

- The registry (`quest_registry.py`) is a real single source of truth for levels, tiers, vocabularies and required fields, and the generated data stays in sync with it.
- The dominant skeleton is a good one. `0110/query-optimization.md`, read in full for this review, shows the commands, real planner output and how to interpret it.
- The dependency graph has no broken dependencies and no duplicate permalinks.
- The walk engine produces specific, evidence-backed findings at about $0.75 per quest (501 quest walks for $375.73 across the 111 reports that record a cost).
- Six character skill sheets and a brand voice system already exist for rewrites to follow.

## 3. Target state: the quest quality bar

A quest is done when all ten rows hold. The third column maps each row to the proposed editorial charter (constitution §9.2).

| # | A finished quest | Checked by | Charter |
| ---: | --- | --- | --- |
| 1 | Uses the canonical skeleton in §6, in order | Tier 1 | Pedagogy |
| 2 | Has objectives that the chapters actually deliver | Tier 2, completeness | Pedagogy |
| 3 | Runs as written on every OS its `environment:` block declares | Tier 2, commands | Runs as written |
| 4 | Shows the expected output after each command sequence | Tier 1 (present), tier 2 (correct) | Runs as written |
| 5 | Ends with a check the learner can run and compare | Tier 1 | Pedagogy |
| 6 | Has a finish-line figure, and a figure at each chapter whose result is visual; a quest with nothing to see has a diagram | Asset lint | (new) |
| 7 | Records the tested versions, the date and who verified it | Tier 1 | Freshness, AI disclosure |
| 8 | Declares its place in the network: at least one inbound and one outbound link | Network audit | Pedagogy |
| 9 | Passes the brand lint and reads at the level it claims | `brand_lint`, editor | Pedagogy |
| 10 | Contains no secret-shaped strings, and warns before risky steps | Tier 2, safety | Safe |

## 4. Decisions needed before work starts

Each of these is a structural change, which the charter reserves for the maintainer. Once made, they belong in one ADR under `docs/adr/`.

| # | Decision | Recommendation | Why |
| --- | --- | --- | --- |
| D1 | Ratify the editorial charter amendment first, or run this program under it provisionally? | Ratify first | Rows 3, 4 and 7 of the quality bar come from it, and its change tiers decide who may do what in Phase 4 |
| D2 | The canonical skeleton | Adopt §6, which keeps the dominant heading wherever one exists | It moves the fewest quests, and three of its headings are already what the validator scores |
| D3 | Frontmatter or body as the source for prerequisites, rewards and next steps | Frontmatter; the body section keeps only narrative the lists cannot carry | The layout already renders the lists, and hand-kept copies drift |
| D4 | The in-body `Quest Network Position` diagrams (82 quests) | Remove those that only restate dependencies; keep hand-drawn campaign maps | The layout draws the same graph from the registry |
| D5 | The screenshot policy in §7, including the rule that terminal text stays text | Adopt | Images of plain text cannot be copied, searched or read by a screen reader, and go stale silently |
| D6 | Where images live and how large they may get | In the repo as WebP, at most 150 KB per image and 1 MB per quest, up to about 40 MB for the program | It matches the existing convention; revisit a separate media repo only if the total passes 60 MB |
| D7 | New frontmatter: a `verified:` block (date, tool versions, environment, verifier, run link) | Add it to the registry as recommended, then required once a quest passes Phase 4 | Nothing records this today, and the charter asks for it |
| D8 | The fate of quests that are empty, duplicated or off the learning path | Decide per quest in Phase 3 triage: expand, merge, or unpublish with a redirect | `tools/planting-seeds.md` and the two stack-analysis reports in `0001` are the first candidates |

Three more choices are smaller and can be settled in review: whether `tools/` quests move into their level folders (recommended; their permalinks are already level-shaped, so no URL changes), whether epic hubs in `codex/` get their own validator profile (recommended over skipping them), and whether level `1111` and the epic hubs join a character path in `_data/quests/paths.yml` so they are walked.

## 5. The plan

Work items are numbered so they can become issues. "Agent" means an existing lane or a session like this one can do it; "human" means the Warden Pact reserves it.

### Phase 0: make the rules true

No quest content changes. The aim is one set of rules, read from the registry, before 231 files are edited to match them.

| # | Work item | Who |
| --- | --- | --- |
| P0.1 | Rewrite `quest.instructions.md` from the registry: required fields, four tiers, permalink table, vocabularies, the real `make` targets | Agent |
| P0.2 | Rebuild `main-quest-template.md` on the canonical skeleton, without retired fields; add or drop the side, bonus and epic templates so the references are true | Agent |
| P0.3 | Fix `generate-placeholder-quest.sh` (date, slug, `epic_quest`) and add a test that validates its output | Agent |
| P0.4 | Rewrite `test/quest-validator/README.md` and `pages/_quests/templates/README.md` from the code | Agent |
| P0.5 | Remove or restore every missing-file reference in §2.6, starting with the one in `AGENTS.md` | Agent |
| P0.6 | Put the skeleton in `quest_registry.py` as data: section id, canonical heading, accepted aliases, and required, recommended or optional per quest type | Agent |
| P0.7 | Validator v2: read the skeleton from the registry; check order, chapters, a check-your-work section and expected-output blocks; score both `![]()` and `<img>`; align the `epic_quest` permalink rule with the choice made for `codex/`; report per-quest scores in the JSON | Agent |
| P0.8 | Bring `tools/` and `codex/` into scope (move or profile, per §4) | Agent |
| P0.9 | Add `make quest-baseline`: the measurements in §2 as one committed script, so the scorecard in §12 can be re-run | Agent |
| P0.10 | Fill in `verify/verify.yml` (its start command is empty; the dev server runs on port 4002) so evidence capture works | Agent |
| P0.11 | Mark `QUEST_BUILD_PLAN.md` superseded (done with this plan) | Agent |

P0.1 and the `AGENTS.md` part of P0.5 change agent instructions, so each needs an entry in `docs/agents/instructions-changelog.md`.

Exit: `make quest-audit`, `make docs-check` and `make test` pass; no document in §2.6 contradicts the registry; the new checks run in report-only mode and print the real distribution.

### Phase 1: harmonize mechanically

Each item is one scripted transform over the whole corpus and one pull request, reviewed by its diff statistics and by before-and-after numbers from `make quest-baseline`. No prose is rewritten here.

| # | Work item | Scope |
| --- | --- | --- |
| P1.1 | Rename section headings to the canonical ones using the alias map (Appendix B) | 137 quests |
| P1.2 | Reorder sections into canonical order where every section is already present | To be counted by P0.7 |
| P1.3 | Normalize `author`, and move model and tool credits into the `verified:` block | 34 quests |
| P1.4 | Align filenames with permalink slugs using `git mv`; permalinks stay as they are | 20 quests |
| P1.5 | Move `tools/` quests into level folders | 8 quests |
| P1.6 | Add the `environment:` block where `env_migrate.py` can infer it | Up to 86 quests |
| P1.7 | Repair preview banners: generate the 68 missing files and the 72 unset ones, then convert to WebP | 140 quests |
| P1.8 | Replace the `Knowledge Graph` footer generator, or drop the footer in favour of the layout's graph (per D4) | 226 quests |
| P1.9 | Give every orphan an inbound link and every quest without dependencies at least one | 21 and 33 quests |
| P1.10 | Bring the 17 level hubs onto one hub skeleton | 17 pages |

P1.7 uses the `zer0-image-generator` gem, which is configured to call a paid image API, so it needs the maintainer's key and go-ahead.

Exit: one skeleton family per quest type; heading variants per section at 1; `make quest-data` regenerated and committed in each pull request that touches frontmatter; tier-1 v2 still report-only.

### Phase 2: build the screenshot system and pilot it

| # | Work item | Who |
| --- | --- | --- |
| P2.1 | Add image and caption styles to `quest-system.css`, and a small click-to-zoom script; ship with before-and-after screenshots at 390 px and desktop | Agent |
| P2.2 | Give `stack_capture.mjs` an emit mode that writes cropped WebP files and a manifest into `assets/images/quests/<level>/<slug>/` | Agent |
| P2.3 | Capture real expected output from walk evidence and write it into the quest as text blocks | Agent |
| P2.4 | Asset lint (`make quest-assets-check`): file exists, path convention, format, size budget, alt text, caption, no unreferenced files, no secret-shaped text in alt or caption | Agent |
| P2.5 | Turn MD045 back on for `pages/_quests/**` | Agent |
| P2.6 | Convert the 33 existing quest images to WebP with `make compress-images-apply` | Agent |
| P2.7 | Write the authored-capture guide for third-party screens: demo identity, redaction, crop, theme, credit | Agent |
| P2.8 | Register the user-facing parts (figure styling, zoom, verified badge) in `features/features.yml` and capture `verify/` evidence | Agent |
| P2.9 | Allow the fix and capture lanes to add files under `assets/images/quests/**` | Human (workflow change) |
| P2.10 | Pilot on three quests, one per capture class: `0001/css-styling-basics` (browser artifact), one terminal quest from `0010` chosen from the ledger's worst slice, and `0001/github-pages-basics` (third-party screens) | Agent, then maintainer review |

Exit: the three pilot quests meet all ten rows of §3; the pilot's per-quest time, image count and bytes are written back into §10 to replace the estimates.

### Phase 3: re-walk everything

The September evidence is unusable, and Phase 1 will have changed every file.

| # | Work item | Who |
| --- | --- | --- |
| P3.1 | Decide the slices for level `1111` and the epic hubs in `_data/quests/paths.yml` | Maintainer |
| P3.2 | Turn the walk lane back on | Human (switch) |
| P3.3 | Walk all 231 quests once: 47 windows of five quests, about $175 at the measured $0.75 per quest | Walk lane |
| P3.4 | Triage every quest into one class from the fresh evidence: Keep, Repair, Expand, Restructure, or Merge/Retire | Agent proposes, maintainer approves the Merge/Retire list |
| P3.5 | File one brief per wave as a Fleet issue, with the quest list, classes and acceptance criteria | Agent |

Exit: every quest has a tier-2 score from this pass, and a class.

### Phase 4: rewrite and illustrate in waves

Each wave runs the per-quest work unit in §9 over its quests. Pull requests hold at most five quests, which matches the walk window and keeps review possible. The wave table and sizing are in §10.

Exit, per wave: every quest in the wave meets §3, and every slice that covers the wave's levels is perfect in the ledger.

### Phase 5: keep it fresh

| # | Work item |
| --- | --- |
| P5.1 | Make tier-1 v2 and the asset lint blocking for changed quests; raise the threshold from 70 as the distribution allows |
| P5.2 | Run the walk lane on a schedule sized to re-verify each quest inside the charter's six-month window: about nine quests a week |
| P5.3 | Re-capture automated figures on each walk and open a pull request when the pixels change beyond a threshold |
| P5.4 | Flag authored figures for re-capture when their manifest date passes the freshness window |
| P5.5 | Publish the scorecard in §12 on the quest dashboard |

### Human-only actions

The Warden Pact keeps these with the maintainer: the eight decisions in §4; any change under `.github/workflows/` (P2.9, and adding the new lints to CI); the lane switches (P3.2); the `paths.yml` structure (P3.1); the Merge/Retire list (P3.4); and merging every pull request.

## 6. The canonical skeleton (proposed)

The rule for choosing a name was to keep the heading most quests already use.

| # | Heading | Rule | Have it today | Folds in |
| ---: | --- | --- | ---: | --- |
| 0 | Opening hook: one italic paragraph, no heading | Required | n/a | |
| 1 | `## 📖 The Legend Behind This Quest` | Optional | 124 | Two one-off "Legend of…" headings |
| 2 | `## 🎯 Quest Objectives` | Required | 223 | |
| 3 | `## 🗺️ Quest Prerequisites` | Required; narrative and system setup only (D3) | 170 | Prerequisites & Preparation |
| 4 | `## 🌍 Choose Your Adventure Platform` | Required when `environment.os` lists more than one OS | 123 | Choose Your Platform Realm |
| 5 | `## 🧙‍♂️ Chapter N: <title>` | At least one; each ends with a checkpoint | 164 | The Quest Begins (19), Walkthrough (10), Quest Steps (5) |
| 6 | `## 🎮 Mastery Challenges` | Required for main and epic quests | 89 | 14 variants, 67 quests |
| 7 | `## 🤝 Quest Completion Checklist` | Required; holds at least one runnable check with expected output | 85 | 10 variants, 64 quests |
| 8 | `## 🏆 Quest Rewards & Achievements` | Optional narrative (D3) | 85 | 12 variants, 99 quests |
| 9 | `## 🗺️ Next Steps in Your Journey` | Optional narrative (D3) | 85 | 7 variants, 84 quests |
| 10 | `## 📚 Resources` | Required; official documentation first | 85 | 7 variants, 93 quests |
| 11 | `## 🕸️ Knowledge Graph` | Generated, or removed (D4) | 226 | |

A chapter checkpoint is the last block of a chapter: the command to run, the expected output as a text block, and a figure when the result is something the learner sees rather than reads.

Side quests may omit rows 1, 4 and 6. Epic hubs use a separate hub skeleton (campaign map, chapter list, completion checklist), defined with P0.8. The Bashcrawl chamber pages keep their own skeleton as a declared variant, because they wrap an embedded game.

## 7. Screenshot specification (proposed)

### 7.1 Principles

1. **A figure is proof of state.** It shows what the learner should be looking at after a step. A figure with no step and no check attached is decoration and does not belong.
2. **Terminal text stays text.** Commands and their output go in fenced blocks, with the expected output taken from a real run. A terminal image is for cases where layout or colour is the point: prompt themes, `tmux` panes, a TUI, Bashcrawl.
3. **Diagrams stay Mermaid.** A diagram is never a screenshot.
4. **Automate what the quest builds; author what a third party owns.** Pages the learner builds can be re-captured on every walk. A GitHub or cloud console screen cannot, so it carries a date and gets re-checked.

### 7.2 Capture classes

The counts are a heuristic from the step plans (`quest_steps.py`) and a count of interface verbs in the prose. Phase 3 triage replaces them with a per-quest decision.

| Class | What the learner looks at | How it is captured | Quests | Figures each |
| --- | --- | --- | ---: | --- |
| A | A page the quest builds | `stack_capture.mjs`, automatically, once P2.2 lands | 14 | 3 to 5 |
| B | A terminal session | Expected-output text from walk evidence; one finish-line terminal figure | 93 | 1 to 2 |
| C | A third-party screen: GitHub, VS Code, a cloud console, an OS installer | Authored capture with a demo identity, by hand or scripted Playwright | 11 | 6 to 10 |
| D | Program output, configuration or a concept: SQL results, plots, dashboards, architecture | Output as text; plots and dashboards saved from the sandbox run; Mermaid for concepts | 113 | 1 (a figure or a diagram) |

That is roughly 300 to 500 figures. At 80 KB each it comes to 24 to 40 MB.

### 7.3 Where figures go in a quest

- **Platform section:** setup results go inside that OS's `<details>` block. The environment switcher hides the other platforms, so an OS-specific figure placed there disappears for everyone else, which is the intent. A figure every reader needs goes outside those blocks.
- **Chapter checkpoint:** one figure when the chapter's result is visual.
- **Completion checklist:** the finish-line figure, showing the whole result.
- **Never** in the opening hook, the rewards section or the resources section.

### 7.4 Files

- Path: `assets/images/quests/<level>/<slug>/NN-kebab-description.webp`, numbered in reading order. This is the convention the three illustrated quests already follow.
- Format: WebP. SVG for vector diagrams that cannot be Mermaid. No PNG or JPEG in new work.
- Capture at device scale factor 2, crop to the region that matters, and cap the long edge at 1,600 pixels. Text in the image must be readable when the image is 390 pixels wide; if it is not, crop tighter.
- Budget: 150 KB per image, 1 MB per quest. The lint fails above either.
- Theme: capture in a dark theme where the tool has one, because the site is always dark. The figure style adds a thin border so a light capture does not glare.
- Each quest folder holds a `manifest.yml`: for each file, its class, the step it belongs to, the capture tool, the tool versions, the date and the content hash.

### 7.5 Markup

Plain Markdown, so the quest still reads correctly on GitHub and in Obsidian:

```markdown
![Browser showing three profile cards in one row, each with a round avatar and a blue button](/assets/images/quests/0001/css-styling-basics/03-card-grid-desktop.webp)

*Figure 3. Chapter 2 checkpoint: at desktop width your page shows three cards in one row.*
```

- **Alt text** says what is visible, for someone who cannot see it. It does not start with "Screenshot of".
- **The caption** names the step and says what to check. It is one italic line directly under the image, numbered within the quest.
- A third-party image carries its source and licence in the caption, as `install-windows-11.md` already does.
- Inside a list item, indent the image and its caption to the item's content so the list numbering survives.

### 7.6 Safety

- Authored captures use a dedicated demo identity. No real usernames, email addresses, hostnames, IP addresses, tokens or billing details appear, including in browser tabs and window titles.
- The existing rule against literal secret prefixes applies to alt text and captions as well as code.
- Alt text and captions never contain `{{` or `{%`, because Jekyll runs Liquid over the raw Markdown.

### 7.7 Checks

`make quest-assets-check` (P2.4) enforces: the referenced file exists; the path follows the convention; the format and size are within budget; alt text is present and is not a filename; a caption line follows; every file in the folder is referenced and is in the manifest; and no quest falls below the minimum for its class once it has passed Phase 4.

## 8. Validation ladder

| Tier | Question it answers | Tool | Runs | Blocks a merge |
| --- | --- | --- | --- | --- |
| 0 | Is it valid Markdown and one paragraph per line? | markdownlint, `make prose-oneline` | Every pull request | Yes |
| 1 | Does it follow the skeleton and schema? | `quest_validator.py` v2, network audit, data freshness | Every pull request | Yes, at 70% today |
| 1a | Are its figures present, described and within budget? | `make quest-assets-check` | Every pull request that touches a quest | After Phase 2 |
| 2 | Does it run as written? | Execute-mode walk, on a slice | On a schedule, and on every Phase 4 pull request | For Phase 4 pull requests: every touched quest at 80 or above with no failed command |
| 3 | Can a learner with no context finish it? | A fresh agent of a different role or model family (charter §9.3) | Phase 4 pull requests classed Expand or Restructure | Yes |
| 4 | Does it sound like IT-Journey and fit its level? | `brand_lint`, then the editor | Every Phase 4 pull request | Yes |

The ledger's definition of a perfect slice stays as it is: execute mode, not truncated, an average of 95 or above, and no warnings, failures or open issues.

## 9. The per-quest work unit

1. **Brief.** The wave's issue lists the quest, its class, the tier-2 findings to resolve and the figures it needs.
2. **Rewrite.** Resolve every verified finding. Make the chapters deliver each objective or remove the objective. Add a checkpoint to each chapter. Follow the brand voice and the character sheets.
3. **Run.** Walk the quest in the sandbox. Paste the real output into the expected-output blocks.
4. **Capture.** Produce the figures for the quest's class and write the manifest.
5. **Record.** Fill in the `verified:` block. Regenerate quest data if frontmatter changed.
6. **Gate.** Tiers 0 to 2 must pass, and the tier-1 score must not fall. Tier 3 applies to Expand and Restructure.
7. **Pull request.** At most five quests. It contains the before-and-after tier-1 and tier-2 scores, the figures, and a "what could go wrong for a learner" note per quest.

What each class means for the unit:

| Class | When | Work |
| --- | --- | --- |
| Keep | Canonical skeleton, tier 2 at 95 or above, no open issues | Steps 3 to 7 only |
| Repair | Tier 2 warns or fails on verified findings | All steps; the edit is limited to the findings |
| Expand | Under 600 words, or objectives the chapters do not deliver | All steps, from an approved brief, plus tier 3 |
| Restructure | A one-off skeleton that P1.1 and P1.2 could not map | All steps, plus tier 3 |
| Merge or Retire | Empty, duplicated or off the learning path | Maintainer decision; a merge moves content and keeps the old URL as a redirect |

## 10. Waves and sizing

Waves follow the learner's path. Every learner starts at `0000`, and beginners gain the most from figures.

| Wave | Levels | Quests | Thin | Class A | Class B | Class C | Class D |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 (pilot) | three quests from Phase 2, also counted in waves 2 and 3 | (3) | | (1) | (1) | (1) | |
| 1 | `0000` | 27 | 4 | 0 | 19 | 2 | 6 |
| 2 | `0001` | 26 | 4 | 7 | 9 | 4 | 6 |
| 3 | `0010`, `0011` | 24 | 9 | 3 | 8 | 0 | 13 |
| 4 | `0100` to `0111` | 48 | 0 | 4 | 24 | 4 | 16 |
| 5 | `1000` to `1011` | 56 | 14 | 0 | 27 | 1 | 28 |
| 6 | `1100` to `1111` | 50 | 3 | 0 | 6 | 0 | 44 |
| | **Total** | **231** | **34** | **14** | **93** | **11** | **113** |

Sizing, with the assumptions stated:

- **Pull requests:** Phase 0 about 9, Phase 1 about 10, Phase 2 about 6, Phase 4 about 47 (231 quests at five each). Roughly 70 in total.
- **Walk cost:** one full pass is about $175 at $0.75 per quest. Phase 3 needs one pass. Phase 4 needs at least one more walk per quest, and failing quests need more, so plan for three passes: about $525.
- **Throughput:** the walk lane's budget allows six slices per run. At the current one slice a day, a full pass takes 47 days; at six, eight days.
- **Authored captures:** class C is the only part that needs a person or a logged-in session. It is 11 quests and an estimated 90 figures, and 6 of the 11 are in waves 1 and 2.
- The rewrite time per quest is not estimated here. The pilot measures it.

## 11. Risks

| Risk | Mitigation |
| --- | --- |
| A mass rename breaks inbound heading anchors | P1.1 reports every anchor link it would break and rewrites internal ones in the same pull request |
| Mechanical changes flood review | One transform per pull request, reviewed by diff statistics and the baseline script, not line by line |
| Rewrites make quests worse | The fix lane's existing rule: keep an edit only if the tier-1 score holds and the brand lint is clean; add the tier-2 gate from §8 |
| The author grades their own work | Charter §9.4: the walker and the learner test are not the author |
| The repo grows too large | The per-image and per-quest budgets in §7.4, enforced by lint; WebP only; the 60 MB review point in D6 |
| Third-party screens go stale | The manifest date and the six-month window (P5.4); class C is kept small on purpose |
| The floating theme changes image styling | Figure styles live in the local `quest-system.css` |
| Open pull requests conflict with the codemods | Land #994 (Bashcrawl hub) and #982 (lychee config) first; run each Phase 1 transform as one short-lived pull request; new content such as #992 adopts the skeleton on arrival |
| Screenshots leak personal data | The demo identity and the redaction rules in §7.6; the lint scans alt text and captions |

## 12. Scorecard

| Measure | Baseline | Target |
| --- | ---: | ---: |
| Perfect slices in the ledger | 0 of 27 | All slices, including the new ones for `1111` and the epic hubs |
| Open tier-2 issues | 380 | 0 |
| Quests on the canonical skeleton | 81 | 231, less the declared variants |
| Heading variants per section | up to 15 | 1 |
| Quests scored by tier 1 | 216 | 231 |
| Thin quests | 34 | 0 |
| Quests with a check-your-work section | 151 | 231 |
| Quests showing expected output | 43 | 231 |
| Quests with a `verified:` block | 0 | 231 |
| Quests with an `environment:` block | 145 | 231 |
| Quests with at least one figure or diagram | 105 | 231 |
| Quests with a finish-line figure, or a diagram where there is nothing to see | not measured; at most 5 figures | 231 |
| Working preview banners | 91 | 231 |
| Orphaned quests | 21 | 0 |
| Quests with no dependencies | 33 | 0 |
| Documents in §2.6 that contradict the code | 6 | 0 |

## 13. Backlog to file

The backlog of record is GitHub Issues. Once §4 is decided, file one epic per phase and one issue per numbered work item, with the fleet labels. Phase 4 gets one issue per wave, which is also that wave's brief. Nothing has been filed yet.

## Appendix A: named cohorts

**Thin quests (34), by word count:** `tools/planting-seeds` (46), `1100/agentic-multi-agent-lifecycle-management` (300), `0010/side-quest-stats-dashboard` (314), `tools/commitments-to-clean-commits` (340), `0001/personal-site` (344), `tools/branches-and-pull-requests` (349), `0001/side-quest-avatar-forge` (365), `0010/side-quest-contribution-calendar` (376), `1010/agentic-success-criteria-and-signals` (391), `1000/azure-ascension-jekyll-deployment` (409), `tools/change-logs` (413), `tools/revolutionizing-work-with-ai-automation` (422), `1100/agentic-guardrails-and-human-in-the-loop` (424), `1100/agentic-autonomy-levels-matrix` (426), `1010/agentic-failure-root-cause-analysis` (440), `1010/automate-traffic-report` (447), `0000/hello-mac` (448), `1010/query-traffic-with-mcp` (450), `1010/agentic-state-continuity-cross-tools` (456), `1000/agentic-tool-selection-and-permissions` (464), `tools/action-triggers` (466), `1001/agentic-safe-execution-and-error-handling` (489), `0001/building-testing-git-init-script` (491), `1011/agentic-multi-agent-observability` (493), `1010/agentic-state-persistence-and-drift` (501), `1011/agentic-multi-agent-orchestration-patterns` (503), `tools/django-and-git` (518), `1011/agentic-multi-agent-failure-recovery` (522), `0001/side-quest-badge-collector` (537), `1001/agentic-dev-environment-integration` (537), `0000/bashcrawl/workshop` (561), `1010/analytics-mcp-setup` (579), `0000/bashcrawl/vault` (593), `0000/linux-fundamentals` (594).

Word count is only a signal for triage. Some quests, such as those in the agentic series, are short because their chapters are mostly code. The walk decides whether a short quest is thin.

**Quests with images today (5):** `0000/install-windows-11` (11), `1000/forge-your-own-dev-server` (18), `1000/pxe-boot-server` (4), `0000/hello-noob` (2), `0010/terminal-artificer-frontend-building` (1, its own preview banner).

**Stuck slices (3):** `data-scientist/0011`, `data-scientist/1100`, `system-engineer/1001`.

**Orphaned quests (21):** listed by `make quest-audit`; the list changes as P1.9 lands.

## Appendix B: heading alias map (starting point for P1.1)

| Canonical | Aliases to fold in |
| --- | --- |
| Mastery Challenges | Mastery Challenge; Quest Implementation Challenges; Implementation Challenge; Implementation Challenges |
| Quest Completion Checklist | Quest Validation; Quest Completion Validation; Validation; Quest Validation Checklist; Validation & Knowledge Checks |
| Quest Rewards & Achievements | Rewards & Progression; Quest Rewards; Quest Rewards and Achievements; Rewards |
| Next Steps in Your Journey | Next Adventures; Your Next Epic Adventures; Next Steps; Continue Your Journey |
| Resources | Resource Codex; Quest Resource Codex; References & Resources; External Resources; Additional Resources |
| Chapter N | The Quest Begins (its `###` chapters are promoted one level) |

Two cases need a rule, not a rename. `Campaign Completion Checklist` (5) belongs to the epic hub skeleton. `Lessons & Next Steps` (5) and `Reproduce It` (25) belong to the Self-Operating Website series and should be declared as that series' variant or split into canonical sections.

## Appendix C: how the baseline was measured

- **Tier 1 and network:** `make quest-audit` and `make content-audit` at commit `5d4a8e3`. Both passed.
- **Tier 2:** `.quests/ledger.json` (generated 2026-09-09) and the 130 reports under `test/quest-validator/walkthroughs/`. Cost per quest is the sum of `cost_usd` over the sum of `quest_count` in the 111 reports that record both.
- **Corpus numbers:** a one-off script that parsed frontmatter with PyYAML and counted body features with code fences removed. Headings were compared after stripping emoji and punctuation, lower-casing, and collapsing numbered chapter, part, step and phase headings; a skeleton is a quest's ordered list of `##` headings with repeated chapters collapsed.
- **Preview banners:** each `preview:` path was resolved against the repo root and against `assets/`.
- **Capture classes:** `quest_steps.py` run on every quest. Class A is two or more file steps that write HTML, CSS or JavaScript; class C is eight or more interface verbs in the prose; class B is three or more shell steps that apply on Linux; class D is the rest.
- **Rendering claims** were checked against `_layouts/quest.html` and one live page.

The script is not committed. P0.9 replaces it with `make quest-baseline`.
