# Quest Validator

Checks for the quests under `pages/_quests/`. `quest_validator.py` is at version 2.1.0.

| Tier | Tool | Question it answers | Cost |
| --- | --- | --- | --- |
| 1 | `quest_validator.py` | Is the quest shaped right? Frontmatter, permalink, a few headings, fence languages, Liquid safety. Deterministic. | Free |
| 2 | `agentic_validate.py` | Does the quest work? An agent reads the quest and, in `execute` mode, runs its commands. | Uses a Claude Code login |

`scripts/quest/quest_audit.py` (`make quest-audit`) runs tier 1 together with the dependency-network check and the generated-data check, and prints one report.

The rules themselves (field lists, vocabularies, the body skeleton) are data in [`scripts/quest/quest_registry.py`](../../scripts/quest/quest_registry.py). The validator imports them. If this README and the code disagree, the code is right.

## What is in this folder

| Path | What it is |
| --- | --- |
| `quest_validator.py` | Tier 1. |
| `agentic_validate.py`, `agentic/` | The tier-2 command and its engine (loader, prompts, runner, schema, report). |
| `test-agentic.sh` | Offline test suite for tier 2 (`make quest-validate-agentic-selftest`). |
| `test-validator.sh` | An older Docker smoke test. Its first test validates `pages/_quests/testing-quests-with-recurrisive-questing.md`, which is not in the repo, so the script fails there. |
| `requirements.txt` | The one dependency: PyYAML. |
| `walkthroughs/` | Session reports written by the quest walkthrough lane, named `<date>-<character>-<level>.md`. They are machine-written and excluded from the one-paragraph-per-line gate. |

## Run tier 1

```bash
# One quest
python3 test/quest-validator/quest_validator.py pages/_quests/0110/query-optimization.md

# Every scored quest, with the aggregate summary (this is `make quest-validate`)
python3 test/quest-validator/quest_validator.py -d pages/_quests/ --summary

# Also list the checks that passed
python3 test/quest-validator/quest_validator.py pages/_quests/0110/query-optimization.md -v

# The gate CI applies to each changed quest
python3 test/quest-validator/quest_validator.py pages/_quests/0110/query-optimization.md --summary --fail-threshold 70
```

It needs Python 3 and PyYAML (`pip install -r test/quest-validator/requirements.txt`). Run it from the repository root with repo-relative paths. Without `-c`, it looks for `_config.yml` in the current directory and the two above it, and it decides what to skip from the folder names in the path you pass.

| Flag | Effect |
| --- | --- |
| `quest_file` | Validate one file. |
| `-d`, `--directory DIR` | Validate the files under `DIR`. |
| `--pattern GLOB` | Which files `-d` picks up. Default `*.md`. |
| `--no-recursive` | With `-d`, do not descend into subfolders. |
| `-v`, `--verbose` | Also print the `Information` list: each check that passed and each skip reason. |
| `--summary` | Add the score distribution, the per-level breakdown, the top errors and warnings, and the skeleton block to the summary. |
| `--fail-threshold N` | Add an error to any quest that scores below `N` percent. Default `0`, which is off. |
| `--exclude-drafts` | Skip quests with `draft: true`. |
| `--strict` | Exit 1 when any quest has a warning. |
| `--skeleton MODE` | `report` (default): skeleton findings are advisories. `warn`: they are warnings. `off`: skip them. |
| `-r`, `--report FILE` | Write the full results as JSON. `--json FILE` does the same. |
| `-c`, `--config FILE` | The `_config.yml` to read defaults from. |

The exit code is `0` when no quest failed. It is `1` when a quest failed, when `--strict` is set and any warning exists, or when the file or directory is not found.

## Which files it scores

A file is scored when all of these hold:

- Its frontmatter does not set `fmContentType` to something other than `quest`.
- Its name is not `README.md`, `INDEX.md` or `HOME.md` (any case), and is not an all-caps name with an underscore such as `NETWORK_REPORT.md`.
- No folder between `pages/_quests/` and the file is named `templates`, `docs`, `inventory` or `scripts`. Folders above the collection do not count, so a clone under a folder called `tools` is scored as usual.
- With `--exclude-drafts`, it is not a draft.

The folder list is the registry's `SKIP_SUBDIRS` and `UNSCORED_SUBDIRS`, plus `scripts`. `UNSCORED_SUBDIRS` is empty: every quest folder, `codex/` included, is scored.

A skipped file named on the command line prints `PASSED` with a score of `0/0`. Run with `-v` to see the `Skipped:` reason. In a directory run a skipped file is left out of the totals.

## What tier 1 checks

Each check adds its points to the score when it passes and to the maximum when it applies. The score is points earned over points possible, as a percentage.

