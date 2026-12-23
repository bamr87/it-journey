---
title: 'The First Turn: A Loop That Checks One Scroll a Day'
description: 'Build your first autonomous loop: runnable recipes, a deterministic checker, a date-rotating daily workflow, and a committed ledger that records every check'
date: '2026-07-06T00:00:00.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '0000'
difficulty: '🟢 Easy'
estimated_time: 45-60 minutes
primary_technology: github-actions
quest_type: main_quest
quest_series: The Autonomous Realm
quest_line: The Ouroboros Loop
quest_arc: 'The First Turn'
skill_focus: devops
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/0000/ouroboros-loop-01-the-first-turn/
fmContentType: quest
layout: quest
draft: false
comments: true
categories:
- Quests
- Automation
- DevOps
tags:
- '0000'
- github-actions
- main_quest
- automation
- loops
- gamified-learning
keywords:
  primary:
  - '0000'
  - github-actions
  - automation-loops
  secondary:
  - cron
  - iteration
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Basic terminal usage (cd, ls, running a script)
  - A first Git commit and push (Git Basics)
  system_requirements:
  - A bash or zsh terminal on macOS or Linux, or WSL on Windows
  - Git, Python 3 and the GitHub CLI (`gh`), signed in with `gh auth login`
  - A GitHub account (free tier is plenty)
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/codex/ouroboros-loop/
  unlocks_quests:
  - /quests/0101/ouroboros-loop-02-the-wardens-gate/
rewards:
  badges:
  - 🔁 First Turn — your loop completed one full observe→check→record cycle
  skills_unlocked:
  - ♾️ Loop anatomy — observe, check, record, repeat
  - 📅 Date rotation — sweeping a set one item per day
  - 🧾 A committed ledger as machine-readable memory
  progression_points: 50
  unlocks_features:
  - Continue The Ouroboros Loop campaign
validation_criteria:
  completion_requirements:
  - A potion-book repository on GitHub holding three potions, scripts/check.sh, scripts/pick.py and .github/workflows/first-turn.yml
  - One run of The First Turn that committed ledger.json by itself
  skill_demonstrations:
  - Can run the checker and read its exit code as a pass or fail verdict
  - Can say which potion the date rotation picks, and why
  knowledge_checks:
  - Can explain why a checkable claim must be a command with an exit code
  - Can explain why the record step commits with [skip ci]
