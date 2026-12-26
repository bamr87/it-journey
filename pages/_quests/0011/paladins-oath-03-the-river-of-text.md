---
title: 'The River of Text: Pipelines, Patterns and Processes'
description: 'Build pipelines one tool at a time, catch the counts that lie, control processes and edit in vi: LPIC-1 topic 103, the largest of both exams, in eight labs.'
excerpt: 'Two pipelines, no errors, and only one true answer.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '0011'
difficulty: 🔴 Hard
estimated_time: 6-9 hours
primary_technology: bash
quest_type: main_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: 'The First Trial: Exam 101'
skill_focus:
- infrastructure
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/0011/paladins-oath-03-the-river-of-text/
fmContentType: quest
layout: quest
draft: false
comments: true
categories:
- Quests
- Linux
- Certification
tags:
- '0011'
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
  - exam-101
  secondary:
  - topic-103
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
  - /quests/0010/paladins-oath-02-the-stocked-keep/
  - /quests/0010/bash-scripting/
  unlocks_quests:
  - /quests/0011/paladins-oath-04-the-vault-foundations/
rewards:
  badges:
  - '🌊 River Reader — proved a believable pipeline wrong'
  skills_unlocked:
  - '🌊 Text pipelines'
  - 'ᚱ Regular expressions'
  - '🫀 Process control'
  progression_points: 80
validation_criteria:
  completion_requirements:
  - 'Labs 103.1 to 103.8 pass'
  skill_demonstrations:
  - 'Can solve the labs of topic 103 again on a fresh machine, without the solution'
environment:
  os:
  - linux
  shell:
  - bash
---
*The realm does not speak in pictures. It speaks in lines of text, thousands every hour, pouring past the walls like a river. Most people see noise. A Paladin kneels at the bank with a few small tools, joins them end to end, and lifts out the single sentence that matters. This is the longest chapter of the first trial, because it carries the most weight: 26 of the exam's 60 questions flow from here.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Build a pipeline one tool at a time**, and check each joint before adding the next
- [ ] **Say why `uniq` needs `sort`**, and show the wrong answer it gives alone
- [ ] **Tell a pattern from plain text**, and choose the right `grep`
- [ ] **Send output where you want it**, in the order you want it
- [ ] **Command processes**: end, pause, detach and reprioritize them
- [ ] **Edit a file in `vi`** without leaving the editor, or panicking in it

## 🗺️ Quest Prerequisites

- **The practice ground** — the [LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) in the bashOS repository: `git clone https://github.com/bash-365/bashos.git && cd bashos/lpic-1`. Every `./lab` command below runs from there
- **Your fortress** — a Linux machine with Podman, Bash and Python 3.11 or newer. The practice machines are throwaway: `./lab reset debian` gives you a fresh one. Never practise on a machine that others depend on
- **[Bash Incantations](/quests/0010/bash-scripting/)** — helpful, not required: you will type many short commands here, and few scripts

## 🧙‍♂️ Chapter 1: The Tally at the River

### ⚔️ Skills You'll Forge

- Joining small tools into one question

A web server's log waits in the lab. Who knocks most often?

```bash
./lab start 103.2
./lab shell
head -2 ~/logs/access.log
```

```text
192.0.2.29 - - [01/Mar/2026:07:30:45 +0000] "GET /page/36 HTTP/1.1" 200 2188
192.0.2.23 - - [01/Mar/2026:01:14:22 +0000] "GET /page/3 HTTP/1.1" 200 4851
```

The address is the first field. Cut it out, count the repeats, sort by the count, keep three. Try it first *without* the inner `sort`:

```bash
cut -d ' ' -f 1 ~/logs/access.log | uniq -c | sort -rn | head -n 3
cut -d ' ' -f 1 ~/logs/access.log | sort | uniq -c | sort -rn | head -n 3
```

**Checkpoint.** Two answers, both printed with total confidence. Only the second is true:

```text
      4 192.0.2.10
      3 192.0.2.13
      3 192.0.2.13
```

```text
    101 192.0.2.10
     78 192.0.2.11
     59 192.0.2.15
```

`uniq` compares each line only with the one before it. The first answer even lists the same address twice, which is your clue. **No tool reported an error.** That is the river's danger: a broken pipe is loud, and a wrong question is silent.

## 🧙‍♂️ Chapter 2: Runecraft, and the Number That Lied

### ⚔️ Skills You'll Forge

- Seeing the difference between a pattern and a text
- Distrusting a count you have not looked behind

Lab 103.7 hides the finest trap in this course. You must count the lines of `~/mixed.txt` that contain the exact text `a.b*c`:

```bash
./lab start 103.7
./lab shell
grep -c  'a.b*c' ~/mixed.txt
grep -cF 'a.b*c' ~/mixed.txt
```

**Checkpoint.** Both print the same number:

```text
2
2
```

So the `-F` did not matter? Take off the `-c` and look at the lines themselves:

```bash
grep  'a.b*c' ~/mixed.txt
grep -F 'a.b*c' ~/mixed.txt
```

As a rune, `a.b*c` means *an a, any one character, any number of b's, a c*. It finds `axbbc` and `aXbbbc`, and it does **not** find the text on the line about version 2.11. With `-F`, the text is only text. Two different sets of lines, the same count. If you had checked only the number, you would have carried a wrong spell to the Frontier.

