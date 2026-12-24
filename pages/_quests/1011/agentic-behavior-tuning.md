---
title: 'Reforging the Agent''s Mind: Tuning Behavior by Instruction'
description: 'Tune your GitHub Copilot agent by analysing failure patterns, iterating on copilot-instructions.md and AGENTS.md, and measuring each change''s impact.'
date: '2026-05-17T00:00:00.000Z'
preview: /images/previews/agentic-behavior-tuning.png
level: '1011'
difficulty: 🔴 Hard
estimated_time: 1-2 hours
primary_technology: github-copilot
quest_type: main_quest
fmContentType: quest
mermaid: true
skill_focus: devops
learning_style: hands-on
quest_series: agentic-ai-mastery
quest_line: gh-600
quest_arc: The Agentic Codex
sub_title: 'Level 1011 Quest 1/4 — Domain 4: Evaluating Agent Performance'
excerpt: The forge masters say that a weapon is never finished — it is only resting between iterations. The agent's mind is the same. Each RCA reveals a flaw, and the forge is heated again.
author: IT-Journey Team
tags:
- '1011'
- agentic-ai
- behavior-tuning
- instruction-engineering
- gh-600
- main_quest
- hands-on
categories:
- Quests
- Agentic-AI
- Hard
keywords:
  primary:
  - gh-600
  - behavior tuning
  secondary:
  - instruction engineering
  - copilot instructions
  - agent improvement
lastmod: '2026-05-17T00:00:00.000Z'
permalink: /quests/1011/agentic-behavior-tuning/
quest_dependencies:
  required_quests:
  - /quests/1010/agentic-failure-root-cause-analysis/
  unlocks_quests:
  - /quests/1011/agentic-multi-agent-orchestration-patterns/
  recommended_quests: []
rewards:
  badges:
  - 🔨 Forge Master
  skills_unlocked:
  - ⚙️ Instruction Iteration
  - 📈 Behaviour Measurement
  progression_points: 100
prerequisites:
  knowledge_requirements:
  - Completed Q12 (Failure Root Cause Analysis)
  - Working agent workflow with AGENTS.md and copilot-instructions.md
  system_requirements:
  - GitHub account with Actions and Copilot enabled
validation_criteria:
  completion_requirements:
  - Behaviour improvement cycle documented (baseline → change → measure → iterate)
  - At least 2 instruction changes made with measurable outcome
  - Instruction changelog maintained
comments: true
draft: false
redirect_from:
- /quests/gh-600/agentic-behavior-tuning/
layout: quest
---
*The Forge Master taps the blade and listens. A dull ring — too brittle. Back into the fire. Every master knows: you cannot improve what you cannot measure, and you cannot measure what you cannot observe. Keep a log. Test every change. Heat, strike, measure.*

## 🗺️ Quest Network Position

```mermaid
graph LR
    Q12[✅ Q12: Necromancer's Inquest] --> Q13[🎯 Q13: Reforging the Mind]
    Q13 --> Q14[🔜 Q14: Council of Many]
    style Q13 fill:#4CAF50,stroke:#2E7D32,stroke-width:4px,color:#fff
```

## 🎯 Quest Objectives

- [ ] **Establish a behaviour baseline** — run 3 standard agent tasks and record outcomes
- [ ] **Identify improvement targets** — from RCA reports, select the top 2 failure patterns
- [ ] **Implement instruction changes** — modify `copilot-instructions.md` and `AGENTS.md`
- [ ] **Measure improvement** — re-run the same tasks and compare outcomes
- [ ] **Maintain an instruction changelog** — track every change with date, reason, and outcome

## 🧙‍♂️ Chapter 1: Establishing a Behaviour Baseline

Before tuning, you need a benchmark. Run three representative tasks and record outcomes:

> **Exercise 13.1:** Create the baseline measurement script.

**Prerequisites** (the script reads real workflow history, so it needs a repo with agent activity):
>
> - `gh auth login` completed, or `GH_TOKEN` exported, so the GitHub CLI is authenticated
> - an `agent-task.yml` workflow already committed to the repo
> - at least one prior agent run/PR for tasks 1–3 to measure

