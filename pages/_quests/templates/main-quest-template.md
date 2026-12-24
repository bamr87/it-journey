---
title: '[Quest Title]: [Descriptive Subtitle]'
description: 'The master scaffold for authoring IT-Journey quests: copy this template, fill the frontmatter and the canonical sections, and ship a complete adventure.'
date: '2025-11-29T22:51:57.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
preview: /images/previews/quest-title-descriptive-subtitle.webp
level: 'XXXX'
difficulty: 🟢 Easy
estimated_time: 30-45 minutes
primary_technology: main-tech
quest_type: main_quest
fmContentType: quest
layout: quest
skill_focus:
- fullstack
learning_style: hands-on
quest_series: '[series-name]'
quest_line: '[Campaign/storyline name]'
quest_arc: '[Story arc or thematic grouping]'
excerpt: One-sentence summary of the quest's core learning objective
author: IT-Journey Team
tags:
- 'XXXX'
- main-tech
- main_quest
- hands-on
categories:
- Quests
keywords:
  primary:
  - main-tech
  secondary:
  - hands-on
permalink: /quests/XXXX/quest-slug/
# The page renders these three blocks itself (sidebar, rewards panel, quest graph).
# Keep the lists here; do not repeat them in the body.
quest_dependencies:
  required_quests: []
  recommended_quests: []
  unlocks_quests: []
prerequisites:
  knowledge_requirements:
  - Basic command line navigation
  system_requirements:
  - Modern OS (macOS, Windows 10+, Linux)
  skill_level_indicators:
  - '[Recommended skill level description]'
rewards:
  badges:
  - 🏆 [Achievement Badge Name]
  skills_unlocked:
  - 🛠️ [Tool or Technology Mastery]
  progression_points: 50
  unlocks_features:
  - '[Feature or capability unlocked]'
validation_criteria:
  completion_requirements:
  - All primary objectives completed
  skill_demonstrations:
  - Can implement [skill] independently
  knowledge_checks:
  - Can troubleshoot [common issue]
# The machines this quest is written for. List only the paths the body provides.
environment:
  os:
  - macos
  - windows
  - linux
  shell:
  - zsh
  - bash
  - powershell
  variables:
    project_dir: quest-slug
# Add once the quest has been run as written, start to finish:
# verified:
#   date: 'YYYY-MM-DD'
#   by: who or what ran it
#   environment: linux / bash
#   versions:
#     tool: '1.2.3'
comments: true
draft: true
---
*Greetings, brave adventurer! Welcome to **[Quest Name]**. In one or two sentences, name the real-world skill this quest teaches and what is at stake for the learner.*

## 📖 The Legend Behind This Quest

*Optional. A short story that frames why [technology] matters. Keep it to two paragraphs, and keep the facts in the chapters.*

## 🎯 Quest Objectives

By the time you complete this quest, you will be able to:

### Primary Objectives (Required for Quest Completion)

- [ ] **[Specific Learning Goal 1]** - one measurable skill, delivered by Chapter 1
- [ ] **[Specific Learning Goal 2]** - one measurable skill, delivered by Chapter 2
- [ ] **[Specific Learning Goal 3]** - one measurable skill, delivered by Chapter 3

### Secondary Objectives (Bonus Achievements)

- [ ] **[Advanced Skill 1]** - delivered by a Mastery Challenge

Every objective must be delivered by a chapter or a challenge. If nothing in the quest teaches it, remove it.

## 🗺️ Quest Prerequisites

The knowledge and system requirements are listed in the sidebar, from this page's frontmatter. Use this section for the one thing a list cannot do: a check the learner can run before starting.

```bash
[verification-command] --version
```

```text
[tool] 1.2.3
```

If the command is not found, start with [Prerequisite Quest Title](/quests/XXXX/prerequisite-slug/).

## 🌍 Choose Your Adventure Platform

*Pick the path that matches your machine. The environment control at the top of the page hides the others.*

