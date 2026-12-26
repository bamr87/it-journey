---
title: 'The Written Ritual: Shell Environment and Scripts'
description: 'Learn which file each shell reads, then write two Bash scripts that check their input, survive spaces and return honest exit statuses: LPIC-1 topic 105, in labs.'
excerpt: 'The happy path takes two minutes. The lab is about the other paths.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '0100'
difficulty: 🟡 Medium
estimated_time: 2-4 hours
primary_technology: bash
quest_type: main_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: 'The Second Trial: Exam 102'
skill_focus:
- infrastructure
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/0100/paladins-oath-05-the-written-ritual/
fmContentType: quest
layout: quest
draft: false
comments: true
categories:
- Quests
- Linux
- Certification
tags:
- '0100'
- linux
- lpic-1
- certification
- bash
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - lpic-1
  - linux
  - exam-102
  secondary:
  - topic-105
  - system-administration
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Can move around in a terminal and run commands
  - Has finished the earlier chapters, or knows their topics
  system_requirements:
  - A Linux machine with Podman, Bash and Python 3.11 or newer
  - Access to /dev/kvm for the labs that use the virtual machine
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/0011/paladins-oath-04-the-vault-foundations/
  - /quests/0010/bash-scripting/
  unlocks_quests:
  - /quests/0100/paladins-oath-06-the-looking-glass/
rewards:
  badges:
  - '🖋️ Scribe of Safe Rituals — wrote scripts that fail as gracefully as they succeed'
  skills_unlocked:
  - '🖋️ Defensive Bash scripting'
  - '🐚 Shell startup files'
  progression_points: 50
validation_criteria:
  completion_requirements:
  - 'Labs 105.1 and 105.2 pass'
  skill_demonstrations:
  - 'Can solve the labs of topic 105 again on a fresh machine, without the solution'
environment:
  os:
  - linux
  shell:
  - bash
---
*Any traveler can cast a spell once. A Paladin writes it down, so that a stranger can cast it at midnight, half asleep, with a name that has a space in it. The second trial begins with ink: the margins of your own spellbook, and two short rituals that must fail as gracefully as they succeed.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Know which file the shell reads**, and for whom
- [ ] **Change the environment** for one user, for all users, and for users who do not exist yet
- [ ] **Write a script that checks its input** and answers with the right exit status
- [ ] **Survive a space in a file name**

## 🗺️ Quest Prerequisites

- **The practice ground** — the [LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) in the bashOS repository: `git clone https://github.com/bash-365/bashos.git && cd bashos/lpic-1`. Every `./lab` command below runs from there
- **Your fortress** — a Linux machine with Podman, Bash and Python 3.11 or newer. The practice machines are throwaway: `./lab reset debian` gives you a fresh one. Never practise on a machine that others depend on
- **[Bash Incantations](/quests/0010/bash-scripting/)** — variables, conditions and loops
- **[Chapter IV](/quests/0011/paladins-oath-04-the-vault-foundations/)** — you passed the First Gate, or you start the second trial first, which LPI allows

## 🧙‍♂️ Chapter 1: Which Page Does the Shell Read?

### ⚔️ Skills You'll Forge

- Putting a setting in the one file where it belongs

| Page | Read by | Put here |
|---|---|---|
| `/etc/profile`, `/etc/profile.d/*.sh` | Login shells of everyone | The search path for all users |
| `~/.bash_profile`, `~/.bash_login` or `~/.profile` | Your login shells: only the first one found | Your exported variables |
| `~/.bashrc` | Your interactive shells | Aliases and functions |
| `/etc/skel/` | Nobody. It is copied into the home of each *new* user | Files every newcomer should start with |

An alias in `~/.profile` seems to work until you open a second terminal. A `PATH` in your own `~/.bashrc` helps no one else. The question is never only *what*, but *for whom, and when*.

```bash
./lab start 105.1
./lab shell
```

**Checkpoint.**

```text
$ ./lab check
  ok       student finds the programs in /opt/tools/bin
  ok       a new user finds them too
  ok       the rest of the PATH is still there
  ok       ll is an alias for ls -l
  ok       mkcd creates a directory and enters it
  ok       programs see PAGER=less
  ok       a new account has bin and WELCOME.txt

Passed: Set up the shell for yourself and for others
```

## 🧙‍♂️ Chapter 2: Two Rituals

### ⚔️ Skills You'll Forge

- Refusing bad input with a message and a status
- Quoting every variable, every time

```bash
./lab start 105.2
```

You write `countdown` and `savedir`. The happy path takes two minutes. The lab is about the other paths: no argument, a word where a number should be, a directory that is not there. Here is the skeleton of every trustworthy script, with the count left for you:

```bash
#!/bin/bash
if [ $# -ne 1 ] || ! [[ $1 =~ ^[0-9]+$ ]]; then
  echo "Usage: countdown N" >&2   # a complaint goes to standard error
  exit 2                          # and the caller can see that it failed
fi
```

