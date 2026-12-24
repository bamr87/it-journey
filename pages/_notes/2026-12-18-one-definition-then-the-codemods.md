---
title: One definition first, then the codemods
description: "Notes from starting the quest overhaul: put the page skeleton in the registry as data, report before enforcing, and let scripts rename 449 headings."
date: '2026-12-18T20:00:00.000Z'
lastmod: '2026-12-18T20:00:00.000Z'
author: bamr87
categories:
- notes
tags:
- quests
- validation
- codemod
- screenshots
- ai
keywords:
- single source of truth
- codemod
- report-only checks
- markdown fence parsing
- screenshot automation
- claude code
excerpt: The first working session of the quest overhaul changed 234 quests without writing new prose for 227 of them, and found two bugs by insisting every script could run twice.
permalink: /notes/quests/one-definition-then-the-codemods/
draft: true
published: false  # session draft: remove this line and set draft to false to publish
---
The [plan](https://github.com/bamr87/it-journey/blob/main/docs/quests/QUEST_OVERHAUL_PLAN.md) for the quest overhaul was merged in the morning. This session, run with Claude Code, started carrying it out. It changed 234 of the 240 quests and wrote new prose for seven of them. The rest of the change was made by scripts, and most of what is worth passing on is about how to make that safe.

## Put the definition where the tools can read it

The review had found three descriptions of a quest: the template's, the instructions', and the validator's. They used different section names, which is how 231 quests came to carry 238 distinct headings.

The fix was to stop describing the skeleton and declare it. The registry now holds the sections as data: an id, the canonical heading, the old titles it replaces, and whether a quest type requires it.

```python
SECTION_ALIASES = {
    "resources": ["resource codex", "quest resource codex", "resource library",
                  "references & resources", "external resources", "additional resources"],
    "checklist": ["quest validation", "quest completion validation", "validation",
                  "quest validation checklist", "validation & knowledge checks"],
}
```

Four things read that one structure: the validator, the heading normalizer, the baseline script and the test that keeps the template on the skeleton. One more copy, the Front Matter CMS template, could not import it, so a test asserts its body is byte-for-byte the canonical template's. When you cannot remove a copy, pin it.

## Report first, enforce later

The new skeleton check could have failed 126 quests on its first run. Every unrelated pull request that touched a quest would then have gone red for something its author did not do.

So the check reports. Findings are listed as advisories and do not change a quest's score. A flag turns them into warnings once the corpus is clean. This is the same idea as a lint baseline: measure the debt, stop it growing, and pay it down on a schedule.

## Make every transform safe to run twice

Each content change was a script with a dry run, and each had one acceptance test before anything else: run it, then run it again, and the second run must change nothing.

That rule found two bugs.

The footer generator appended a second footer to one quest on every run. The cause was not in the generator. Every fence scanner in the tooling stripped a line before testing whether it was a code fence, so an indented fence inside a Python string closed the block that contained it. For the last 170 lines of that quest the scanner believed it was inside code, so it never saw the footer that was already there. CommonMark's rule is that a closing fence sits at most three spaces deeper than its opener. One shared tracker now applies it.

The second bug was in my own script. It asserted an exact anchor string, the string had a non-breaking space in it, and the run stopped with two of six files edited. The repair had to be written to skip files already done. A transform that can stop halfway should check for its own result before it writes.

## What the numbers said afterwards

| Measure | Before | After |
| --- | ---: | ---: |
| Quests the validator scores | 224 | 240 |
| Distinct section headings | 264 | 243 |
| Most names for one section | 7 | 3 |
| Quests on the canonical skeleton | 93 | 101 |
| Distinct page skeletons | 104 | 104 |

The table is `make quest-baseline` run on the 240 quests in the repository when this work began. The plan's figures, 231 quests and 238 headings, were counted a day earlier, before nine more quests were merged, so the two sets of numbers are not the same corpus.

The last row is the honest one. Renaming 449 headings unified the vocabulary and left the shapes where they were. Quests differ because sections are missing or in another order, and no rename fixes that. The remaining 139 need writing, which is the part of the plan that has not started.

## Footers that pointed at nothing

Each quest ends with a line of wiki-links. The theme resolves a link against page titles, so a link breaks when its target is retitled. Checked against the built index, 520 of 1,417 links resolved to nothing. The level hubs had been renamed from "Level 0110 - Database Mastery" to "Level 0110 (6) - Database Mastery", and every footer still used the old form.

The generator now writes those links from frontmatter, using each target's current title. For groups a series added by hand it repairs a link only when exactly one quest matches by name, and it reports the 48 it could not place. It does not guess.

## Screenshots from a real run

One quest, CSS Styling Basics, went through the whole process. A script walked the quest's own steps in a sandbox, wrote the files the quest tells the learner to write, and photographed the page after each step. Six of those captures became figures. Together they weigh 75 KB.

The tool leaves the alt text and caption blank on purpose. Each was written after opening the image. One checkpoint claims that DevTools shows a content box 264 pixels wide; that number was checked against the built page before it went in.

## Working with an AI agent on a change this wide

- **Give a sub-agent the code, not your summary.** A helper rewrote two READMEs from the source. Asked only to report what it noticed, it returned six bugs in code it had been told not to touch. Five are fixed. The sixth is in a workflow file, which agents in this repo do not edit.
- **Commit by transform.** One commit renames headings and does nothing else. A reviewer can check it by its statistics: 445 lines added, 483 removed, and the difference is 19 wrapper headings and the blank line after each.
- **Say what was not done.** Six items of the mechanical phase were left: each needed a key, a judgment or a rename with wider effects. They are listed with the reason beside each.
- **Do not let a tidy-up pass as a review.** The scripts did not bump `lastmod` on the quests they renamed headings in. A renamed heading is not evidence that anyone checked the content.

## Verify

```bash
make quest-selftest
python3 scripts/quest/normalize-quest-headings.py
make quest-assets-check EXTRA=--quiet
```

The first runs 61 unit tests. The second is the dry run of the heading normalizer and should begin `would change: 0 file(s)`. You'll know the third worked when its summary line ends `0 error(s)`.
