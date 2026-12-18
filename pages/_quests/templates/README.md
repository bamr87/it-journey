# Quest Templates

The scaffolds for new quest pages. This folder holds two templates and this README.

| File | Use it for |
| --- | --- |
| `main-quest-template.md` | A quest in a level folder: `main_quest`, `side_quest` or `epic_quest`. |
| `level-readme-template.md` | A level hub: `pages/_quests/XXXX/README.md`, served at `/quests/XXXX/`. |

There is no separate side, bonus or epic template. A side quest starts from `main-quest-template.md`, and its `side` skeleton profile makes `## 🎮 Mastery Challenges` optional. The scaffolder does not create `bonus_quest` pages or epic campaign hubs: those belong in `pages/_quests/codex/` and are served under `/quests/codex/`.

Nothing in this folder is published. `_config.yml` sets `published: false` for `pages/_quests/templates`, and the quest tooling skips the folder.

The rules a quest must meet are data in `scripts/quest/quest_registry.py`, and `test/quest-validator/quest_validator.py` checks them. If this README and the code disagree, the code is right. Print the current level table, vocabularies and skeleton with:

```bash
python3 scripts/quest/quest_registry.py
```

## Start a quest

```bash
python3 scripts/quest/scaffold_quest.py 0110 sql-sorcery "SQL Sorcery" \
  --difficulty medium --time "45-60 minutes" --tech postgresql --skill backend
```

This copies `main-quest-template.md` to `pages/_quests/0110/sql-sorcery.md` and fills in the title, dates, level, difficulty, time, quest type, permalink and preview path. It checks every value against the registry first and writes nothing when one is rejected. The new quest has `draft: true`. The script edits no other file and commits nothing. `./scripts/quest/generate-placeholder-quest.sh` takes the same arguments and calls this script.

| Argument | Values | Default |
| --- | --- | --- |
| `level` | One of the 16 codes from `0000` to `1111` | Required |
| `slug` | Lowercase words joined by hyphens. It becomes the filename and the last part of the permalink. | Required |
| `title` | The quest title | Required |
| `--difficulty` | `easy`, `medium`, `hard`, `epic` | `easy` |
| `--type` | `main_quest`, `side_quest`, `epic_quest` | `main_quest` |
| `--time` | `N minutes`, `N-M minutes`, `N hours` or `N-M hours` | `30-45 minutes` |
| `--tech` | A lowercase slug such as `docker`. It replaces the template's `main-tech`. | Not set |
| `--skill` | One `skill_focus` value from the list below | `fullstack`, from the template |
| `--dry-run` | Print the target path and stop | |
| `--force` | Overwrite an existing file | |

Then finish the quest:

1. Replace every `[bracketed]` token, the `description` included, and delete the `Quest Status` placeholder line at the end of the body.
2. Fill the `quest_dependencies`, `prerequisites` and `rewards` lists in the frontmatter. The page renders them, so do not repeat them in the body.
3. Trim `environment.os` to the operating systems the body covers.
4. Set `draft: false`.
5. Validate the quest, regenerate the generated data, and run the audit:

```bash
python3 test/quest-validator/quest_validator.py pages/_quests/0110/sql-sorcery.md
make quest-data
make quest-audit
```

While placeholder content remains, the validator reports the quest as a placeholder. That is a warning with `draft: true` and an error with `draft: false`.

## Frontmatter

A quest file sits flat in its level folder as `pages/_quests/XXXX/<slug>.md`. These 12 fields are required (`REQUIRED_FIELDS`):