![Terminal on the debian machine: grep highlights axbbc and aXbbbc on lines 4 and 6, grep -F highlights the text a.b*c on lines 3 and 4, and both counts are 2](/assets/images/quests/0011/paladins-oath-03-the-river-of-text/01-two-different-twos.webp)

*Figure 1. Chapter 2 checkpoint: the red shows what each spell really matched. Lines 4 and 6 above, lines 3 and 4 below, and the same count for both.*

```text
$ ./lab check
  ok       ~/active.conf has the four active lines
  ok       ~/addresses.txt has the three addresses
  ok       ~/words.txt has the five words
  ok       literal is right
  ok       every URL in ~/server.conf uses https
  ok       the listen line has port 8443, the URLs do not

Passed: Search and change text with regular expressions
```

## 🧙‍♂️ Chapter 3: Streams, Daemons and the Bit Forge

### ⚔️ Skills You'll Forge

- Redirecting two streams without crossing them
- Ending a process that does not want to end

Six more labs carry the rest of the topic. Take them in this order:

```bash
./lab start 103.1     # quoting, variables, finding commands
./lab start 103.3     # find, cp, tar, cpio, dd
./lab start 103.4     # redirection, tee, xargs
./lab start 103.5     # signals, nohup, tmux
./lab start 103.6     # nice and renice (in the vm)
./lab start 103.8     # vi
```

Three rules save the most time:

- **Order matters in redirection.** `> log 2>&1` sends both streams to the file. `2>&1 > log` sends errors to the screen, because at that moment the screen is where output goes.
- **Ask politely first.** `kill` sends SIGTERM, which a program can answer by tidying up. SIGKILL (9) cannot be refused, and nothing gets tidied.
- **In `vi`, when lost, press `Esc`.** Then `:q!` leaves without saving. You are never trapped. You are in a mode.

**Checkpoint.** The examiner's word on 103.5:

```text
$ ./lab check
  ok       no alpha is running
  ok       stubborn is gone
  ok       gamma still exists
  ok       gamma is paused
  ok       longjob is running
  ok       longjob survives a logout
  ok       ~/longjob.log is being written
  ok       there is a tmux session exam

Passed: Control running processes
```

## 🎮 Mastery Challenges

**🟡 One line, no files.** From `access.log`, print the five pages that returned status 404 most often. Build it one `|` at a time.

**🔴 Prove a pipeline wrong.** Write a pipeline that gives a believable wrong answer without any error, then the check that exposes it. Keep both in your grimoire.

**Success Criteria:**

- [ ] You look at matching lines before you trust a count
- [ ] You can leave `vi` in under two seconds

## 🏆 Quest Rewards & Achievements

- 🌊 River Reader — proved a believable pipeline wrong
- 🏆 **80 XP** toward the campaign

## 🗺️ Next Steps in Your Journey

- ➡️ **Next chapter:** [Chapter IV — The Vault Foundations](/quests/0011/paladins-oath-04-the-vault-foundations/)
- ⬅️ **Previous chapter:** [Chapter II — The Stocked Keep](/quests/0010/paladins-oath-02-the-stocked-keep/)
- 👑 **Campaign hub:** [The Paladin's Oath](/quests/codex/paladins-oath/)

## 🧭 The Same Road, Told Three Ways

This chapter is the story. The same topic exists in three other forms, and each is good at something the others are not:

- 📖 **Study:** [the course notes for topic 103](https://bash-365.github.io/bashos/lpic-1/103-gnu-and-unix-commands/) list every command, file and term LPI names, with no dragons
- 💼 **Apply:** [Scripts your auditor can read](https://www.bash-365.com/tools/business/scripts-your-auditor-can-read/) is what this topic is worth to a business, for the person who has to pay for it
- 🃏 **Laugh, then learn:** lifehacker.dev on [why `uniq` lies until you sort](https://lifehacker.dev/hacks/sort-uniq-count-tally/)

## 📚 Resources

- [Course notes: topic 103](https://bash-365.github.io/bashos/lpic-1/103-gnu-and-unix-commands/) and [all labs](https://bash-365.github.io/bashos/lpic-1/labs/) — the practice ground's own pages
- [LPIC-1 objectives](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — LPI's official list, version 5.0
- [GNU Coreutils manual](https://www.gnu.org/software/coreutils/manual/) — every filter in this chapter
- [regex(7)](https://man7.org/linux/man-pages/man7/regex.7.html) — basic and extended expressions, exactly
- [Bash manual: Redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html) — why the order matters

## 🤝 Quest Completion Checklist

- [ ] Labs 103.1 to 103.8 pass
- [ ] `./lab quiz 103` no longer surprises you
- [ ] Your grimoire has one thing this chapter showed you that you had believed the other way round

*Lab output and pictures in this chapter were recorded on 25 December 2026 (26 December in UTC) from the course's own machines: Debian 13, Rocky Linux 10 and openSUSE Leap 16. The pictures show [CHUI](https://bash-365.github.io/bashos/chui/), bashOS's terminal environment, whose highlighting makes them easier to read. `./lab shell` gives you plain Bash, and the commands are the same. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses this quest.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Previous:** [[The Stocked Keep: Packages, Libraries, LVM and GRUB]] **Next:** [[The Vault Foundations: Disks, fstab and Permissions]] **Level hub:** [[Level 0011 - Development Tools & AI Integration]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Stocked Keep: Packages, Libraries, LVM and GRUB]] · [[Bash Incantations: Level 0010 Scripting Quest]] **Unlocks:** [[The Vault Foundations: Disks, fstab and Permissions]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