**Checkpoint.** Put it to the question three ways:

```text
$ countdown 3
3
2
1
Go!
$ countdown; echo status=$?
Usage: countdown N
status=2
$ countdown three; echo status=$?
Usage: countdown N
status=2
```

![Terminal on the debian machine: countdown 3 prints 3, 2, 1, Go!, while countdown without a number and countdown three print a usage line, and echo shows the exit status 2 both times](/assets/images/quests/0100/paladins-oath-05-the-written-ritual/01-a-graceful-refusal.webp)

*Figure 1. Chapter 2 checkpoint: the arrow after a refusal is red. The shell saw the exit status, not the words.*

And a directory with a space in its name, the oldest trap in the realm:

```text
$ savedir "my docs" "my docs.tgz"; echo status=$?; tar tzf "my docs.tgz"
status=0
my docs/
my docs/a
```

If you got `my: Cannot stat`, some variable in your ritual lost its quotes.

```text
$ ./lab check
  ok       both begin with a shebang for Bash
  ok       countdown 3 prints 3, 2, 1, Go!
  ok       countdown 12 works too
  ok       without an argument the status is 2
  ok       with a word the status is 2
  ok       the message goes to standard error
  ok       savedir packs a directory
  ok       savedir ends with 1 if there is no directory
  ok       root got the mail

Passed: Write two shell scripts
```

## 🎮 Mastery Challenges

**🟡 Let a familiar proofread you.** Run [ShellCheck](https://www.shellcheck.net/) over both scripts. Fix each finding, and write down the one you did not understand.

**🔴 A ritual that tells on itself.** Extend `savedir` so that it refuses to overwrite an existing archive. Choose an exit status other than 1, and document it in a comment.

**Success Criteria:**

- [ ] A script calling yours can tell success from failure without reading the text
- [ ] You can name the file for each of the four rows above without looking

## 🏆 Quest Rewards & Achievements

- 🖋️ Scribe of Safe Rituals — wrote scripts that fail as gracefully as they succeed
- 🏆 **50 XP** toward the campaign

## 🗺️ Next Steps in Your Journey

- ➡️ **Next chapter:** [Chapter VI — The Looking Glass](/quests/0100/paladins-oath-06-the-looking-glass/)
- ⬅️ **Previous chapter:** [Chapter IV — The Vault Foundations](/quests/0011/paladins-oath-04-the-vault-foundations/)
- 👑 **Campaign hub:** [The Paladin's Oath](/quests/codex/paladins-oath/)

## 🧭 The Same Road, Told Three Ways

This chapter is the story. The same topic exists in three other forms, and each is good at something the others are not:

- 📖 **Study:** [the course notes for topic 105](https://bash-365.github.io/bashos/lpic-1/105-shells-and-scripting/) list every command, file and term LPI names, with no dragons
- 💼 **Apply:** [Scripts your auditor can read](https://www.bash-365.com/tools/business/scripts-your-auditor-can-read/) is what this topic is worth to a business, for the person who has to pay for it
- 🃏 **Laugh, then learn:** lifehacker.dev on [making Bash fail loudly](https://lifehacker.dev/hacks/bash-strict-mode-fail-loudly/)

## 📚 Resources

- [Course notes: topic 105](https://bash-365.github.io/bashos/lpic-1/105-shells-and-scripting/) and [all labs](https://bash-365.github.io/bashos/lpic-1/labs/) — the practice ground's own pages
- [LPIC-1 objectives](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — LPI's official list, version 5.0
- [Bash manual: Startup Files](https://www.gnu.org/software/bash/manual/html_node/Bash-Startup-Files.html) — the exact order
- [ShellCheck wiki](https://www.shellcheck.net/wiki/) — an explanation for every finding

## 🤝 Quest Completion Checklist

- [ ] Labs 105.1 and 105.2 pass
- [ ] `./lab quiz 105` no longer surprises you
- [ ] Your grimoire has one thing this chapter showed you that you had believed the other way round

*Lab output and pictures in this chapter were recorded on 25 December 2026 (26 December in UTC) from the course's own machines: Debian 13, Rocky Linux 10 and openSUSE Leap 16. The pictures show [CHUI](https://bash-365.github.io/bashos/chui/), bashOS's terminal environment, whose highlighting makes them easier to read. `./lab shell` gives you plain Bash, and the commands are the same. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses this quest.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Previous:** [[The Vault Foundations: Disks, fstab and Permissions]] **Next:** [[The Looking Glass: X11, Desktops and Accessibility]] **Level hub:** [[Level 0100 - Frontend Development & Docker]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Vault Foundations: Disks, fstab and Permissions]] · [[Bash Incantations: Level 0010 Scripting Quest]] **Unlocks:** [[The Looking Glass: X11, Desktops and Accessibility]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