| Field | Rule |
| --- | --- |
| `title` | Not empty |
| `description` | Not empty |
| `date` | Not empty. The scaffolder writes UTC timestamps such as `'2026-12-18T00:00:00.000Z'`. |
| `level` | A quoted four-digit binary code, `'0000'` to `'1111'`. It must match the folder name. |
| `difficulty` | `🟢 Easy`, `🟡 Medium`, `🔴 Hard` or `⚔️ Epic` |
| `estimated_time` | `N minutes`, `N-M minutes`, `N hours` or `N-M hours` |
| `quest_type` | `main_quest`, `side_quest`, `epic_quest` or `bonus_quest` |
| `permalink` | `/quests/XXXX/slug/` for `main_quest`, `side_quest` and `epic_quest`. `/quests/codex/slug/` for `bonus_quest` and for any page in `codex/`. The slug should match the filename. |
| `layout` | `quest`. `_config.yml` also sets it as the default for the collection. |
| `fmContentType` | `quest`. The validator scores a page only when it has this value. |
| `keywords` | Not empty. The template uses `primary` and `secondary` lists. |
| `author` | Not empty |

The 16 levels are grouped into four tiers of four: Apprentice, Adventurer, Warrior, Master.

The validator gives one point for each of these when present: `quest_line`, `quest_arc`, `prerequisites`, `quest_dependencies`, `rewards`, `validation_criteria`. The structured fields have fixed sub-keys:

| Field | Sub-keys |
| --- | --- |
| `prerequisites` | `knowledge_requirements`, `system_requirements`, `skill_level_indicators` |
| `rewards` | `badges`, `skills_unlocked`, `progression_points`, `unlocks_features` |
| `quest_dependencies` | `required_quests`, `recommended_quests`, `unlocks_quests`, each a list of quest permalinks |
| `environment` | `os`, `shell`, `editor`, `pkg`, `variables`, `requires` |
| `verified` | `date` and `by`, then optionally `environment`, `versions`, `run_url` |

Controlled values:

- `skill_focus`: `frontend`, `backend`, `fullstack`, `devops`, `security`, `data-engineering`, `cloud`, `infrastructure`, `ai-ml`
- `learning_style`: `hands-on`, `conceptual`, `project-based`, `problem-solving`, `guided-tutorial`, `exploratory`

The other optional fields are in `OPTIONAL_FIELDS` in the registry. Three notes on them:

- Add `verified:` once the quest has been run as written, from start to finish. The template carries it as a comment.
- Do not hand-edit `walkthrough_video:`. The quest-video lane writes it.
- Do not use the retired fields: `quest_relationships`, `quest_mapping`, `learning_paths`, `related_quests`, `snippet`, `sub-title`. The network check warns when a quest carries one. Dependencies go in `quest_dependencies`.

YAML details that break quests:

- Quote `level`. Unquoted, `0110` is read as the number 72.
- Quote all-digit tags the same way, as in `- '0110'`.
- Quote any value that contains a colon followed by a space.

## Body

The body follows the skeleton of the `quest` profile. The headings below are exact, emoji included.

| Heading | Main quest | Side quest | What goes in it |
| --- | --- | --- | --- |
| `## 📖 The Legend Behind This Quest` | optional | optional | A short story that frames why the technology matters. |
| `## 🎯 Quest Objectives` | required | required | `- [ ]` checkboxes, one measurable skill each. A chapter or a challenge must deliver every objective. |
| `## 🗺️ Quest Prerequisites` | required | required | A check the learner can run before starting. The requirement lists come from the frontmatter. |
| `## 🌍 Choose Your Adventure Platform` | conditional | conditional | One path for each operating system in `environment.os`. |
| `## 🧙‍♂️ Chapter N: <title>` | required | required | At least one chapter. In the template each chapter ends with a checkpoint: a command and the output it prints. |
| `## 🎮 Mastery Challenges` | required | optional | Tasks with checkboxes and a way to verify each one. |
| `## 🏆 Quest Rewards & Achievements` | optional | optional | Narrative only. The template leaves it out because the page renders `rewards` from the frontmatter. |
| `## 🗺️ Next Steps in Your Journey` | optional | optional | Narrative only. The template leaves it out. |
| `## 📚 Resources` | required | required | Links, official documentation first. |
| `## 🤝 Quest Completion Checklist` | required | required | A final check with its expected output, then checkboxes. |
| `## 🕸️ Knowledge Graph` | optional | optional | Wiki-links to the level hub and the Overworld. |

