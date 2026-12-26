---
title: 'Epic Quest: The Paladin''s Oath — LPIC-1'
description: 'Become a Linux administrator in ten chapters: break and repair real practice machines, cover every topic of the LPIC-1 certification, and pass two gates that test your hands as well as your memory.'
excerpt: 'Ten chapters, 41 labs that check your work, and two gates: the road from a login prompt to the LPIC-1 certification.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '1011'
difficulty: ⚔️ Epic
estimated_time: 40-60 hours
primary_technology: linux
quest_type: epic_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: From Login Prompt to Oathsworn
skill_focus:
- infrastructure
- security
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/codex/paladins-oath/
fmContentType: quest
layout: quest
draft: false
comments: true
mermaid: true
categories:
- Quests
- Linux
- Certification
tags:
- '1011'
- linux
- lpic-1
- certification
- system-administration
- epic_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - epic_quest
  - lpic-1
  - linux-administrator
  - linux-certification
  secondary:
  - exam-101
  - exam-102
  - podman-labs
  - bashos
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Can move around in a terminal and run commands
  - Has used Linux, or is willing to learn along the way
  system_requirements:
  - A Linux machine with Podman, Bash and Python 3.11 or newer
  - About 4 GB of disk space for the practice machines
  - Access to /dev/kvm, for the labs that boot a virtual machine
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/0000/terminal-fundamentals/
  - /quests/0000/linux-fundamentals/
  - /quests/0010/bash-scripting/
  unlocks_quests:
  - /quests/0010/paladins-oath-01-the-first-light/
  - /quests/0010/paladins-oath-02-the-stocked-keep/
  - /quests/0011/paladins-oath-03-the-river-of-text/
  - /quests/0011/paladins-oath-04-the-vault-foundations/
  - /quests/0100/paladins-oath-05-the-written-ritual/
  - /quests/0100/paladins-oath-06-the-looking-glass/
  - /quests/0101/paladins-oath-07-the-keepers-roster/
  - /quests/0110/paladins-oath-08-the-daemons-watch/
  - /quests/1000/paladins-oath-09-the-roads-between/
  - /quests/1011/paladins-oath-10-the-last-watch/
rewards:
  badges:
  - 👑 Oathsworn Paladin — finished all ten chapters and passed both gates
  - 📜 Breaker of Paper — beat the Paper Paladin with the word and the deed
  skills_unlocked:
  - 🛡️ Linux system administration on three distributions
  - 🔎 Finding faults from evidence, layer by layer
  - 🎓 Preparation for LPI exams 101-500 and 102-500
  progression_points: 300
  unlocks_features:
  - A runbook of your own for looking over a Linux machine you have never seen
validation_criteria:
  completion_requirements:
  - All ten chapters completed and both boss gates cleared
  - All 41 labs passed, shown by ./lab status
  skill_demonstrations:
  - Can solve labs from every topic on a fresh machine, without the solutions
  knowledge_checks:
  - Explains the difference between a change now and a change at every boot
  - Explains why a mock exam percentage is not an LPI score
environment:
  os:
  - linux
  shell:
  - bash
---
*There is a kind of knight who is never sung about. No one writes ballads of the night when nothing happened. But the lamps were lit, the gates held, the records were kept, and in the morning the whole castle went about its day without wondering why. In this realm that knight is the Paladin: keeper of strongholds, sworn to uptime. In the mortal world, the title is Linux administrator.*

*This campaign makes you one. You will not read about broken machines, you will be handed them. Forty-one times something is wrong, or missing, or waiting to be built, and forty-one times an examiner who cannot be charmed will look at the result.*

## 📜 Quest Metadata

