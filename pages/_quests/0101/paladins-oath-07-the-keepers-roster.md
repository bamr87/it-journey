---
title: 'The Keeper''s Roster: Users, Schedules and Locales'
description: 'Manage accounts through their whole life, schedule jobs with cron, at and systemd, and trace a permission error two labs back: LPIC-1 topic 107, in labs.'
excerpt: 'The file names you as allowed, and you are refused. Find out why.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '0101'
difficulty: 🟡 Medium
estimated_time: 3-5 hours
primary_technology: linux
quest_type: main_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: 'The Second Trial: Exam 102'
skill_focus:
- infrastructure
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/0101/paladins-oath-07-the-keepers-roster/
fmContentType: quest
layout: quest
draft: false
comments: true
categories:
- Quests
- Linux
- Certification
tags:
- '0101'
- linux
- lpic-1
- certification
- system-administration
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - lpic-1
  - linux
  - exam-102
  secondary:
  - topic-107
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
  - /quests/0100/paladins-oath-06-the-looking-glass/
  unlocks_quests:
  - /quests/0110/paladins-oath-08-the-daemons-watch/
rewards:
  badges:
  - '📜 Keeper of the Roster — traced a curse that traveled through sudo'
  skills_unlocked:
  - '📜 Account management'
  - '🔔 cron, at and systemd timers'
  progression_points: 70
validation_criteria:
  completion_requirements:
  - 'Labs 107.1, 107.2 and 107.3 pass'
  skill_demonstrations:
  - 'Can solve the labs of topic 107 again on a fresh machine, without the solution'
environment:
  os:
  - linux
  shell:
  - bash
---
*Every castle has a roster: who lives here, who has left, whose key should have been taken back a year ago. And every castle has a bell that rings at hours when nobody is awake to hear it. The keeper of the roster is not the most admired knight. They are only the one who is asked first when something goes missing.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Create, change, lock and remove accounts**, each with the right tool
- [ ] **Set an expiry** for a password, and for an account, and say how they differ
- [ ] **Schedule a job three ways**: cron, `at` and a systemd timer
- [ ] **Say who may use cron**, and find out why someone cannot
- [ ] **Change a time zone or a language** for one command, without touching the system

## 🗺️ Quest Prerequisites

- **The practice ground** — the [LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) in the bashOS repository: `git clone https://github.com/bash-365/bashos.git && cd bashos/lpic-1`. Every `./lab` command below runs from there
- **Your fortress** — a Linux machine with Podman, Bash and Python 3.11 or newer. The practice machines are throwaway: `./lab reset debian` gives you a fresh one. Never practise on a machine that others depend on
- **[Chapter V](/quests/0100/paladins-oath-05-the-written-ritual/)** — scripts worth scheduling

## 🧙‍♂️ Chapter 1: Arrivals and Departures

### ⚔️ Skills You'll Forge

- Reading an account's state in one line
- Choosing between locking, expiring and deleting

```bash
./lab start 107.1
./lab shell
```

Eight tasks: a group, a person, a rule for her password, a system account, a lock, an expiry, a new name and a removal. Three verbs look alike, and are not:

| You want | Command | What stays |
|---|---|---|
| No login with this password | `passwd -l leo` | The account, its files, and **its SSH keys, which still work** |
| No login at all after a date | `chage -E 2030-01-31 temp` | The account and its files |
| Gone | `userdel -r gone` | Files outside the home directory, now owned by a bare number |

**Checkpoint.** Ask the roster:

```text
$ sudo chage -l maria
Last password change					: Dec 26, 2026
Password expires					: Feb 24, 2027
Maximum number of days between password change		: 60
Number of days of warning before password expires	: 10
$ id maria
uid=3001(maria) gid=3001(maria) groups=3001(maria),3000(ops)
$ sudo passwd -S leo
leo L 2026-12-26 0 99999 7 -1
```

The `L` is the lock.

```text
$ ./lab check
  ok       the group ops has the GID 3000
  ok       maria has the UID 3001
  ok       her full name is Maria Silva
  ok       she has Bash and a home directory
  ok       ops is an additional group of hers
  ok       her password lasts 60 days, with 10 days of warning
  ok       backupbot is a system account
  ok       nobody can log in to it
  ok       the password of leo is locked, not removed
  ok       temp expires on 31 January 2030
  ok       oldteam is now newteam, with its members
  ok       gone is gone, with the home directory

Passed: Manage users and groups
```

## 🧙‍♂️ Chapter 2: The Midnight Bell

### ⚔️ Skills You'll Forge

- Choosing the scheduler that fits
- Reading a crontab line without counting on your fingers

```bash
./lab start 107.2
```

| Scheduler | Best for | If the machine was off |
|---|---|---|
| cron | Every weekday at 06:30 | The run is lost (anacron can catch up on daily jobs) |
| `at` | Once, tomorrow at noon | It runs when the machine is back |
| systemd timer | Anything that needs a log, dependencies or a catch-up | `Persistent=true` runs it after the boot |

A line in `/etc/cron.d/` has one more field than your own crontab: the user. Forget it, and cron takes the first word of your command for a name.

**Checkpoint.** Ask the timer when it rings next:

```text
$ systemctl list-timers heartbeat.timer
NEXT                        LEFT LAST PASSED UNIT            ACTIVATES
Sun 2026-12-27 03:00:00 UTC  21h -         - heartbeat.timer heartbeat.service
```