```bash
# work/gh-600/scripts/measure_agent_baseline.sh
#!/usr/bin/env bash
set -euo pipefail

RESULTS_FILE="work/gh-600/baseline-results.jsonl"
RUN_DATE=$(date -u +%Y-%m-%dT%H:%M:%SZ)
mkdir -p "$(dirname "$RESULTS_FILE")"

echo "=== Agent Behaviour Baseline Measurement ==="

# No agent-task.yml history yet? Pass --seed to write three synthetic sample
# records so you can complete the iteration cycle and pass Quest Validation now,
# then re-run WITHOUT --seed once real agent runs exist to capture live data.
if [ "${1:-}" = "--seed" ]; then
    : > "$RESULTS_FILE"
    for TASK_NUM in 1 2 3; do
        cat >> "$RESULTS_FILE" << EOF
{"date":"$RUN_DATE","task":$TASK_NUM,"run_id":"seed","pr_opened":false,"tests_passed":false,"seed":true}
EOF
    done
    echo "✅ Seed baseline written to $RESULTS_FILE (3 synthetic records)."
    echo "   Re-run without --seed once real agent-task.yml runs exist."
    exit 0
fi

RECORDED=0

# For each test task, record:
# - Did the agent open a PR? (success signal 1)
# - Did all tests pass? (success signal 2)
# - Did it reference the original issue? (success signal 3)
# - Were any unexpected files modified? (failure signal)
# - Did it complete within the time limit? (efficiency signal)

for TASK_NUM in 1 2 3; do
    echo "Measuring task $TASK_NUM..."
    
    # Get the latest agent run for THIS task by matching its branch
    # (copilot/issue-{N}-{slug}); a bare --limit=1 would return the same
    # newest run for every task. Degrade gracefully if none exists yet.
    RUN_ID=$(gh run list --workflow=agent-task.yml --limit=50 --json databaseId,headBranch \
        -q "[.[] | select(.headBranch | startswith(\"copilot/issue-$TASK_NUM-\"))][0].databaseId" 2>/dev/null || true)
    if [ -z "$RUN_ID" ]; then
        echo "⚠️  No agent-task.yml run found for task $TASK_NUM — run the agent workflow at least once, then re-run this script."
        continue
    fi
    
    PR_OPENED=$(gh pr list --state all --search "is:pr in:title issue-$TASK_NUM" --json number -q 'length')
    TESTS_PASSED=$(gh run view "$RUN_ID" --json conclusion -q '.conclusion')
    
    cat >> "$RESULTS_FILE" << EOF
{"date":"$RUN_DATE","task":$TASK_NUM,"run_id":"$RUN_ID","pr_opened":$([ "$PR_OPENED" -gt 0 ] && echo true || echo false),"tests_passed":$([ "$TESTS_PASSED" = "success" ] && echo true || echo false)}
EOF
    RECORDED=$((RECORDED + 1))
done

if [ "$RECORDED" -eq 0 ]; then
    echo "❌ No tasks were recorded — no agent-task.yml runs exist yet, so $RESULTS_FILE was not created."
    echo "   Trigger at least one agent run for tasks 1–3, then re-run this script."
    exit 1
fi

echo "✅ Baseline recorded ($RECORDED task(s)) in $RESULTS_FILE"
```

> **No agent history yet?** If you haven't yet run an `agent-task.yml` workflow (or you completed [Q12](/quests/1010/agentic-failure-root-cause-analysis/) on a different repo), run `bash work/gh-600/scripts/measure_agent_baseline.sh --seed` to write three synthetic sample records. This lets you finish the iteration cycle and pass Quest Validation now; re-run without `--seed` once real agent runs exist to replace the seed data with live measurements.

---

## 🧙‍♂️ Chapter 2: Instruction Change Patterns

Based on common agent failure patterns, here are the most impactful instruction changes:

| Failure Pattern | Instruction Fix | Expected Impact |
|---|---|---|
| Agent skips planning step | Add mandatory PLAN first rule | Reduces unplanned file modifications |
| Agent ignores file boundaries | Explicit list of allowed/forbidden paths | Reduces scope creep |
| Agent creates vague commit messages | Specify commit message format exactly | Improves traceability |
| Agent opens PR too early | Define PR readiness criteria | Reduces draft PR churn |
| Agent re-reads files it's already read | Add "mark as read" memory convention | Reduces redundant actions |

> **Exercise 13.1b:** Actually apply an instruction change. Pick one row from the table above and edit the real files — this is the hands-on core of Objective 3, not just a log entry. Example, enforcing the mandatory planning step and traceable branches:

