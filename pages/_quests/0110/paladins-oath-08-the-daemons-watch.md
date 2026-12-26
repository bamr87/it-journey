---
title: 'The Daemons'' Watch: Time, Logs, Mail and Printing'
description: 'Keep a clock right with chrony, route and rotate a log, read a mail queue before emptying it and revive a printer: LPIC-1 topic 108, in labs you can break.'
excerpt: 'Nobody thanks you for a daemon that works. Learn them before one does not.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '0110'
difficulty: 🟡 Medium
estimated_time: 3-5 hours
primary_technology: rsyslog
quest_type: main_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: 'The Second Trial: Exam 102'
skill_focus:
- infrastructure
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/0110/paladins-oath-08-the-daemons-watch/
fmContentType: quest
layout: quest
draft: false
comments: true
categories:
- Quests
- Linux
- Certification
tags:
- '0110'
- linux
- lpic-1
- certification
- rsyslog
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - lpic-1
  - linux
  - exam-102
  secondary:
  - topic-108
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
  - /quests/0101/paladins-oath-07-the-keepers-roster/
  unlocks_quests:
  - /quests/1000/paladins-oath-09-the-roads-between/
rewards:
  badges:
  - '🕰️ Warden of Quiet Spirits — followed one message from the command to the file'
  skills_unlocked:
  - '🕰️ Time synchronization'
  - '📖 Logging and rotation'
  progression_points: 80
validation_criteria:
  completion_requirements:
  - 'Labs 108.1 to 108.4 pass'
  skill_demonstrations:
  - 'Can solve the labs of topic 108 again on a fresh machine, without the solution'
environment:
  os:
  - linux
  shell:
  - bash
---
*Quiet spirits run the castle at night. One keeps the clock. One writes down everything that happens, and burns the oldest pages. One carries letters, and one tends a printing press that nobody has used since spring. You will never be thanked for a daemon that works. You will be woken for one that does not.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Keep a clock right** with chrony, and say why a wrong clock breaks things that look unrelated
- [ ] **Route a log message** to a file of its own, rotate it, and find it again
- [ ] **Keep the journal** across reboots, within a limit
- [ ] **Redirect mail**, and find the letter that is stuck
- [ ] **Bring a stopped printer back**, and cancel one job without the others

## 🗺️ Quest Prerequisites

- **The practice ground** — the [LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) in the bashOS repository: `git clone https://github.com/bash-365/bashos.git && cd bashos/lpic-1`. Every `./lab` command below runs from there
- **Your fortress** — a Linux machine with Podman, Bash and Python 3.11 or newer. The practice machines are throwaway: `./lab reset debian` gives you a fresh one. Never practise on a machine that others depend on
- **[Chapter I](/quests/0010/paladins-oath-01-the-first-light/)** — services and the journal

## 🧙‍♂️ Chapter 1: The Keeper of the Clock

### ⚔️ Skills You'll Forge

- Telling the system clock from the hardware clock

A machine has two clocks. The hardware clock runs while the power is off. The system clock starts from it, and chrony then keeps the system clock right. A clock that is minutes off breaks sign-ins, certificates and the order of your logs, and none of those errors mentions the time.

```bash
./lab start 108.1     # in the vm, which has a hardware clock
```

**Checkpoint.**

```text
$ ./lab check
  ok       chrony uses the pool, with iburst
  ok       it uses no other source
  ok       clients in 10.0.3.0/24 may ask
  ok       chrony runs now and at boot
  ok       the running chrony has the new settings
  ok       the hardware clock is in UTC
  ok       the hardware clock has the right time
  ok       ntp_port is right
  ok       ntpd_config is right

Passed: Keep the clock right with chrony
```

> 🕯️ **Old scrolls:** the exam asks about `ntpd` and `ntpdate`. On the Debian 13 machine, `apt-cache policy` offers no installable `ntp` or `ntpdate` package any more; the family lives on as `ntpsec`, and chrony is what you will usually meet.

## 🧙‍♂️ Chapter 2: The Scribe

### ⚔️ Skills You'll Forge

- Thinking in facility and priority
- Testing a rotation without rotating

```bash
./lab start 108.2
./lab shell
```

Every message carries a **facility** (who speaks) and a **priority** (how loud). A rule such as `local3.*` catches all priorities; `local3.err` catches errors *and everything worse*. Write the rule, restart rsyslog, and speak:

```bash
logger -p local3.info hello
sudo tail -1 /var/log/lab.log
sudo logrotate -d /etc/logrotate.d/lab
```

**Checkpoint.** The scribe heard you, and the rehearsal of the rotation (`-d` changes nothing) reads your rules back to you:

```text
2026-12-26T05:45:07.111813+00:00 debian student: hello
```

```text
rotating pattern: /var/log/lab.log weekly empty log files are rotated, (4 rotations), old logs are removed
```

```text
$ ./lab check
  ok       local3 messages of every priority reach /var/log/lab.log
  ok       other messages do not
  ok       logrotate accepts its configuration
  ok       it rotates the log weekly and keeps 4
  ok       it compresses, and accepts a missing log
  ok       the journal is kept on disk
  ok       it may use 200 MB
  ok       the message is in the journal
  ok       ~/cron.txt has the entries of cron

Passed: Configure rsyslog, logrotate and the journal
```

