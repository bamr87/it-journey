---
title: Measure the quests before rewriting them
description: "How reviewing 231 quests turned up a validator everything passes, 95 page shapes and images in only five, and how that became a phased plan."
date: '2026-12-18T12:00:00.000Z'
lastmod: '2026-12-18T12:00:00.000Z'
author: bamr87
categories:
- notes
tags:
- quests
- validation
- screenshots
- planning
- ai
keywords:
- content audit
- documentation drift
- quest validation
- screenshot policy
- claude code
- corpus analysis
excerpt: A request to rewrite every quest became a measurement exercise first, and the numbers changed what the plan asks for.
permalink: /notes/quests/measure-before-rewriting/
draft: true
published: false  # session draft: remove this line and set draft to false to publish
---
The request was to review the whole quest system and plan how to rewrite, harmonize, enhance and validate it, with screenshots throughout. The tempting first move was to open a quest and start improving it. This session, run with Claude Code, measured all 231 quests first. No quest was edited. The output is a plan, and four findings from the measuring decided what went into it.

| Finding | The number | What it drives in the plan |
| --- | --- | --- |
| The merge gate passes everything | 216 of 216 quests pass; 0 of 27 slices are perfect | Phase 3 re-walks every quest, and the finish line is set on the walk |
| The quests come in many shapes | 95 skeletons; 81 quests share one | Phase 1 renames and reorders sections by script |
| The written rules drifted from the code | 12 referenced files are missing | Phase 0 regenerates the rules from the registry |
| Almost no screenshots | 5 of 231 quests contain an image | Phase 2 builds the capture system, and Phase 4 illustrates in waves |

## Two checks can disagree, and the stricter one is right

IT-Journey has two ways to judge a quest. The first reads the file: is the frontmatter complete, are the expected sections present, do the code fences name a language. The second plays the quest: an agent runs each command in a throwaway sandbox and scores what happened.

The first check passed 216 of 216 quests at an average of 94.8%. (It scores 216 rather than 231 because it skips the 8 quests in `tools/` and the 7 epic hubs in `codex/`.) The second, across 27 slices of that content, found none perfect, 11 failing, and 380 open issues.

A check that everything passes tells you nothing about which quests need work. The structural check still earns its place, because it is fast and stops malformed files. But "does it run as written" is a different question, and only running it answers that. The plan's finish line is set on the second check for that reason.

The play-through evidence was also three months old, and nothing had ever been fixed from it. A loop that finds problems and does not close them builds a backlog, so the plan re-runs it before any rewriting starts.

## Count the shapes

"Harmonize" needs a number. This script reads every quest, removes fenced code, and treats the ordered list of second-level headings as that quest's skeleton:

```python
import collections, pathlib, re, yaml

FRONT = re.compile(r"^---\n(.*?)\n---\n?(.*)$", re.S)
FENCE = re.compile(r"^(`{3,}|~{3,}).*?^\1\s*$", re.S | re.M)

def skeleton(path):
    found = FRONT.match(path.read_text(encoding="utf-8"))
    if not found or path.name in ("README.md", "home.md") or "templates" in path.parts:
        return None
    meta, body = found.groups()
    if (yaml.safe_load(meta) or {}).get("fmContentType") != "quest":
        return None
    heads = re.findall(r"^##\s+(.+)$", FENCE.sub("", body), re.M)
    heads = [re.sub(r"[^\w\s&/-]", "", h).strip().lower() for h in heads]
    heads = [re.sub(r"^(chapter|part|step|phase)\s*\d+.*", r"\1 n", h) for h in heads]
    return tuple(h for i, h in enumerate(heads) if i == 0 or h != heads[i - 1])

shapes = collections.Counter(
    s for p in pathlib.Path("pages/_quests").rglob("*.md") if (s := skeleton(p)) is not None
)
print(sum(shapes.values()), "quests,", len(shapes), "skeletons,",
      shapes.most_common(1)[0][1], "quests share the largest")
```

Run from the repo root, it prints:

```text
231 quests, 95 skeletons, 81 quests share the largest
```

Removing the fenced code matters. A line that starts with `## ` inside a Bash block is a comment, and counting it as a heading inflates every number.

The result made the work smaller than it looked. 81 quests already agree, and most of the rest differ by name only: the rewards section has 13 names and the challenges section has 15. Renaming headings is a scripted change. It should not be mixed into the same pull request as rewritten prose, because nobody can review both at once.

## Read the rules against the code

The quest instructions, the template and the generator script disagreed with the validator on tiers, required fields and section names. Twelve files they referenced did not exist. The generator replaced two strings that were not in the template, so every quest it made kept the template's date and slug.

This happens to any project whose rules live in prose. The repo already has the right principle, which is that executable sources win. The fix is to generate the prose from the registry, and to do it before 231 files are edited to match rules that are still moving.

## Decide what a screenshot is for

Five quests had an image. "Add screenshots everywhere" would have produced a few hundred pictures of terminal text, which a reader cannot copy, search or have read aloud.

The plan uses four rules instead. A figure shows the state the learner should be in after a step. Terminal text stays text, with the expected output taken from a real run. Diagrams stay as Mermaid. Pages the quest builds are captured automatically; screens owned by someone else are captured by hand and dated.

## What went wrong along the way

- The agent assumed the wiki-link footer on each quest rendered as literal double brackets. Fetching one live page showed a theme script converts them. The finding changed from "broken" to "works, but its generator is missing".
- A first attempt to sort quests by what the learner looks at matched a line that appears in nearly every prerequisites block, and filed 218 quests under desktop apps. The second attempt used the repo's own step planner.
- A regular expression meant to pull per-quest scores out of 130 reports returned nonsense, because the report format had changed over time. Those numbers were dropped in favour of the ledger.
- After drafting, every number the agent had written from memory was recomputed. Eight were wrong.

## Working with an AI agent on a review this size

- **Send the reading out and keep the measuring.** Three read-only sub-agents surveyed the validation rules, the automation and the page rendering while the main session ran the audits. Each brief asked for file and line citations and set a word limit.
- **Check a report before citing it.** A sub-agent's summary is a claim. A short loop confirmed the twelve missing files before they went into the plan.
- **Fix the population first.** Counts disagreed until every one was recomputed over the same 231 files.
- **Label estimates.** Where the plan guesses, it says so and names the pilot that will replace the guess.

## Verify

```bash
make quest-audit
head -5 .quests/DASHBOARD.md
```

The first command reports `216/216 quests pass (avg 94.8%)`. The second shows the ledger line, which begins `**0/27** slices perfect`. You'll know it worked when your output matches both: the audit passes everything while the ledger shows no perfect slice. The distance between those two lines is what the plan sets out to close.

The plan is in the repository at [docs/quests/QUEST_OVERHAUL_PLAN.md](https://github.com/bamr87/it-journey/blob/main/docs/quests/QUEST_OVERHAUL_PLAN.md).
