---
title: 'The Looking Glass: X11, Desktops and Accessibility'
description: 'Read a display name, configure an X11 keyboard without a screen, tell xhost from xauth and learn who each accessibility feature helps: LPIC-1 topic 106, in labs.'
excerpt: 'Configure a screen you do not have, and a desktop for someone who cannot see it.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '0100'
difficulty: 🟢 Easy
estimated_time: 1-2 hours
primary_technology: x11
quest_type: main_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: 'The Second Trial: Exam 102'
skill_focus:
- infrastructure
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/0100/paladins-oath-06-the-looking-glass/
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
- x11
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - lpic-1
  - linux
  - exam-102
  secondary:
  - topic-106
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
  - /quests/0100/paladins-oath-05-the-written-ritual/
  unlocks_quests:
  - /quests/0101/paladins-oath-07-the-keepers-roster/
rewards:
  badges:
  - '🪞 Reader of the Glass — configured the unseen'
  skills_unlocked:
  - '🪞 X11 basics'
  - '♿ Accessibility awareness'
  progression_points: 40
validation_criteria:
  completion_requirements:
  - 'Lab 106.1 passes, and `./lab quiz 106` has no surprises left'
  skill_demonstrations:
  - 'Can solve the labs of topic 106 again on a fresh machine, without the solution'
environment:
  os:
  - linux
  shell:
  - bash
---
*In one tower of the castle hangs a looking glass. It can show you a window that is open in another castle entirely, as if you stood there. The younger knights have never used it; the older ones will not stop talking about it. This is a short chapter, and it carries four questions. Learn how the glass is addressed, who may look through it, and how to make the castle usable for someone who cannot see the glass at all.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Read a display name** such as `castle:1.0`, piece by piece
- [ ] **Configure a keyboard for X11** without having a screen
- [ ] **Tell `xhost` from `xauth`**, and say which one you would use
- [ ] **Match four accessibility features** to the person each one helps

## 🗺️ Quest Prerequisites

- **The practice ground** — the [LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) in the bashOS repository: `git clone https://github.com/bash-365/bashos.git && cd bashos/lpic-1`. Every `./lab` command below runs from there
- **Your fortress** — a Linux machine with Podman, Bash and Python 3.11 or newer. The practice machines are throwaway: `./lab reset debian` gives you a fresh one. Never practise on a machine that others depend on
- **[Chapter V](/quests/0100/paladins-oath-05-the-written-ritual/)** — environment variables, because `DISPLAY` is one

## 🧙‍♂️ Chapter 1: The Address of a Window

### ⚔️ Skills You'll Forge

- Taking apart `host:display.screen`

In X11, the machine with the *screen* is the server, and programs are its clients. That feels backwards until you notice who is serving what: the screen is the thing being shared.

```text
castle : 1 . 0
  │      │   └── screen: the first one, because counting starts at 0
  │      └────── display: the second one on that host
  └───────────── host: empty means this machine
```

Wayland, which most desktops use today, drops this network layer. Older programs run through a translator called Xwayland, and people who need a window from another machine use `ssh -X` or a remote desktop protocol.

## 🧙‍♂️ Chapter 2: Configuring the Unseen

### ⚔️ Skills You'll Forge

- Writing an `InputClass` section
- Reading a manual page you do not have installed

```bash
./lab start 106.1
./lab shell
```