```text
$ ./lab check
  ok       the crontab of student is right
  ok       /etc/cron.d/cleanup is right
  ok       one at job is waiting, for student
  ok       it runs at noon tomorrow
  ok       it creates the file
  ok       student may use cron
  ok       guest1 may not
  ok       heartbeat.timer runs daily at 03:00
  ok       it makes up for a missed run
  ok       it is active now and at boot
  ok       heartbeat.service runs the program

Passed: Schedule jobs with cron, at and systemd
```

## 🧙‍♂️ Chapter 3: The Curse That Travels

### ⚔️ Skills You'll Forge

- Finding a cause that lies two labs back

This one happened to us while we tested the campaign. We had solved the permissions lab from [Chapter IV](/quests/0011/paladins-oath-04-the-vault-foundations/), correctly, with `umask 027` in `~/.profile`. Then we skipped ahead to this lab, and named the one user who may use cron:

```text
$ echo student | sudo tee /etc/cron.allow
student
$ crontab -l
/etc/cron.allow: Permission denied
You (student) are not allowed to use this program (crontab)
$ ls -l /etc/cron.allow
-rw-r----- 1 root root 8 Dec 26 06:20 /etc/cron.allow
```

The file names `student`, and `student` is refused. The umask had traveled through `sudo`, so the new file was closed to everyone but root, and `crontab` could not read its own guest list. The content was right. The *mode* was wrong.

```bash
sudo chmod 644 /etc/cron.allow
```

Say what a file's mode must be when you create it for others: `sudo install -m 644 SOURCE TARGET` does both at once.

**Checkpoint.** `crontab -l` as `student` answers `no crontab for student`, which is permission granted. Then finish the topic with `./lab start 107.3`, on languages and time zones.

![Terminal on the debian machine: with umask 027, cron.allow is written for student, crontab answers Permission denied, ls shows the mode rw-r-----, and after chmod 644 crontab answers no crontab for student](/assets/images/quests/0101/paladins-oath-07-the-keepers-roster/01-the-curse-and-the-cure.webp)

*Figure 1. Chapter 3 checkpoint: the curse and the cure in one sitting. The content of the file never changed.*

## 🎮 Mastery Challenges

**🟡 The one-command traveler.** Print the current time in Tokyo and in Lisbon without changing a setting. The key is `TZ`.

**🔴 The ghost of a number.** On the practice machine, let a user own a file in `/srv`, delete the user, and create another. Look at who owns the file now, and explain why.

**Success Criteria:**

- [ ] You can lock an account *and* explain what the lock does not stop
- [ ] You check the mode of a file in `/etc` after you create it

## 🏆 Quest Rewards & Achievements

- 📜 Keeper of the Roster — traced a curse that traveled through sudo
- 🏆 **70 XP** toward the campaign

## 🗺️ Next Steps in Your Journey

- ➡️ **Next chapter:** [Chapter VIII — The Daemons' Watch](/quests/0110/paladins-oath-08-the-daemons-watch/)
- ⬅️ **Previous chapter:** [Chapter VI — The Looking Glass](/quests/0100/paladins-oath-06-the-looking-glass/)
- 👑 **Campaign hub:** [The Paladin's Oath](/quests/codex/paladins-oath/)

## 🧭 The Same Road, Told Three Ways

This chapter is the story. The same topic exists in three other forms, and each is good at something the others are not:

- 📖 **Study:** [the course notes for topic 107](https://bash-365.github.io/bashos/lpic-1/107-administrative-tasks/) list every command, file and term LPI names, with no dragons
- 💼 **Apply:** [Accounts, schedules and logs as controls](https://www.bash-365.com/tools/business/accounts-schedules-and-logs/) is what this topic is worth to a business, for the person who has to pay for it
- 🃏 **Laugh, then learn:** lifehacker.dev on [the umask that locked its owner out of cron](https://lifehacker.dev/hacks/umask-follows-you-through-sudo/)

## 📚 Resources

- [Course notes: topic 107](https://bash-365.github.io/bashos/lpic-1/107-administrative-tasks/) and [all labs](https://bash-365.github.io/bashos/lpic-1/labs/) — the practice ground's own pages
- [LPIC-1 objectives](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — LPI's official list, version 5.0
- [chage(1)](https://man7.org/linux/man-pages/man1/chage.1.html) — password and account ages
- [crontab(5)](https://man7.org/linux/man-pages/man5/crontab.5.html) — the five fields, exactly
- [systemd.timer(5)](https://man7.org/linux/man-pages/man5/systemd.timer.5.html) — `OnCalendar=` and `Persistent=`

## 🤝 Quest Completion Checklist

- [ ] Labs 107.1, 107.2 and 107.3 pass
- [ ] `./lab quiz 107` no longer surprises you
- [ ] Your grimoire has one thing this chapter showed you that you had believed the other way round

*Lab output and pictures in this chapter were recorded on 25 December 2026 (26 December in UTC) from the course's own machines: Debian 13, Rocky Linux 10 and openSUSE Leap 16. The pictures show [CHUI](https://bash-365.github.io/bashos/chui/), bashOS's terminal environment, whose highlighting makes them easier to read. `./lab shell` gives you plain Bash, and the commands are the same. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses this quest.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Previous:** [[The Looking Glass: X11, Desktops and Accessibility]] **Next:** [[The Daemons' Watch: Time, Logs, Mail and Printing]] **Level hub:** [[Level 0101 - Advanced Docker & DevOps]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Looking Glass: X11, Desktops and Accessibility]] **Unlocks:** [[The Daemons' Watch: Time, Logs, Mail and Printing]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