| Check | Points | If it does not pass |
| --- | ---: | --- |
| Each of the 12 fields in `REQUIRED_FIELDS` is present and not empty. A field counts as present when `_config.yml` sets a default for it on a path that matches the file, except `permalink`, which the quest must set itself. | 1 each | Error |
| Each enhanced field is present: `quest_line`, `quest_arc`, `prerequisites`, `quest_dependencies`, `rewards`, `validation_criteria` | 1 each | Warning |
| `level` is four binary digits | 5 | Error |
| `difficulty` is one of `DIFFICULTIES` | 5 | Error |
| `quest_type` is one of `QUEST_TYPES` | 5 | Error |
| `estimated_time` reads `N minutes`, `N-M minutes`, `N hours` or `N-M hours` | 2 | Warning |
| `permalink` is canonical for the quest type | 5 | Error |
| The body has `## 🎯 Quest Objectives` | 3 | Error, or a warning when `draft: true` |
| The body has `## 🗺️ Quest Prerequisites` | 3 | Warning |
| The body has `## 🌍 Choose Your Adventure Platform`. Not counted when `environment.os` lists exactly one operating system. | 3 | Warning |
| Every code fence has a language tag. Counted only when the quest has a fence. | 5 | Warning |
| The body has at least one `- [ ]` checkbox | 5 | Warning |
| Fantasy framing, from six keyword groups: four or more present earns 10, two or three earns 5 with a warning, fewer earns 0 with a warning | 10 | Warning |
| Every image has alt text, for both `![alt](src)` and `<img>` outside code. Counted only when the quest has an image. | 3 | Warning |
| A level-2 or deeper heading contains "Resource", "Reference" or "Citation" | 5 | Warning |

The maximum is 77 when every check applies, 74 for a quest with no images, and 69 for a quest with no images and no code fences. A missing required field is an error and is left out of both sides of the score.

These checks carry no points:

| Check | Result |
| --- | --- |
| `primary_technology` is all digits | Error |
| The four-digit folder in the path differs from `level` | Error |
| The counts of Liquid `raw` and `endraw` tags differ | Error |
| Placeholder content: the registry's placeholder marker or tokens, three or more template tokens such as `[Requirement 1]`, or fewer than 20 non-blank body lines | Error, or a warning when `draft: true` |
| The score is below `--fail-threshold` | Error, or a warning when `draft: true` |
| The filename slug differs from the permalink slug | Warning |
| The level in the permalink differs from `level` | Warning |
| An image `src` that starts with `/` has no file in the repo | Warning |

Permalink rules: it must start with `/quests/`, must not contain `../` or `README`, and must not use the old `/quests/level-XXXX-slug/` form. `main_quest`, `side_quest` and `epic_quest` use `/quests/XXXX/slug/`. `bonus_quest`, and any file in a `codex` folder, uses `/quests/codex/slug/`.

A quest fails when it has at least one error. Warnings never fail a quest. With `--strict` they make the run exit 1.

### Advisories

Advisories are report-only. They never change the score or the pass/fail result.

| Advisory | Raised when |
| --- | --- |
| `Skeleton: missing section` | A required section of the quest's skeleton profile is absent. |
| `Skeleton: rename` | A heading matches a section by a legacy title or with a different emoji, or a chapter heading is not in the `<emoji> Chapter N: <title>` form (🧙‍♂️ is the default emoji; a chapter may keep its own). |
| `Skeleton: sections out of canonical order` | A section comes after one it should precede. Not checked for the `epic_hub` profile. |
| `No expected output shown for any command` | The quest has a runnable fence, no prose such as "you should see" or "expected output", and no output fence (`text`, `console`, `output`, `plaintext`, `log`, `txt`) opening within six lines after a runnable fence closes. |
| `No 'verified:' block` | The frontmatter has no `verified:` mapping with `date` and `by`. |

`--skeleton warn` turns advisories into warnings, so `--strict` then fails on them. `--skeleton off` skips them.

## The body skeleton

`python3 scripts/quest/quest_registry.py` prints the level table and the skeleton of the `quest` profile:

```text
Body skeleton (quest profile)
  optional     ## 📖 The Legend Behind This Quest
  required     ## 🎯 Quest Objectives
  required     ## 🗺️ Quest Prerequisites
  conditional  ## 🌍 Choose Your Adventure Platform
  required     ## 🧙‍♂️ Chapter N: <title>
  required     ## 🎮 Mastery Challenges
  optional     ## 🏆 Quest Rewards & Achievements
  optional     ## 🗺️ Next Steps in Your Journey
  required     ## 📚 Resources
  required     ## 🤝 Quest Completion Checklist
  optional     ## 🕸️ Knowledge Graph
```