## 🧙‍♂️ Chapter 3: Letters and the Press

### ⚔️ Skills You'll Forge

- Reading a queue before you empty it

```bash
./lab start 108.3     # mail
./lab start 108.4     # printing
```

A queue is a list of promises not yet kept. Read it before you touch it:

```text
$ mailq
-Queue ID-  --Size-- ----Arrival Time---- -Sender/Recipient-------
72BEF5E3789     417 Sat Dec 26 06:20:00  leo@debian.lpic1.test
                                                    (no route to that network)
                                         support@unreachable.lpic1.test
```

![Terminal on the debian machine: mailq lists one letter from leo to support@unreachable.lpic1.test, held with the reason no route to that network](/assets/images/quests/0110/paladins-oath-08-the-daemons-watch/01-the-stuck-letter.webp)

*Figure 1. Chapter 3 checkpoint: one letter, and the reason it cannot leave.*

The reason stands in brackets: not a bad address, but a road that does not exist. Delete that one letter by its ID. Never the whole queue, unless you wrote every letter in it.

The press works the same way: `lpstat -t` first, then `cancel` for one job. A printer has two separate switches, and the lab turned off both: *enabled* means it prints, *accepting* means it takes new jobs.

**Checkpoint.**

```text
$ ./lab check
  ok       mail for webmaster reaches student
  ok       webmaster is an alias, not a user
  ok       mail for leo reaches student
  ok       leo has a .forward file
  ok       stuck_recipient is right
  ok       the message is no longer in the queue

Passed: Redirect mail and look after the queue
```

## 🎮 Mastery Challenges

**🟡 Interview the scribe.** Find every message of priority warning or worse since yesterday, first with `journalctl`, then in `/var/log`. Do they agree?

**🔴 A bell of your own.** Combine this chapter with the last: a timer that runs a script, which writes one line to the log with its own tag. Prove that it ran while you were not looking.

**Success Criteria:**

- [ ] You can follow one message from `logger` to the file, and explain each hop
- [ ] You can say what happens to the journal at a reboot if `/var/log/journal` does not exist

## 🏆 Quest Rewards & Achievements

- 🕰️ Warden of Quiet Spirits — followed one message from the command to the file
- 🏆 **80 XP** toward the campaign

## 🗺️ Next Steps in Your Journey

- ➡️ **Next chapter:** [Chapter IX — The Roads Between](/quests/1000/paladins-oath-09-the-roads-between/)
- ⬅️ **Previous chapter:** [Chapter VII — The Keeper's Roster](/quests/0101/paladins-oath-07-the-keepers-roster/)
- 👑 **Campaign hub:** [The Paladin's Oath](/quests/codex/paladins-oath/)

## 🧭 The Same Road, Told Three Ways

This chapter is the story. The same topic exists in three other forms, and each is good at something the others are not:

- 📖 **Study:** [the course notes for topic 108](https://bash-365.github.io/bashos/lpic-1/108-essential-services/) list every command, file and term LPI names, with no dragons
- 💼 **Apply:** [Accounts, schedules and logs as controls](https://www.bash-365.com/tools/business/accounts-schedules-and-logs/) is what this topic is worth to a business, for the person who has to pay for it
- 🃏 **Laugh, then learn:** lifehacker.dev on [the exam commands that have left your server](https://lifehacker.dev/hacks/linux-exam-commands-that-left-your-server/)

## 📚 Resources

- [Course notes: topic 108](https://bash-365.github.io/bashos/lpic-1/108-essential-services/) and [all labs](https://bash-365.github.io/bashos/lpic-1/labs/) — the practice ground's own pages
- [LPIC-1 objectives](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — LPI's official list, version 5.0
- [chrony documentation](https://chrony-project.org/documentation.html) — `chronyc` and `chrony.conf`
- [journald.conf(5)](https://man7.org/linux/man-pages/man5/journald.conf.5.html) — `Storage=` and the limits
- [Postfix: postsuper(1)](https://www.postfix.org/postsuper.1.html) — deleting one message

## 🤝 Quest Completion Checklist

- [ ] Labs 108.1 to 108.4 pass
- [ ] `./lab quiz 108` no longer surprises you
- [ ] Your grimoire has one thing this chapter showed you that you had believed the other way round

*Lab output and pictures in this chapter were recorded on 25 December 2026 (26 December in UTC) from the course's own machines: Debian 13, Rocky Linux 10 and openSUSE Leap 16. The pictures show [CHUI](https://bash-365.github.io/bashos/chui/), bashOS's terminal environment, whose highlighting makes them easier to read. `./lab shell` gives you plain Bash, and the commands are the same. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses this quest.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Previous:** [[The Keeper's Roster: Users, Schedules and Locales]] **Next:** [[The Roads Between: Linux Networking Layer by Layer]] **Level hub:** [[Level 0110 (6) - Database Mastery]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Keeper's Roster: Users, Schedules and Locales]] **Unlocks:** [[The Roads Between: Linux Networking Layer by Layer]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
