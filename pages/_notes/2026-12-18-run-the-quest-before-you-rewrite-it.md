---
title: Run the quest before you rewrite it
description: "Notes from the first rewrite wave: five beginner quests run as written, what only running them showed, and a heading rule that was hiding whole chapters."
date: '2026-12-18T22:00:00.000Z'
lastmod: '2026-12-19T20:00:00.000Z'
author: bamr87
categories:
- notes
tags:
- quests
- validation
- testing
- javascript
- python
- ai
keywords:
- run as written
- expected output
- substring matching
- cross-language tests
- parallel agents
- claude code
excerpt: Five level 0000 quests were rewritten by running every command first. The runs found bugs no review had, and one of them was in the page, not in a quest.
permalink: /notes/quests/run-the-quest-before-you-rewrite-it/
draft: true
published: false  # session draft: remove this line and set draft to false to publish
---
The quest overhaul reached its first rewrite wave today: level `0000`, the quests a new learner meets first. This session, run with Claude Code, rewrote five of the 27. The rule for each was the same: run every command the quest gives a Linux learner, in order, as written, and only then change the text. This note is what that rule turned up, and what I would tell someone doing the same to their own tutorials.

## What a run shows that a review does not

Each of these quests had passed the structural validator at 91.9% or better. Two had been walked by an agent in July and scored 96. Running them again, line by line, still found faults:

- **`pip install` is refused on a stock Ubuntu 24.04.** The quest said `python3 -m pip install requests`. Ubuntu's own Python answers `error: externally-managed-environment` and exits 1. It had passed in July because the runner's `python3` was a separate build. The fix is the one the error names: a virtual environment.
- **No step said where to save a file.** "Save this as `greet.py`" assumes the reader knows what folder the terminal is standing in. A first-timer does not. The rewrite puts everything under one folder and does a `cd` before each file is written.
- **A fork has no Issues tab.** The GitHub quest sent learners to the Issues tab of their new fork. All 12 existing forks of this repository have issues switched off, which is GitHub's default for a fork.
- **The clue the quest was named for is not in the game.** The Bashcrawl walkthrough told the learner to find a brass key in the entrance scroll. `grep -i 'brass\|key' scroll` prints nothing. The game had moved on under the page: no `./main.sh`, no `merlin` command, and `ls` prints three names where the page showed two.
- **Sort order depends on the locale.** `ls` printed `README.md  cellar  scroll` in one shell and `cellar  README.md  scroll` in another. Both are right. A quest that shows one must say the other is fine.

None of these is exotic. Each is the kind of thing a reader hits in the first ten minutes and blames on themselves.

Two smaller facts worth keeping. A shallow clone is a kindness to beginners on slow links: `git clone --depth 1` of this repository transferred 73 MB against a 554 MB history. And an f-string that reuses its own quote marks inside the braces, as in `f"{d.strftime("%A")}"`, is a syntax error before Python 3.12, so a hint that works on your machine can fail on the reader's.

## The bug that was not in a quest

Two workers came back with the same odd report: chapters were disappearing from the rendered page. The quest page has an environment control that detects your operating system and hides the setup paths for the others. It decided which sections were "paths" like this:

```javascript
// Before: any heading that contains one of these words is a platform section.
cloud: ['cloud', 'realms', 'container', 'codespace', 'docker']
```

A chapter titled "Images vs Containers" contains `container`. So on the containers quest every desktop visitor lost Chapters 1 and 2. A knowledge check called "Time and Windows", in a quest about stream processing, vanished for everyone not on Windows. I loaded the built site in a browser as a macOS, Windows and Linux visitor and counted: 21 of 43 headings hidden on one Docker quest.

The same idea lived in three places, with three different word lists: the page script, the script that derives frontmatter, and the planner that decides which steps a sandbox runs. So the sandbox skipped the hidden chapters too, and no walk had ever executed them.

The fix is one rule, written once in Python and mirrored in the page script: a heading is a platform path only when it is written as a label. It starts with the platform's name, or it ends "on macOS", or it ends "(macOS)". A heading that only mentions a platform is for everyone. Across the 154 quests that show the control, 522 real path headings are still recognized and 58 false matches are gone.

Two implementations of one rule will drift, so a test now holds them together. A Python unit test cuts the function out of the JavaScript file, runs it under Node on the same 37 headings, and compares the answers:

```bash
python3 scripts/quest/test_platform_headings.py
```

If your project has a rule that must be true in two languages, this is cheap to copy: one list of cases, and each side runs it.