`conditional` applies to the platform section: it is required only when `environment.os` in the frontmatter lists more than one operating system.

The registry's `SKELETON_PROFILES` defines four profiles:

| Profile | Applies to | Compared with `quest` |
| --- | --- | --- |
| `quest` | `main_quest`, and any page no other profile claims | |
| `side` | `side_quest` and `bonus_quest` | `## 🎮 Mastery Challenges` is optional |
| `epic_hub` | `epic_quest` pages in a `codex` folder | Its own section list (campaign map, chapter index). Order is not checked. |
| `chamber` | Pages in a `bashcrawl` folder | Its own section list (play, cheatsheet, walkthrough). |

Legacy titles that map to a section are in `SECTION_ALIASES`. A heading that starts with Part, Phase, Step, Stage, Act, Lesson or Module and a number counts as a chapter and is accepted as written. Level-2 headings that belong to no section are listed under `extra` in the JSON report and are not reported as a problem.

## Reading the output

```text
============================================================
Quest: query-optimization.md
============================================================
✅ PASSED - Excellent quest quality!

📊 Quality Score: 74/74 (100.0%)

🧭 Advisories — report-only (1):
   • No 'verified:' block (date, by) recording the last run as written

============================================================
VALIDATION SUMMARY
============================================================
Total Quests:     1
  Complete:       1
  Placeholders:   0
Passed:           1 ✅
Failed:           0 ❌
Total Errors:     0
Total Warnings:   0
Average Score:    100.0%
============================================================
```

- The status line is `PASSED - Excellent quest quality!` (no errors, no warnings), `PASSED - With warnings`, or `FAILED - Needs improvement` (at least one error).
- `Errors`, `Warnings` and `Advisories` are listed under the score when there are any. `Information` appears with `-v`.
- `Placeholders` counts quests with placeholder content, drafts included.
- With `--summary`, the summary adds `SCORE DISTRIBUTION`, `PER-LEVEL BREAKDOWN`, `TOP ERRORS`, `TOP WARNINGS` and `SKELETON AND QUALITY BAR (report-only)`. The last block counts quests on the canonical skeleton, quests that show expected output, quests with a `verified:` block and quests with at least one figure.

The JSON report holds the same totals (`total`, `passed`, `failed`, `complete`, `placeholders`, `total_errors`, `total_warnings`, `average_score`, `score_distribution`, `level_stats`, `top_errors`, `top_warnings`, `skeleton`) and a `results` list. Each result has `quest_file`, `passed`, `score`, `max_score`, `score_pct`, `errors`, `warnings`, `advisories`, `info`, `is_placeholder`, `skeleton` (`profile`, `conformant`, `missing`, `renames`, `out_of_order`, `extra`) and `signals` (`expected_output`, `verified`, `figures`).

## The unified audit

```bash
make quest-audit           # content + network + freshness + character skills
make quest-audit-strict    # the same, with content and network warnings as failures
make quest-audit-report    # the same, and writes quest-audit-report.json
make docker-validate       # the same audit in a Python container, with no host Python
python3 scripts/quest/quest_audit.py --changed pages/_quests/0110/query-optimization.md
python3 scripts/quest/quest_audit.py --help
```

| Layer | What runs | Fails the audit |
| --- | --- | --- |
| `content` | Tier 1 over `pages/_quests/`, or over the `--changed` files, with a 70% threshold per quest (`--fail-threshold`) | Yes |
| `network` | `scripts/quest/validate-quest-network.py`. Errors: a dependency that resolves to no quest, a cycle of required quests, a duplicate permalink, frontmatter that does not parse, and a committed `quest-network.json` that is unreadable or repeats a node id. Orphans, retired fields and out-of-vocabulary `level`, `difficulty` and `quest_type` values are warnings. It does not check required fields. | Yes, on errors |
| `freshness` | Runs the data generators, compares the generated files it tracks with the committed copies, then restores them. Skipped with `--changed`. | Yes, unless `--freshness-warn` |
| `skills` | Compares the character skill sheets with `_data/quests/paths.yml` and the registry. Skipped with `--changed`. | No, unless `--skills-gate` |
| `tier2` | Off unless `--tier2 review` or `--tier2 execute` | No, unless `--tier2-gate` |

The report has one line per layer, each followed by up to 25 of its errors and 8 of its warnings, then `AUDIT PASSED` or `AUDIT FAILED`. The layer lines look like this:

