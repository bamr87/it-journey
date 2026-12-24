---
title: Mastering Branches and Pull Requests for Developers
author: IT-Journey Team
description: 'Master Git branch types and craft clear, reviewable pull requests with templates, test plans, and review etiquette to keep your repo pristine.'
preview: /images/previews/mastering-branches-and-pull-requests-for-developer.webp
date: '2025-04-18T13:43:43.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '0010'
difficulty: 🟢 Easy
estimated_time: 30-60 minutes
primary_technology: Collaboration
quest_type: main_quest
quest_series: Tools Collection
skill_focus: devops
learning_style: hands-on
permalink: /quests/0010/branches-and-pull-requests/
categories:
- Development
- Git
- Programming
- Version Control
- Web Development
tags:
- Collaboration
- Git
- GitHub
- Pull Requests
- Version Control
keywords:
  primary:
  - Collaboration
  - Git
  secondary:
  - GitHub
  - Pull Requests
  - Version Control
fmContentType: quest
comments: false
layout: quest
draft: false
---
* * * *

🧙‍♂️ Branch Like a Wizard: GitHub PR Sorcery 101
=================================================

Welcome to the enchanted forest of GitHub, where every branch is a path, and every pull request (PR) is a summoning ritual. Here's how to avoid conjuring chaos and keep your repo realm pristine.

* * * *

## 🎯 Quest Objectives

By the end of this quest you will be able to:

- [ ] **Name the five branch types** (main, feature, bugfix, hotfix, release) and say when each is used
- [ ] **Write a pull request description** with its five required parts: description, issue reference, test plan, screenshots and reviewer checklist
- [ ] **Use a pull request template** so every pull request arrives in the same shape

🌱 Branches: Not Just for Trees
-------------------------------

Treat your repo like a magical kingdom. You wouldn't build your dragon stable in the throne room, right? Same goes for your code. Use **branches** to separate your experiments, fixes, and glorious new features.

### ✨ The Five Sacred Branch Types:

| 🧪 Branch Type | 🏷️ Example | 🔮 Purpose | 🛡️ PR Requirements |
| --- |  --- |  --- |  --- |
| **Main** | `main` | Sacred source of truth (prod) | Must be peer-reviewed & tested by CI elders |
| --- |  --- |  --- |  --- |
| **Feature** | `feature/frog-translator` | New magic spell (feature) | Describe it well, include test scrolls |
| **Bugfix** | `bugfix/unicorn-glitch` | Patch a wild bug | Show your work: bug ref + how to summon it |
| **Hotfix** | `hotfix/melted-cauldron` | Urgent fix (prod on fire) | Small, fast, reviewed with haste |
| **Release** | `release/v3.1.4` | Prepare for kingdom-wide update | Reviewed, changelog updated, tagged with care |

* * * *

🧾 The Pull Request Prophecy
----------------------------

Think of a PR like a scroll you send to the council. It must be clear, complete, and convincing. If you send in a blank scroll with a title like "stuff," expect it to be eaten by the dragons of indifference.

### 📜 Required PR Runes:

-   **🧙 Description**: What magic did you perform and why?

-   **🪄 Issue Reference**: Link the scroll that foretold this change.

-   **🧪 Test Plan**: Describe the rituals used to verify your work.

-   **🎞️ Screenshots/Demos**: Visual proof your enchantments work (especially UI).

-   **✅ Reviewer Checklist**: Guide your reviewer like a map through the mountains.

### 🧪 Sample PR Template:

```markdown
## Description
Added Frog-to-English translation in login wizard.

## Fixes
Resolves issue #456

## Type of Change
- [x] Feature
- [ ] Bug Fix
- [ ] Minor Update
- [ ] Major Update

## Test Plan
1. Go to login
2. Select frog mode
3. Expect croaks to be translated into form input

## Screenshots
(Add enchanted frog footage here)

## Reviewer Checklist
- [ ] Code reviewed
- [ ] Tests passed
- [ ] Scrolls (docs) updated

```

* * * *

So next time you open a PR, channel your inner mage. Make it clear. Make it tested. And always, always remember: the main branch is sacred ground---don't walk on it with muddy boots.

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 0010 - Terminal Enhancement & Shell Mastery]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]