verified:
  date: '2026-12-18'
  by: Claude Code session (commands run in a Linux sandbox)
  environment: linux (Ubuntu 24.04), bash 5.2, Chapters 1-2 also pasted into zsh 5.9; a local bare repository stood in for GitHub; gh repo create, gh workflow run, gh run watch and the Actions run itself not run (the job's steps were run by hand in order, the workflow checked with actionlint)
  versions:
    bash: 5.2.21
    zsh: '5.9'
    git: 2.43.0
    python: 3.13.18
    actionlint: 1.7.12
---
*Every great engine begins as a wheel turning once. Before golems, before gates, before sealed evidence — there is a humbler rite: a loop that wakes each morning, picks **one** scroll from the shelf, tests whether its spell still casts, and writes the verdict in a ledger it never lies to. Build that today, in an hour, with nothing but a repository and a scheduled workflow — and you will hold the seed that the entire quest-perfection engine grew from.*

*The real-world skill under the fantasy: **loop design**. Observe (pick work deterministically), check (run a test whose exit code says pass or fail), record (commit machine-readable state), repeat (a cron schedule). Every autonomous system you will ever build — CI pipelines, monitoring probes, content engines — is this cycle wearing heavier armor.*

> 🧭 **Campaign note:** this chapter sits at Level `0000` because it is the campaign's easiest — The Ouroboros Loop uses levels as a difficulty ladder, so its chapters run *through* the realm rather than sitting in one bucket.

## 📖 The Legend Behind This Quest

The realm's quest-perfection engine walks six curriculum slices a day, seals its evidence, and merges its own repairs. But strip away the golems and the wards, and its skeleton is exactly what you build here: a **planner** that picks today's work by date, a **checker** that returns a truthful exit code, and a **ledger** that remembers. The masters call the full engine an Ouroboros; this chapter is the serpent's first turn.

## 🎯 Quest Objectives

By the end of this quest you will:

- [ ] **Scaffold a potion book** — a repo of Markdown recipes whose code blocks are runnable claims
- [ ] **Write a deterministic checker** — a script that extracts a recipe's spell and reports pass/fail honestly
- [ ] **Implement date rotation** — pick exactly one recipe per day, sweeping the whole shelf over N days
- [ ] **Record state in a committed ledger** — JSON the loop reads back tomorrow
- [ ] **Schedule the loop** — a GitHub Actions workflow that turns unaided every morning

## 🗺️ Quest Prerequisites

You need a GitHub account, Git, and the GitHub CLI (`gh`) signed in with `gh auth login`. [Git Basics](/quests/0000/git-basics/) sets up all three. When `gh auth login` asks **Authenticate Git with your GitHub credentials?**, answer **Yes**: that gives Git the `workflow` permission it needs to push your workflow file in Chapter 3. No AI token is needed; this chapter is golem-free by design.

You also need Python 3, which runs the rotation script. Check all four tools in your terminal (on Windows, in WSL; see the next section):

```bash
git --version
python3 --version
gh --version
bash --version | head -n 1
```

```text
git version 2.43.0
Python 3.13.18
gh version 2.89.0 (2026-03-26)
https://github.com/cli/cli/releases/tag/v2.89.0
GNU bash, version 5.2.21(1)-release (x86_64-pc-linux-gnu)
```

Your version numbers will differ. If a line says `command not found`, install that tool before you start. Then run `gh auth status`: it should say you are logged in to github.com, and its `Token scopes` line should include `workflow`.

## 🌍 Choose Your Adventure Platform

*The loop runs on GitHub's servers, so any world works. You only need a terminal to scaffold, and every command in this quest is the same everywhere.*

- **macOS:** the Terminal app (zsh) works as written.
- **Linux:** any terminal (bash) works as written.
- **Windows:** use [WSL](https://learn.microsoft.com/windows/wsl/install) (Windows Subsystem for Linux, a Linux system that runs inside Windows) and follow the Linux line. Git Bash will not do here: Git for Windows does not record that `check.sh` is executable, so on GitHub every potion would fail with `Permission denied`.

## 🧙‍♂️ Chapter 1: Stock the Shelf — Content That Makes Testable Claims

First, forge the repository. These commands go to your home folder, create an empty public repository named `potion-book` on GitHub, clone it (download a copy) into a folder of the same name, and make the three folders the loop needs:

```bash
cd ~
gh repo create potion-book --public --clone
cd potion-book
mkdir -p potions scripts .github/workflows
```

`gh` reports `Created repository` with your repository's address, and Git warns `You appear to have cloned an empty repository`; both are expected. Keep every name in this quest exactly as written (`potion-book`, `potions/`, `scripts/`, `first-turn.yml`): the later chapters build on them.

A loop can only check content that makes **claims**. Each potion (recipe) is a Markdown file (plain text with light formatting, the format of this page) carrying one fenced `bash` block — its brewing spell, written between a line of three backticks plus `bash` and a closing line of three backticks — that must exit `0`. Every command hands back an **exit code** when it finishes: `0` means success, any other number means failure. That's the whole contract.

The block below writes three potions. Each `cat > file <<'EOF'` line starts a heredoc: it writes every line up to `EOF` into the file, and the quotes around `EOF` keep the shell from changing anything inside. Paste the whole block at once. The third potion is deliberately broken, so the loop has something to catch.

````bash
cat > potions/healing-draught.md <<'EOF'
# Healing Draught

Restores 10 HP. Brew:

```bash
echo "simmer herbs" && sleep 1 && echo "draught ready"
```
EOF

cat > potions/invisibility-tonic.md <<'EOF'
# Invisibility Tonic

Vanish for 60 seconds. Brew:

```bash
test -n "$HOME" && echo "you are now unseen"
```
EOF

cat > potions/dragons-breath.md <<'EOF'
# Dragon's Breath

Exhale fire. Brew:

```bash
cast_fireball --intensity 9000
```
EOF
````

### ✅ Checkpoint

```bash
ls potions
```

```text
dragons-breath.md
healing-draught.md
invisibility-tonic.md
```

Three potions on the shelf, listed by name.

### 🔍 Knowledge Check
- [ ] Why must the checkable claim be a *command with an exit code* rather than prose?
- [ ] What real content in your own projects already makes testable claims? (READMEs, tutorials, install docs…)

## 🧙‍♂️ Chapter 2: The Checker and the Rotation — Deterministic Hands

Two small spells do the loop's thinking. Neither involves judgment — that is the point: a **deterministic** part gives the same answer every time it sees the same input. **Deterministic parts decide; anything clever comes later, behind gates.**

The checker extracts the first `bash` fence and runs it in a throwaway lair: `mktemp -d` makes an empty temporary folder, and the `trap` line deletes it when the script ends. `chmod +x` marks the script as a program you can run as `./scripts/check.sh`.

```bash
cat > scripts/check.sh <<'EOF'
#!/usr/bin/env bash
# check.sh <potion.md> — run the recipe's first bash fence; exit code = verdict.
set -euo pipefail
potion="$1"
lair="$(mktemp -d)"
trap 'rm -rf "$lair"' EXIT
# Extract the first ```bash fence into a spell file:
awk '/^```bash$/{f=1;next} /^```$/{if(f)exit} f' "$potion" > "$lair/spell.sh"
[ -s "$lair/spell.sh" ] || { echo "no spell found in $potion"; exit 1; }
( cd "$lair" && bash spell.sh )
EOF
chmod +x scripts/check.sh
```

The rotation picks **one** potion per day — the same one for everyone on the same date, so the loop is reproducible. `toordinal()` turns today's date into a day number that grows by one each day, and `%` keeps the remainder after dividing by the number of potions, so the pick steps to the next potion every day and wraps around at the end of the shelf:

```bash
cat > scripts/pick.py <<'EOF'
# scripts/pick.py — print today's potion path (date-rotated, deterministic).
import datetime
import pathlib
import sys

potions = sorted(pathlib.Path("potions").glob("*.md"))
if not potions:
    sys.exit("the shelf is empty")
day = datetime.date.today().toordinal()
print(potions[day % len(potions)])
EOF
```

Test both hands locally before trusting them to the Factory (the realm's CI/CD system; here, GitHub Actions). `$?` holds the exit code of the command that ran just before it:

```bash
python3 scripts/pick.py
./scripts/check.sh potions/healing-draught.md
echo "exit=$?"
./scripts/check.sh potions/dragons-breath.md
echo "exit=$?"
```

### ✅ Checkpoint

```text
potions/healing-draught.md
simmer herbs
draught ready
exit=0
spell.sh: line 1: cast_fireball: command not found
exit=127
```

The first line is today's pick, so yours may name any of the three potions. The healing draught brews and exits `0`. Dragon's breath exits `127`, the shell's code for "command not found": an honest fail, which is exactly what a checker should report. If you see `Permission denied` instead, run the `chmod +x scripts/check.sh` line again.

### 🔍 Knowledge Check
- [ ] Why `day % len(potions)`? What happens when you add a fourth potion?
- [ ] Why does the checker run in a `mktemp -d` lair instead of the repo root?

## 🧙‍♂️ Chapter 3: The Ledger and the Schedule — Memory and Heartbeat

The ledger is the loop's memory: a committed `ledger.json` file, one entry per potion, overwritten on each re-check. JSON (JavaScript Object Notation) is plain text made of names and values inside braces, easy for people and programs alike to read. Tomorrow's turn reads what today's turn wrote — that is what makes it a *loop* rather than a job.

The heartbeat is a GitHub Actions **workflow**: a YAML file (a settings format where indentation shows what belongs to what) in `.github/workflows/` that tells GitHub what to run and when. GitHub runs it on a **runner**, a fresh Linux virtual machine it starts for each run and discards afterward, which is why the first step checks out (copies in) your repository. Create `.github/workflows/first-turn.yml` in your editor (for example `nano .github/workflows/first-turn.yml`; [Begin Your IT Journey](/quests/0000/begin-your-it-journey/) shows how nano works) and paste this in:

{% raw %}
```yaml
# .github/workflows/first-turn.yml
name: The First Turn
on:
  schedule:
    - cron: '0 9 * * *'     # one turn, every morning at 09:00 UTC
  workflow_dispatch: {}      # and a lever to turn it by hand

permissions:
  contents: write            # the loop commits its own ledger

jobs:
  turn:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7

      - name: Observe — pick today's potion
        id: pick
        run: echo "potion=$(python3 scripts/pick.py)" >> "$GITHUB_OUTPUT"

      - name: Check — brew it honestly
        id: check
        run: |
          set +e
          ./scripts/check.sh "$POTION"
          echo "status=$([ $? -eq 0 ] && echo pass || echo fail)" >> "$GITHUB_OUTPUT"
        env:
          POTION: ${{ steps.pick.outputs.potion }}

      - name: Record — write the ledger and commit it
        run: |
          python3 - "$POTION" "$STATUS" <<'PY'
          import json, pathlib, sys, datetime
          potion, status = sys.argv[1], sys.argv[2]
          p = pathlib.Path("ledger.json")
          data = json.loads(p.read_text()) if p.exists() else {"potions": {}}
          data["potions"][potion] = {
              "status": status,
              "last_checked": datetime.date.today().isoformat(),
          }
          p.write_text(json.dumps(data, indent=2) + "\n")
          PY
          git config user.name "first-turn-loop"
          git config user.email "loop@users.noreply.github.com"
          git add ledger.json
          git commit -m "ledger: $POTION -> $STATUS [skip ci]" || echo "no change"
          git push
        env:
          POTION: ${{ steps.pick.outputs.potion }}
          STATUS: ${{ steps.check.outputs.status }}
```
{% endraw %}

Read it top to bottom:

- `cron: '0 9 * * *'` is a cron schedule: minute 0 of hour 9, every day, in UTC. GitHub may start a scheduled run some minutes late, because the top of the hour is its busiest time.
- `permissions: contents: write` lets the run push one commit back to your repository.
- Each step writes its result as `name=value` into the file named by `$GITHUB_OUTPUT`; later steps read it back as `steps.pick.outputs.potion` and `steps.check.outputs.status`.
- Keep the job name `turn` and the step ids `pick` and `check`: Chapter II and the chapters after it build on them.

> ⚠️ **Copying this workflow into a Jekyll site?** Wrap the whole block in Liquid `raw` tags — Actions expressions and Liquid share the same curly-brace runes. (This very page does exactly that.)

Arm it and turn the wheel once by hand. The first line saves and uploads your work; `gh workflow run` pulls the `workflow_dispatch` lever, and `gh run watch` follows the run until it ends:

```bash
git add -A && git commit -m "forge the first turn" && git push
gh workflow run first-turn.yml
gh run watch
```

If the push is refused with a message about the `workflow` scope, run `gh auth refresh -s workflow` and push again. If `gh run watch` says `found no in progress runs to watch`, the run has not started yet: wait a few seconds and run it again. It lists the job's steps and ticks each one off; when it finishes, fetch what the loop wrote:

```bash
git pull
cat ledger.json
```

### ✅ Checkpoint

```text
{
  "potions": {
    "potions/healing-draught.md": {
      "status": "pass",
      "last_checked": "2026-12-19"
    }
  }
}
```

One entry: today's potion, its verdict and the date of the run (yours will differ). A potion that fails does not turn the run red: the run's job is to record the verdict, and it did.

Run it three days in a row (the morning schedule does this for you) and the rotation sweeps all three potions — `dragons-breath.md` lands in the ledger as `"fail"`:

```text
{
  "potions": {
    "potions/healing-draught.md": {
      "status": "pass",
      "last_checked": "2026-12-19"
    },
    "potions/invisibility-tonic.md": {
      "status": "pass",
      "last_checked": "2026-12-20"
    },
    "potions/dragons-breath.md": {
      "status": "fail",
      "last_checked": "2026-12-21"
    }
  }
}
```

Your loop has **witnessed** a defect. What happens to that witness is Chapters II–VI.

### 🔍 Knowledge Check
- [ ] Why does the record step commit with `[skip ci]`? What loop-shaped monster does that ward off? (You'll meet its big sibling in Chapter VII.)
- [ ] Why `set +e` around the check — what would `set -e` do to your honest-fail path?

## 🎮 Mastery Challenges

**Objective:** make the loop *report*, not just record.

**Success Criteria:**
- [ ] Add a step that opens (or updates) a GitHub issue titled "🧪 Broken potions" listing every ledger entry with `"status": "fail"` (`gh issue create` / `gh issue edit`). `gh` on the runner does not sign itself in: set the step's `GH_TOKEN` environment variable to the workflow's token, `secrets.GITHUB_TOKEN`, and add `issues: write` under `permissions`
- [ ] Fix `dragons-breath.md` (swap the imaginary command for a real one), dispatch the loop on its rotation day, and watch the ledger flip to `"pass"`
- [ ] Explain in one sentence why the *loop* noticed your fix without being told

## 🏆 Quest Rewards & Achievements

- 🔁 **First Turn** — earned when your ledger holds one entry the loop wrote unaided
- ⚡ Skills unlocked: loop anatomy · date rotation · committed state
- 📊 **+50 XP**

## 🗺️ Next Steps in Your Journey

- 🚦 [Chapter II — The Warden's Gate](/quests/0101/ouroboros-loop-02-the-wardens-gate/): your loop gets a kill switch, least privilege, and its first hard lesson about permissions
- 👑 Campaign hub: [Epic Quest: The Ouroboros Loop](/quests/codex/ouroboros-loop/)

### 🔁 Reproduce It: The Real Engine

Your 70 lines of scripts and workflow are a miniature of the real engine in [bamr87/it-journey](https://github.com/bamr87/it-journey):

- Your `pick.py` rotation ↔ the planner [`scripts/quest/walkthrough_plan.py`](https://github.com/bamr87/it-journey/blob/main/scripts/quest/walkthrough_plan.py) (date-rotates whole curriculum slices)
- Your `check.sh` ↔ the tier-1 validator + the agentic execute engine ([`test/quest-validator/`](https://github.com/bamr87/it-journey/tree/main/test/quest-validator))
- Your `ledger.json` ↔ [`.quests/ledger.json`](https://github.com/bamr87/it-journey/blob/main/.quests/ledger.json), the committed source of truth the loop reads back
- Your `first-turn.yml` ↔ [`quest-perfection.yml`](https://github.com/bamr87/it-journey/blob/main/.github/workflows/quest-perfection.yml), the daily conductor

Skim any of those files now and you will recognize every organ — just armored.

## 📚 Resources

- [GitHub Actions: schedule events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) — the loop's heartbeat
- [GitHub Actions: the `GITHUB_TOKEN`](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token) — why `contents: write` was needed
- [Using GitHub CLI in workflows](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-github-cli) — the `GH_TOKEN` rule, for the mastery challenge
- [`gh` CLI manual](https://cli.github.com/manual/) — for the mastery challenge

## 🤝 Quest Completion Checklist

Run the final check in your `potion-book` folder. It fetches the loop's latest work and shows who made the newest commit:

```bash
git pull
git log -1 --format='%an: %s'
```

```text
Already up to date.
first-turn-loop: ledger: potions/healing-draught.md -> pass [skip ci]
```

The author `first-turn-loop` is your workflow, not you: the loop wrote that ledger entry unaided. Your potion and verdict depend on the day of the run.

- [ ] `potion-book` holds three potions, `scripts/check.sh`, `scripts/pick.py` and `.github/workflows/first-turn.yml`
- [ ] `check.sh` printed `exit=0` for the healing draught and `exit=127` for dragon's breath
- [ ] One run of The First Turn finished and committed `ledger.json`
- [ ] The final check names `first-turn-loop` as the author of the newest commit
- [ ] Answered the knowledge checks and tried at least one mastery challenge

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph.*

**Campaign hub:** [[Epic Quest: The Ouroboros Loop]] **Next chapter:** [[The Warden's Gate: Kill Switches and Stage Gates]] **Level hub:** [[Level 0000 - Foundation & Init World]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[Epic Quest: The Ouroboros Loop]] **Unlocks:** [[The Warden's Gate: Kill Switches and Stage Gates]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