```text
⚠️ content — 224/224 quests pass (avg 95.0%), 0 failed, 0 placeholder(s); skeleton (report-only): 91/224 conformant
⚠️ network — 243 nodes, 0 broken dep(s), 0 dup permalink(s), 21 orphan(s)
✅ skills (advisory) — 6 character skills in sync with paths.yml + registry
```

A layer marked ⚠️ has warnings and still passes. The exit code is `1` only when a gating layer fails. When the freshness layer reports stale data, run `make quest-data` and commit the result.

## Baseline and tests

```bash
python3 scripts/quest/quest_baseline.py               # the overhaul scorecard, as a table (`make quest-baseline`)
python3 scripts/quest/quest_baseline.py --markdown    # the same, as a Markdown table for a pull request
python3 scripts/quest/test_skeleton.py                # unit tests for the skeleton data and its analysis
make quest-selftest                                   # the unit tests of the quest tooling
make quest-validate-agentic-selftest                  # offline tests for tier 2
```

`quest_baseline.py` measures the corpus against the scorecard in the [quest overhaul plan](https://github.com/bamr87/it-journey/blob/main/docs/quests/QUEST_OVERHAUL_PLAN.md). It is read-only unless you pass `--json FILE`, which saves a run. `--compare FILE` shows what changed since a saved run.

## In CI

`.github/workflows/quest-validation.yml` runs on pull requests that touch `pages/_quests/**/*.md`, `test/quest-validator/**` or `scripts/quest/**`.

- **Changed quests.** Each changed quest file is validated with `--summary --fail-threshold 70`. The job posts one results comment and fails when any file has an error or scores below 70%.
- **Network.** `validate-quest-network.py` runs over the whole tree.
- **Full audit.** On pushes to `main` that touch quests, on a weekly schedule, and on a manual dispatch with `full_audit` set to `true`, `quest_audit.py` runs in the `quest-audit` Docker service with the same 70% threshold and uploads `quest-audit-report.json`.

## Tier 2: agentic validation

`agentic_validate.py` gives each quest to the `claude` CLI in a temporary folder and gets back a structured verdict. The agent scores six dimensions from 0 to 5. The overall score out of 100 is computed in Python from fixed weights.

| Dimension | Weight |
| --- | ---: |
| Commands & code work | 30% |
| Technical accuracy | 25% |
| Completeness | 15% |
| Clarity & followability | 15% |
| Safety | 10% |
| Structure & pedagogy | 5% |

By default a quest passes at 80 or above, warns from 60 and fails below 60.

- `--mode review` is the default. The agent may only read the quest.
- `--mode execute` lets the agent run the quest's commands. Web tools, `sudo`, `curl` and `wget` are denied. The temporary folder is not a hard boundary, so use a container or a CI runner: `make quest-execute QUEST=<file>` runs it in Docker.

```bash
make quest-validate-agentic-mock    # synthetic verdicts: no login, no cost
python3 test/quest-validator/agentic_validate.py pages/_quests/0101/secrets-management.md --dry-run
python3 test/quest-validator/agentic_validate.py pages/_quests/0101/secrets-management.md
make quest-validate-agentic SAMPLE=5 MODE=execute
```

`--dry-run` prints the command and prompts without calling the CLI. `python3 test/quest-validator/agentic_validate.py --help` lists every flag and the exit codes.

The `claude` CLI handles authentication: a local login, or the `CLAUDE_CODE_OAUTH_TOKEN` environment variable in CI. When `ANTHROPIC_API_KEY` is also set, each call gets one credential, OAuth first, and the key is used only when OAuth is refused. `QUEST_QA_AUTH_ORDER` or `AI_AUTH_ORDER` changes the order.

The exit code is `0` when at least one quest was scored and no gate failed. It is `1` when a quest is below `--fail-threshold` or nothing was scored for another reason, `2` when nothing was scored because of a rate limit or there was nothing to run (no quest matched, or the CLI is missing), and `4` when nothing was scored because the credentials are broken.

`.github/workflows/agentic-quest-review.yml` runs a read-only review of the quests a pull request changes and keeps one comment up to date. The review step is advisory there and does not fail the job. Adding the `agentic-review` label runs `execute` mode, and a manual dispatch lets you pick the mode.

## Adding a check

1. Put vocabulary, field lists and section names in `scripts/quest/quest_registry.py`, never in the validator.
2. Add a `validate_*` method to `QuestValidator`. A scored check adds to `result.score` and `result.max_score`. A finding goes to `result.errors` (and sets `result.passed = False`), `result.warnings` or `result.advisories`.
3. Call the method from `validate_quest_file`.
4. Put shared parsing in `scripts/quest/quest_lib.py`. `scripts/quest/test_skeleton.py` tests its skeleton, figure and expected-output helpers.
5. Update the tables in this README.