### 🍎 macOS Kingdom Path

<details markdown="1">
<summary>Click to expand macOS instructions</summary>

```bash
brew install [package-name]
[verification-command] --version
```

</details>

### 🪟 Windows Empire Path

<details markdown="1">
<summary>Click to expand Windows instructions</summary>

```powershell
winget install [package-name]
[verification-command] --version
```

</details>

### 🐧 Linux Territory Path

<details markdown="1">
<summary>Click to expand Linux instructions</summary>

```bash
sudo apt update && sudo apt install -y [package-name]
[verification-command] --version
```

</details>

## 🧙‍♂️ Chapter 1: [Technology] Foundation - Setting Up Your Workshop

*One or two sentences on what this chapter builds and why it comes first.*

### ⚔️ Skills You'll Forge in This Chapter

- [Skill 1]
- [Skill 2]

### 🏗️ Build It

**Step 1: [What this step does]**

```bash
[setup-command-1]
```

**Step 2: [What this step does]**

```bash
[setup-command-2]
```

### ✅ Checkpoint

Run this to confirm the chapter worked:

```bash
[check-command]
```

You should see:

```text
[the real output, pasted from a run]
```

If the result is something you look at and not something you read, add a figure. Describe what is visible in the alt text, and say what to check in the caption:

```markdown
![Browser showing [what is visible], with [the detail that proves it worked]](/assets/images/quests/XXXX/quest-slug/01-chapter-1-result.webp)

*Figure 1. Chapter 1 checkpoint: [what the learner should check].*
```

## 🧙‍♂️ Chapter 2: [Advanced Topic] - Leveling Up Your Skills

*One or two sentences on what this chapter adds.*

### ⚔️ Skills You'll Forge in This Chapter

- [Skill 1]
- [Skill 2]

### 🏗️ Build It

[Steps, each with its command.]

### ✅ Checkpoint

```bash
[check-command]
```

```text
[the real output, pasted from a run]
```

## 🧙‍♂️ Chapter 3: [Real-World Application] - Practical Mastery

*One or two sentences on the real problem this chapter solves.*

### ⚔️ Skills You'll Forge in This Chapter

- [Skill 1]
- [Skill 2]

### 🏗️ Build It

[Steps, each with its command.]

### ✅ Checkpoint

```bash
[check-command]
```

```text
[the real output, pasted from a run]
```

## 🎮 Mastery Challenges

### 🟢 Novice Challenge: [Basic Implementation]

**Objective**: [What to build]

- [ ] [Requirement 1]
- [ ] [Requirement 2]

**Validation**: run `[command]` and compare the output with the checkpoint in Chapter 1.

### 🟡 Intermediate Challenge: [Enhanced Implementation]

**Objective**: [What to build]

- [ ] [Requirement 1]
- [ ] [Requirement 2]

**Validation**: [How to verify success]

### 🔴 Advanced Challenge: [Complex Implementation]

**Objective**: [What to build]

- [ ] [Requirement 1]
- [ ] [Requirement 2]

**Validation**: [How to verify success]

## 📚 Resources

Official documentation first. Every link must be one you opened.

- [Technology official docs](https://example.com) - [what to read there]
- [Related tool documentation](https://example.com) - [what to read there]

## 🤝 Quest Completion Checklist

Run the final check. It exercises everything the quest built:

```bash
[final-check-command]
```

```text
[the real output, pasted from a run]
```

```markdown
![[What the finished result looks like]](/assets/images/quests/XXXX/quest-slug/02-finish-line.webp)

*Figure 2. The finish line: [what the learner should check].*
```

- [ ] The final check prints the output above
- [ ] Every primary objective is ticked
- [ ] At least one Mastery Challenge is complete

Solution material, where it exists, lives in `test/quest-solutions/<LEVEL>/<quest-slug>/`. Finish the quest before opening it.

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level hub title]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]

**Quest Status**: 🔮 Placeholder (Content to be developed)