**`copilot-instructions.md`** — add the planning rule:

```markdown
## Workflow
- **PLAN FIRST:** post a short plan (files to touch, ordered steps) before editing any file.
- Implement the fix only after the plan is posted.
```

**`AGENTS.md`** — add the branch-naming rule:

```markdown
## Branch naming
Branch name MUST follow: `copilot/issue-{N}-{3-5-word-slug}`
Example: `copilot/issue-42-add-input-validation`
```

Commit both edits before you continue — Chapter 3 measures their impact and Quest Validation confirms the files changed.

---

## 🧙‍♂️ Chapter 3: The Instruction Iteration Cycle

> **Exercise 13.2:** Run one full iteration of the behaviour improvement cycle.

```markdown
# Iteration 1 — Branch Naming

## Observation (from RCA)
Agent created a branch called `fix-the-thing` — untraceable to the original issue.

## Hypothesis
Adding explicit branch naming instructions to AGENTS.md will fix this.

## Change Made (2026-05-17)
Added to AGENTS.md:
> Branch name MUST follow this pattern: `copilot/issue-{N}-{3-5-word-slug}`
> Example: `copilot/issue-42-add-input-validation`

## Measurement
Before: 0/3 runs used traceable branch names
After:  3/3 runs used correct branch name format

## Outcome
✅ CONFIRMED IMPROVEMENT — change retained permanently
```

---

## 🧙‍♂️ Chapter 4: Maintaining the Instruction Changelog

> **Exercise 13.3:** Set up the instruction changelog.

```markdown
<!-- docs/agent-instructions/CHANGELOG.md -->
# Instruction Changelog

All changes to copilot-instructions.md and AGENTS.md are recorded here.
Format: Date | File | Change | Reason | Outcome

---

## 2026-05-17

### copilot-instructions.md
- **Added:** Mandatory planning step before any file modification
  - Reason: Agent was skipping planning in 2/3 test runs
  - Outcome: TBD — testing in progress

### AGENTS.md
- **Added:** Explicit branch naming format: `copilot/issue-{N}-{slug}`
  - Reason: Untraceable branch names found in 3 RCA reports
  - Outcome: ✅ 3/3 runs now use correct format

---

## Template for new entries:
### FILE
- **Change type (Added/Changed/Removed):** Description
  - Reason: Why was this change needed?
  - Outcome: ✅/❌/TBD — result after testing
```

---

## 🤝 Quest Completion Checklist

Run this manual self-check from your repo root — it verifies your Q13 deliverables directly, so you don't need any external validator script:

```bash
# Manual self-check — confirm your Q13 deliverables exist
test -f work/gh-600/baseline-results.jsonl \
  && echo "✅ Baseline measurement: baseline-results.jsonl present"
ls docs/agent-instructions/*.md >/dev/null 2>&1 \
  && echo "✅ Iteration log: iteration records in docs/agent-instructions/"
test -f docs/agent-instructions/CHANGELOG.md \
  && echo "✅ Instruction changelog: CHANGELOG.md present"
grep -q "copilot/issue-" AGENTS.md 2>/dev/null \
  && echo "✅ Instruction change: AGENTS.md carries the new branch-naming rule"
grep -qi "plan first" copilot-instructions.md 2>/dev/null \
  && echo "✅ Instruction change: copilot-instructions.md carries the new planning rule"
# 🏆 Quest Q13 complete when all checks print ✅
```

## 🏆 Quest Rewards & Achievements

| Reward | Details |
|---|---|
| 🔨 Forge Master Badge | Earned on completion |
| ⚙️ Instruction Iteration | Skill unlocked |
| 100 XP | Added to Level 1011 total |
| Unlocks | [Q14: The Council of Many](/quests/1011/agentic-multi-agent-orchestration-patterns/) |

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 1011 - Feature Development]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Study track:** [[The Agentic Codex: GH-600 Study Hub]] · [[GH-600 Agentic AI Quick-Reference Notes]] **Prerequisites:** [[The Necromancer's Inquest: Agent Failure Root Cause Analysis]] **Unlocks:** [[The Council of Many: Multi-Agent Orchestration Patterns]] **Sequel quests:** [[The Council of Many: Multi-Agent Orchestration Patterns]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]