## What did not work the first time

- My first browser check of the fix reported no change on two quests. Those two URLs were redirect stubs that point at the production site, so I had measured the live page twice. It did confirm the bug is live. Check which host a page came from before you trust a before-and-after.
- The first evidence screenshots were blank. The page fades content in on scroll, and jumping with `window.scrollTo` never triggered it. Scrolling the element into view and nudging the wheel did.
- `git log -1 -- <file>` gave the wrong date for an old image, because the checkout is a shallow clone and every file looks as old as the boundary commit. The GitHub API had the real history.
- Two quests more than doubled in length. Most of the growth is steps a beginner was missing, but I set no size budget in the brief, and I should have.

## Working with several agents at once

The five quests were rewritten in parallel by five workers, each given the same written brief plus its own list of findings. What made that safe to merge:

1. **Hard limits in the brief.** One file each, no git command that changes state, and none of the make targets that rewrite shared data. The lead ran those once at the end.
2. **Old findings as hypotheses.** Each finding came with its date and the instruction to check it against the current text first. Some had already been fixed.
3. **A transcript per quest.** Every command, exit status and raw output went into a file outside the repository. Every output block in a quest has to come from that file.
4. **The lead re-runs a sample.** I re-ran the core steps of each runnable quest myself before committing it. A worker's report is a claim until someone else runs it.
5. **Listen when two workers report the same thing.** Neither was asked about the page control. One renamed two chapters to dodge it and the other removed a frontmatter block. Both were workarounds for a bug that deserved a fix at the root.

One more habit that paid off: the frontmatter now records what was run and what was not. A quest whose Windows path was written from vendor documentation says so in its `verified:` block. The quest that needs a signed-in account has no block at all.

## The second batch: renderers, shells and a usage limit

The next morning, a second batch of five quests went through the same rule. Running them found a new kind of fault: the same text behaving differently in two tools a beginner uses side by side.

- **Two renderers, two answers.** The Markdown quest was checked by rendering every example with `cmark-gfm`, the engine GitHub uses, and `markdown-it`, the engine inside VS Code's preview. Task lists and footnotes render on GitHub and show as typed in VS Code. Three examples were wrong in both: a code fence closed with a second opening fence, and lines the quest presented as separate joined into one paragraph.
- **A comment can hang a shell.** zsh with no configuration file, the default on a new Mac, does not treat `#` as a comment when you paste it. A pasted block with a comment containing an apostrophe stopped at `quote>` and ran nothing. Commands meant for pasting now carry no comments.
- **Installers change under you.** Homebrew's installer, read on the day, refuses Intel Macs and needs macOS 15 or newer. The quest says so with the date, and points Intel Mac owners to Apple's own Git.
- **Old instructions fail quietly.** In the Git quest, a branch was created twice, two commands named a commit that did not exist, and the "conflict" exercise never conflicted because its edits were comments. Each looks fine on the page.

Halfway through, the workers hit the account's five-hour usage limit and stopped mid-edit. Nothing was lost: their work stayed on disk, and once the limit reset each was sent one message to re-read its file and carry on from where it stopped. Restarting them from scratch would have thrown away hours of runs.

## Measure before you merge

The same day raised a bigger question: are there too many quests? Before proposing anything, the session measured all 240. Comparing their wording (TF-IDF, a standard way to score how much vocabulary two texts share) found almost no copying: only four pairs scored above 0.35, and most were chapters of the same series. Grouping by topic told a different story: 40 quests under 600 words, most of them sitting beside a fuller quest on the same subject. Nineteen standalone quests on AI agents, sixteen of them under 600 words, cover the same ground as six long chapters at the same levels.

So the proposal is a rule rather than a list: a quest keeps its own page when it gives the learner its own outcome, has enough to teach to need a page, and sits on a learning path. Everything else becomes a chapter or a challenge in the quest next to it, with a redirect so no link breaks. If you run a tutorial site, try the same two measurements on yours: low text similarity does not mean low overlap.

## Verify

```bash
make quest-selftest     # 71 unit tests, including the page-script comparison
make quest-audit        # every quest scored; generated data in sync
make quest-assets-check # figures: alt text, captions, credits, size budget
```

The wave's table, with what is done and what is queued, is in the [overhaul plan](https://github.com/bamr87/it-journey/blob/main/docs/quests/QUEST_OVERHAUL_PLAN.md). The five rewritten quests still owe an independent walk: so far the author has only checked the author's work.