The machine has no display. That is less strange than it sounds: most servers have none, and the files are the same. You need one drop-in file under `/etc/X11/xorg.conf.d/`, and three answers. xorg.conf(5) is not installed there, so read it on [manpages.debian.org](https://manpages.debian.org), as you would at work.

**Checkpoint.**

```text
$ ./lab check
  ok       the file has one complete InputClass section
  ok       the section has an identifier
  ok       it matches every keyboard
  ok       it sets the layout de
  ok       display is right
  ok       allow_host is right
  ok       error_file is right

Passed: Configure X11 without a screen
```

![Two runs of ./lab check 106.1: first seven red lines that say missing, then seven green lines that say ok and the word Passed](/assets/images/quests/0100/paladins-oath-06-the-looking-glass/01-the-unseen-configured.webp)

*Figure 1. Chapter 2 checkpoint: the examiner before and after. It never says how, only what.*

> 🛡️ **The exam's answer and the Paladin's answer.** The lab asks for the `xhost` command that admits a whole host, because the exam does. Every user on that host could then watch your screen and your keystrokes. In real castles use `ssh -X`, which carries a secret for one session, and is what `xauth` manages.

## 🧙‍♂️ Chapter 3: A Castle for Everyone

### ⚔️ Skills You'll Forge

- Choosing the feature that fits the need

There is no lab for the desktops (106.2) and accessibility (106.3), because the exam asks only for awareness. A Paladin is asked for more: one day, somebody will need you to know this.

| Feature | Helps someone who |
|---|---|
| **Sticky keys** | cannot hold down two keys at once |
| **Slow keys** | brushes keys by accident: a key counts only after a moment |
| **Bounce keys** | presses the same key twice without wanting to |
| **Screen reader** (Orca) | cannot see the screen |
| **On-screen keyboard** | can use a pointer, but not a keyboard |

**Checkpoint.** Test yourself on the whole topic. There are four questions:

```bash
./lab quiz 106
```

## 🎮 Mastery Challenges

**🟢 Walk in their boots.** Turn on sticky keys on your own desktop and use them for ten minutes. Then try your three most common tasks without a pointer.

**Success Criteria:**

- [ ] You can say what `DISPLAY=:0` means, and what changes with a host in front
- [ ] You know where the accessibility settings are on the desktop you use every day

## 🏆 Quest Rewards & Achievements

- 🪞 Reader of the Glass — configured the unseen
- 🏆 **40 XP** toward the campaign

## 🗺️ Next Steps in Your Journey

- ➡️ **Next chapter:** [Chapter VII — The Keeper's Roster](/quests/0101/paladins-oath-07-the-keepers-roster/)
- ⬅️ **Previous chapter:** [Chapter V — The Written Ritual](/quests/0100/paladins-oath-05-the-written-ritual/)
- 👑 **Campaign hub:** [The Paladin's Oath](/quests/codex/paladins-oath/)

## 🧭 The Same Road, Told Three Ways

This chapter is the story. The same topic exists in three other forms, and each is good at something the others are not:

- 📖 **Study:** [the course notes for topic 106](https://bash-365.github.io/bashos/lpic-1/106-user-interfaces-and-desktops/) list every command, file and term LPI names, with no dragons
- 💼 **Apply:** [Accounts, schedules and logs as controls](https://www.bash-365.com/tools/business/accounts-schedules-and-logs/) is what this topic is worth to a business, for the person who has to pay for it
- 🃏 **Laugh, then learn:** lifehacker.dev on [an honest review of this practice ground, the monitor-less monitor lab included](https://lifehacker.dev/tools/bashos-lpic-1-honest-review/)

## 📚 Resources

- [Course notes: topic 106](https://bash-365.github.io/bashos/lpic-1/106-user-interfaces-and-desktops/) and [all labs](https://bash-365.github.io/bashos/lpic-1/labs/) — the practice ground's own pages
- [LPIC-1 objectives](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — LPI's official list, version 5.0
- [X(7)](https://manpages.debian.org/trixie/xorg-docs-core/X.7.en.html) — display names and access control
- [Wayland](https://wayland.freedesktop.org/) — the protocol that is replacing X11
- [Orca](https://orca.gnome.org/) — the screen reader of the GNOME desktop

## 🤝 Quest Completion Checklist

- [ ] Lab 106.1 passes, and `./lab quiz 106` has no surprises left
- [ ] `./lab quiz 106` no longer surprises you
- [ ] Your grimoire has one thing this chapter showed you that you had believed the other way round

*Lab output and pictures in this chapter were recorded on 25 December 2026 (26 December in UTC) from the course's own machines: Debian 13, Rocky Linux 10 and openSUSE Leap 16. The pictures show [CHUI](https://bash-365.github.io/bashos/chui/), bashOS's terminal environment, whose highlighting makes them easier to read. `./lab shell` gives you plain Bash, and the commands are the same. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses this quest.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Previous:** [[The Written Ritual: Shell Environment and Scripts]] **Next:** [[The Keeper's Roster: Users, Schedules and Locales]] **Level hub:** [[Level 0100 - Frontend Development & Docker]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Written Ritual: Shell Environment and Scripts]] **Unlocks:** [[The Keeper's Roster: Users, Schedules and Locales]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