| Field | Value |
|---|---|
| **Campaign** | The Paladin's Oath |
| **Chapters** | 10, one for each topic of LPIC-1, from Level 0010 to Level 1011 |
| **Time** | 40-60 hours. Six to ten weeks at an hour a day is a good pace |
| **Credential** | [LPIC-1: Linux Administrator](https://www.lpi.org/our-certifications/lpic-1-overview/), version 5.0 |
| **Exams** | 101-500 and 102-500: each has 60 questions in 90 minutes. You need both, in any order |
| **Practice ground** | [The LPIC-1 course in bashOS](https://bash-365.github.io/bashos/lpic-1/): notes, four practice machines, 41 self-checking labs, mock exams. Free and open source |
| **Portfolio artifact** | Your own runbook: how you look over a Linux machine you have never seen |

## 🎯 Quest Objectives

By the end of this campaign you will have:

- [ ] **Followed a machine through its boot**, and found the service that failed
- [ ] **Managed software and disks** on Debian, Rocky Linux and openSUSE
- [ ] **Answered questions with pipelines**, and caught the answers that lie
- [ ] **Repaired a filesystem**, and written an `/etc/fstab` that does not stop the boot
- [ ] **Written scripts** that strangers can trust
- [ ] **Kept accounts, schedules, clocks, logs and mail** in order
- [ ] **Traced a network fault** from the cable to the name
- [ ] **Audited and hardened a host**, down to the second root account
- [ ] **Beaten the Paper Paladin twice**, and written the runbook that proves it

## 🗺️ Quest Prerequisites

- **A terminal you are not afraid of.** [Terminal Fundamentals](/quests/0000/terminal-fundamentals/) and [Linux Fundamentals](/quests/0000/linux-fundamentals/) are the right warm-up.
- **A Linux machine** with [Podman](https://podman.io), Bash and Python 3.11 or newer. You need no root rights on it. About 4 GB of disk, and 1.5 GB of memory while the virtual machine runs.
- **Patience with being wrong.** Every lab tells you what is missing, never which command to type.

> 🛡️ **You cannot break your own fortress from here.** The labs run in throwaway containers and one virtual machine. No port is open to your network, and `./lab reset debian` gives you a new machine in seconds.

## 🏕️ Raise the Practice Ground

```bash
git clone https://github.com/bash-365/bashos.git
cd bashos/lpic-1
./lab list            # all 41 labs
./lab start 102.3     # a first one: a program that cannot find its library
./lab shell           # step inside
./lab check           # call the examiner
```

![./lab start 109.3 prints a task with four numbered jobs, and ./lab check answers with six red lines that say missing](/assets/images/quests/1011/paladins-oath/01-the-examiner.webp)

*Figure 1. A lab, and its examiner, before any work is done. Your ten chapters are the way from red to green.*

The first start builds the machine, which takes a few minutes. `./lab check` answers in two words, *ok* and *missing*, and it accepts every right way to get there. On a machine that has bashOS, `bashos lpic-1 start 102.3` works from any directory.

### 🖥️ Dress Your Terminal (optional)

The pictures in this campaign show [CHUI](https://bash-365.github.io/bashos/chui/), the terminal environment that comes with bashOS for macOS. Zellij names the machine you are on in its green tab, a command turns green when it exists, text in quotes is yellow, and the arrow after a failed command is red. You will read faster, and mistype less. From the root of the repository:

```bash
bin/bashos chui install --dry-run   # shows every change first
bin/bashos chui install
```

CHUI dresses your own terminal, and the practice machines keep their plain Bash. For the pictures we gave the machines CHUI's shell too. On Linux, any terminal with 256 colors will do: `./lab check` prints *ok* in green and *missing* in red by itself.

## 🧭 The Shape of the Campaign

```mermaid
flowchart TB
    subgraph T1["⚔️ The First Trial (exam 101)"]
        C1[🕯️ I · First Light<br/>boot] --> C2[📦 II · Stocked Keep<br/>packages]
        C2 --> C3[🌊 III · River of Text<br/>commands]
        C3 --> C4[🗝️ IV · Vault Foundations<br/>filesystems]
        C4 --> B1([📜 Paper Paladin<br/>First Gate])
    end
    subgraph T2["🛡️ The Second Trial (exam 102)"]
        C5[🖋️ V · Written Ritual<br/>scripts] --> C6[🪞 VI · Looking Glass<br/>desktops]
        C6 --> C7[📜 VII · Keeper's Roster<br/>users + schedules]
        C7 --> C8[🕰️ VIII · Daemons' Watch<br/>services]
        C8 --> C9[🏹 IX · Roads Between<br/>networking]
        C9 --> C10[👑 X · Last Watch<br/>security]
        C10 --> B2([📜 Paper Paladin<br/>Second Gate])
    end
    B1 --> C5
```

Every chapter has the same rhythm: read the notes, do the lab from the manual pages, check, and only then look at `./lab solution`. It explains why, not only how.

## 📖 The Chapters

The number in brackets is how many of an exam's 60 questions belong to the topic. Spend your hours where the weight is.

| # | Chapter | Level | Difficulty | XP | LPIC-1 topic (questions) | Study |
|---|---|---|---|---|---|---|
| I | [The First Light](/quests/0010/paladins-oath-01-the-first-light/) | 0010 | 🟡 Medium | 40 | 101 System Architecture (8) | [notes](https://bash-365.github.io/bashos/lpic-1/101-system-architecture/) |
| II | [The Stocked Keep](/quests/0010/paladins-oath-02-the-stocked-keep/) | 0010 | 🟡 Medium | 50 | 102 Installation and Packages (12) | [notes](https://bash-365.github.io/bashos/lpic-1/102-installation-and-packages/) |
| III | [The River of Text](/quests/0011/paladins-oath-03-the-river-of-text/) | 0011 | 🔴 Hard | 80 | 103 GNU and Unix Commands (26) | [notes](https://bash-365.github.io/bashos/lpic-1/103-gnu-and-unix-commands/) |
| IV | [The Vault Foundations](/quests/0011/paladins-oath-04-the-vault-foundations/) | 0011 | 🔴 Hard | 120 | 104 Devices and Filesystems (14) | [notes](https://bash-365.github.io/bashos/lpic-1/104-devices-and-filesystems/) |
| V | [The Written Ritual](/quests/0100/paladins-oath-05-the-written-ritual/) | 0100 | 🟡 Medium | 50 | 105 Shells and Scripting (8) | [notes](https://bash-365.github.io/bashos/lpic-1/105-shells-and-scripting/) |
| VI | [The Looking Glass](/quests/0100/paladins-oath-06-the-looking-glass/) | 0100 | 🟢 Easy | 40 | 106 User Interfaces and Desktops (4) | [notes](https://bash-365.github.io/bashos/lpic-1/106-user-interfaces-and-desktops/) |
| VII | [The Keeper's Roster](/quests/0101/paladins-oath-07-the-keepers-roster/) | 0101 | 🟡 Medium | 70 | 107 Administrative Tasks (12) | [notes](https://bash-365.github.io/bashos/lpic-1/107-administrative-tasks/) |
| VIII | [The Daemons' Watch](/quests/0110/paladins-oath-08-the-daemons-watch/) | 0110 | 🟡 Medium | 80 | 108 Essential Services (12) | [notes](https://bash-365.github.io/bashos/lpic-1/108-essential-services/) |
| IX | [The Roads Between](/quests/1000/paladins-oath-09-the-roads-between/) | 1000 | 🔴 Hard | 100 | 109 Networking (14) | [notes](https://bash-365.github.io/bashos/lpic-1/109-networking-fundamentals/) |
| X | [The Last Watch](/quests/1011/paladins-oath-10-the-last-watch/) | 1011 | ⚔️ Epic | 200 | 110 Security (10) | [notes](https://bash-365.github.io/bashos/lpic-1/110-security/) |

*The chapters give 830 XP together, and the campaign itself 300 more. They sit at different levels by design: the level number shows progression, so a chapter's topic will not always match the theme of its level hub.*

## 🧭 The Same Road, Told Three Ways

One subject, four voices. Use the one that gets you moving today:

| Topic | 📖 Study and 🧪 experiment (bashOS) | ⚔️ Quest (here) | 💼 Apply (bash-365.com) | 🃏 Laugh (lifehacker.dev) |
|---|---|---|---|---|
| 101 | [System Architecture](https://bash-365.github.io/bashos/lpic-1/101-system-architecture/) | [Chapter I](/quests/0010/paladins-oath-01-the-first-light/) | [Servers you can rebuild on purpose](https://www.bash-365.com/tools/business/servers-you-can-rebuild/) | [The exam commands that have left your server](https://lifehacker.dev/hacks/linux-exam-commands-that-left-your-server/) |
| 102 | [Installation and Packages](https://bash-365.github.io/bashos/lpic-1/102-installation-and-packages/) | [Chapter II](/quests/0010/paladins-oath-02-the-stocked-keep/) | [Servers you can rebuild on purpose](https://www.bash-365.com/tools/business/servers-you-can-rebuild/) | [The exam commands that have left your server](https://lifehacker.dev/hacks/linux-exam-commands-that-left-your-server/) |
| 103 | [GNU and Unix Commands](https://bash-365.github.io/bashos/lpic-1/103-gnu-and-unix-commands/) | [Chapter III](/quests/0011/paladins-oath-03-the-river-of-text/) | [Scripts your auditor can read](https://www.bash-365.com/tools/business/scripts-your-auditor-can-read/) | [Why `uniq` lies until you sort](https://lifehacker.dev/hacks/sort-uniq-count-tally/) |
| 104 | [Devices and Filesystems](https://bash-365.github.io/bashos/lpic-1/104-devices-and-filesystems/) | [Chapter IV](/quests/0011/paladins-oath-04-the-vault-foundations/) | [Servers you can rebuild on purpose](https://www.bash-365.com/tools/business/servers-you-can-rebuild/) | [The one-line typo that stops a server from booting](https://lifehacker.dev/hacks/fstab-typo-nofail-findmnt-verify/) |
| 105 | [Shells and Scripting](https://bash-365.github.io/bashos/lpic-1/105-shells-and-scripting/) | [Chapter V](/quests/0100/paladins-oath-05-the-written-ritual/) | [Scripts your auditor can read](https://www.bash-365.com/tools/business/scripts-your-auditor-can-read/) | [Making Bash fail loudly](https://lifehacker.dev/hacks/bash-strict-mode-fail-loudly/) |
| 106 | [User Interfaces and Desktops](https://bash-365.github.io/bashos/lpic-1/106-user-interfaces-and-desktops/) | [Chapter VI](/quests/0100/paladins-oath-06-the-looking-glass/) | [Accounts, schedules and logs as controls](https://www.bash-365.com/tools/business/accounts-schedules-and-logs/) | [An honest review of this practice ground, the monitor-less monitor lab included](https://lifehacker.dev/tools/bashos-lpic-1-honest-review/) |
| 107 | [Administrative Tasks](https://bash-365.github.io/bashos/lpic-1/107-administrative-tasks/) | [Chapter VII](/quests/0101/paladins-oath-07-the-keepers-roster/) | [Accounts, schedules and logs as controls](https://www.bash-365.com/tools/business/accounts-schedules-and-logs/) | [The umask that locked its owner out of cron](https://lifehacker.dev/hacks/umask-follows-you-through-sudo/) |
| 108 | [Essential Services](https://bash-365.github.io/bashos/lpic-1/108-essential-services/) | [Chapter VIII](/quests/0110/paladins-oath-08-the-daemons-watch/) | [Accounts, schedules and logs as controls](https://www.bash-365.com/tools/business/accounts-schedules-and-logs/) | [The exam commands that have left your server](https://lifehacker.dev/hacks/linux-exam-commands-that-left-your-server/) |
| 109 | [Networking](https://bash-365.github.io/bashos/lpic-1/109-networking-fundamentals/) | [Chapter IX](/quests/1000/paladins-oath-09-the-roads-between/) | [Network and host checks you can repeat](https://www.bash-365.com/tools/business/network-and-host-checks/) | [The exam commands that have left your server](https://lifehacker.dev/hacks/linux-exam-commands-that-left-your-server/) |
| 110 | [Security](https://bash-365.github.io/bashos/lpic-1/110-security/) | [Chapter X](/quests/1011/paladins-oath-10-the-last-watch/) | [Network and host checks you can repeat](https://www.bash-365.com/tools/business/network-and-host-checks/) | [The second account that is root](https://lifehacker.dev/hacks/find-every-uid-0-account/) |

- **bashOS** is the source: [notes, labs and mock exams](https://bash-365.github.io/bashos/lpic-1/), and [every lab on one page](https://bash-365.github.io/bashos/lpic-1/labs/).
- **bash-365.com** asks what the skill is worth to a company, starting with [What LPIC-1 proves, and what it does not](https://www.bash-365.com/tools/business/what-lpic-1-proves/).
- **lifehacker.dev** runs everything for real and then makes fun of it. Start with the robot that [scored 120 of 120 shortly after breaking the lab](https://lifehacker.dev/posts/2026/12/25/perfect-score-broken-lab/).

## 🐉 The Boss Gates

Both gates are held by the same knight. **The Paper Paladin** has flawless armor, knows every answer in the book, and has never opened a shell. In the mortal world we call it a certificate without practice, and it is the one enemy this campaign could turn you into.

**The First Gate (Chapter IV)** asks for the word, `./lab exam 101`, and for the deed: three labs again on fresh machines, without notes.

**The Second Gate (Chapter X)** asks for `./lab exam 102`, for an audit of a machine from the manual pages alone, and for a runbook in your own words.

A word about numbers: LPI reports scores from 200 to 800, and 500 passes. It does not publish how many right answers that takes. Our gates ask for 48 of 60, which is a margin we chose, not a prediction. The questions in the course are written for it, and are not questions from the real exam.

## 🤖 Familiars and Oracles

An AI familiar can be a fine sparring partner here, if you keep it in its place:

- **Let it quiz you, not solve for you.** The lab knows whether the machine is right. The Oracle only knows what right usually looks like.
- **Paste the error, then predict the answer** before you read it.
- **Never let it type into a machine you cannot reset.** In the practice ground, you can.

## 🔍 Quest Network

```mermaid
graph LR
    Term[Terminal Fundamentals] --> Hub[👑 The Paladin's Oath]
    Lin[Linux Fundamentals] --> Hub
    Bash[Bash Incantations] --> Hub
    Hub --> C1[I First Light]
    C1 --> C2[II Stocked Keep]
    C2 --> C3[III River of Text]
    C3 --> C4[IV Vault Foundations]
    C4 --> C5[V Written Ritual]
    C5 --> C6[VI Looking Glass]
    C6 --> C7[VII Keeper's Roster]
    C7 --> C8[VIII Daemons' Watch]
    C8 --> C9[IX Roads Between]
    C9 --> C10[X Last Watch]
```

## 🎁 Rewards & Progression

- 👑 **Oathsworn Paladin** — finished all ten chapters and passed both gates
- 📜 **Breaker of Paper** — beat the Paper Paladin with the word and the deed
- ⚡ **Skills unlocked:** Linux administration on three distributions, fault-finding from evidence, shell scripting, networking, host hardening

The certificate is valid for five years. The habit of looking before you touch lasts longer.

## 🔮 Next Adventures

- 🕯️ **Begin the campaign:** [Chapter I — The First Light](/quests/0010/paladins-oath-01-the-first-light/)
- 📡 **Use it in anger:** [The Silent Network](/quests/codex/silent-network/) is one real machine, and one long night of evidence
- ☁️ **Take it to the Heavens:** [The Sky Citadel](/quests/codex/sky-citadel/)

## 📚 Resource Codex

- [The LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) and its [source](https://github.com/bash-365/bashos/tree/main/lpic-1) — found a mistake in a lab? Mend it there
- [LPI: LPIC-1 overview](https://www.lpi.org/our-certifications/lpic-1-overview/) — registration, prices and languages
- [LPIC-1 objectives, version 5.0](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — the official list. Check it before you book
- [LPI Learning Materials](https://learning.lpi.org/en/) — LPI's own free lessons
- [man7.org](https://man7.org/linux/man-pages/) — the manual pages, in a browser

*An independent campaign. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses it.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**First chapter:** [[The First Light: Follow a Linux Machine Through Its Boot]] **Final chapter:** [[The Last Watch: Audit, Harden and Swear the Oath]] **Codex:** [[Codex Glossary: Fantasy Terms to IT Reality]] **Level hub:** [[Level 1011 - Feature Development]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[Terminal Fundamentals: Command Line Navigation Quest]] · [[Linux Fundamentals: Enter the Penguin's Domain]] · [[Bash Incantations: Level 0010 Scripting Quest]] **Unlocks:** [[The First Light: Follow a Linux Machine Through Its Boot]] · [[The Stocked Keep: Packages, Libraries, LVM and GRUB]] · [[The River of Text: Pipelines, Patterns and Processes]] · [[The Vault Foundations: Disks, fstab and Permissions]] · [[The Written Ritual: Shell Environment and Scripts]] · [[The Looking Glass: X11, Desktops and Accessibility]] · [[The Keeper's Roster: Users, Schedules and Locales]] · [[The Daemons' Watch: Time, Logs, Mail and Printing]] · [[The Roads Between: Linux Networking Layer by Layer]] · [[The Last Watch: Audit, Harden and Swear the Oath]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