`conditional` means the platform section is required only when `environment.os` lists more than one operating system. The registry also defines an `epic_hub` profile for `epic_quest` pages in `codex/` and a `chamber` profile for pages in a `bashcrawl` folder. Both have their own section lists in `SKELETON_PROFILES`.

How the validator treats the body today:

- A missing `## 🎯 Quest Objectives` is an error.
- A missing `## 🗺️ Quest Prerequisites` or `## 🌍 Choose Your Adventure Platform` is a warning and costs 3 points each, whatever `environment.os` lists.
- The rest of the skeleton is reported as advisories, which do not change the score. An old heading name such as `## 📚 Resource Codex` gets a rename advisory.
- It also scores a language tag on every code fence, at least one `- [ ]` checkbox, a heading that contains "Resource", "Reference" or "Citation", alt text on every image, and fantasy framing.
- Unbalanced Liquid `raw` and `endraw` tags are an error, and so is placeholder content once `draft` is `false`.

The full table of checks and points is in the [validator README](https://github.com/bamr87/it-journey/blob/main/test/quest-validator/README.md).

Three writing rules:

- Show the expected output after a command, in a `text` fence. A quest with runnable fences and no expected output gets an advisory.
- When the result is something the learner looks at, add a figure: an image whose alt text describes what is visible, then an italic caption line. The validator warns when an image has no alt text or when a path that starts with `/` has no file in the repo.
- If an example contains a three-backtick fence, wrap it in a four-backtick fence.

A page with a Mermaid diagram needs `mermaid: true` in its frontmatter. `make mermaid-check` reports the pages that lack it.

## Level hub template

Each of the 16 levels already has a hub at `pages/_quests/XXXX/README.md`, so `level-readme-template.md` is for rebuilding one:

```bash
cp pages/_quests/templates/level-readme-template.md pages/_quests/XXXX/README.md
```

Then set `title`, `description`, `level: 'XXXX'` and `permalink: /quests/XXXX/`, keep `layout: quest-collection`, and remove the `fmContentType: template` line, which the existing hubs do not carry. Keep `mermaid: true` while the page has a diagram. The level's theme, tier and XP range come from the registry. Print them with `python3 scripts/quest/quest_registry.py`, and do not hand-edit `_data/quests/levels.yml`, which `make quest-data` generates.

## Before a pull request

```bash
python3 test/quest-validator/quest_validator.py pages/_quests/XXXX/<slug>.md   # one quest
make quest-data        # regenerate generated quest data, then commit it
make quest-audit       # content + network + generated-data freshness
make content-audit     # frontmatter + Mermaid flags + quests + network
make build-ci          # the Jekyll build CI runs
```

In CI, a changed quest fails when it has an error or scores below 70%.

## Where the rules live

| What | Where |
| --- | --- |
| Levels, tiers, vocabularies, required fields, retired fields, the body skeleton | `scripts/quest/quest_registry.py` |
| The checks, their points, and what is an error, a warning or an advisory | `test/quest-validator/quest_validator.py` and its [README](https://github.com/bamr87/it-journey/blob/main/test/quest-validator/README.md) |
| The scaffolder | `scripts/quest/scaffold_quest.py` |
| Authoring rules for agents and contributors | `.github/instructions/quest.instructions.md` |
| The `environment:` block | [Environment matrix](https://github.com/bamr87/it-journey/blob/main/docs/quests/ENVIRONMENT_MATRIX.md) |
| Why the skeleton and these rules look the way they do | [Quest overhaul plan](https://github.com/bamr87/it-journey/blob/main/docs/quests/QUEST_OVERHAUL_PLAN.md) |
