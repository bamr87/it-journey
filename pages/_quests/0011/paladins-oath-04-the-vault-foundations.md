---
title: 'The Vault Foundations: Disks, fstab and Permissions'
description: 'Partition disks, repair a filesystem from a backup superblock, write a safe fstab and share a directory with a team: LPIC-1 topic 104, then the exam 101 gate.'
excerpt: 'A smashed superblock, a tablet that stops the boot, and the First Gate.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '0011'
difficulty: 🔴 Hard
estimated_time: 5-8 hours
primary_technology: linux
quest_type: main_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: 'The First Trial: Exam 101'
skill_focus:
- infrastructure
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/0011/paladins-oath-04-the-vault-foundations/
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
- system-administration
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - lpic-1
  - linux
  - exam-101
  secondary:
  - topic-104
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
  - /quests/0011/paladins-oath-03-the-river-of-text/
  unlocks_quests:
  - /quests/0100/paladins-oath-05-the-written-ritual/
rewards:
  badges:
  - '🗝️ Vault Mason — repaired a filesystem and passed the First Gate'
  skills_unlocked:
  - '🧱 Partitions and filesystems'
  - '🔐 Permissions, SGID and the sticky bit'
  progression_points: 120
validation_criteria:
  completion_requirements:
  - 'Labs 104.1 to 104.7 pass, and `./lab exam 101` gives at least 48 of 60'
  skill_demonstrations:
  - 'Can solve the labs of topic 104 again on a fresh machine, without the solution'
environment:
  os:
  - linux
  shell:
  - bash
---
*Beneath every castle lie the vaults, and beneath the vaults, stone tablets that say what is kept where. One wrong word on the tablet named `/etc/fstab`, and the castle will not open its gates at dawn. In this chapter you raise a vault whose first tablet was smashed, carve new ones that will not fail, and decide who may enter. At the end the first of two gates stands before you, and someone in shining armor is waiting there.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Partition two disks** with both kinds of partition table, and put five kinds of content on them
- [ ] **Repair an ext4 filesystem** from a backup superblock
- [ ] **Write `/etc/fstab` entries** by UUID and label, and check them *before* you reboot
- [ ] **Build a shared directory** where a team can work and nobody can delete a colleague's file
- [ ] **Stand at the First Gate** and face the Paper Paladin

## 🗺️ Quest Prerequisites

- **The practice ground** — the [LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) in the bashOS repository: `git clone https://github.com/bash-365/bashos.git && cd bashos/lpic-1`. Every `./lab` command below runs from there
- **Your fortress** — a Linux machine with Podman, Bash and Python 3.11 or newer. The practice machines are throwaway: `./lab reset debian` gives you a fresh one. Never practise on a machine that others depend on
- **[Chapters I to III](/quests/codex/paladins-oath/)** — the First Gate tests all of them

## 🧙‍♂️ Chapter 1: The Smashed Tablet

### ⚔️ Skills You'll Forge

- Staying calm when a disk will not mount
- Finding the copies a filesystem keeps of itself

```bash
./lab start 104.2
./lab shell
sudo mount /dev/vdb /mnt
sudo mke2fs -n -b 4096 /dev/vdb
```

**Checkpoint.** The mount fails, and the second command shows where the copies lie. The `-n` is what keeps it harmless: it prints what *would* be done, and writes nothing. Without `-n`, that command destroys the very thing you came to save.

```text
mount: /mnt: wrong fs type, bad option, bad superblock on /dev/vdb, missing codepage or helper program, or other error.
```

```text
Superblock backups stored on blocks:
	32768, 98304, 163840, 229376, 294912
```

An ext4 filesystem keeps its most important tablet in several places. Hand `e2fsck` the first copy, and it rebuilds the rest. Work through the lab, and before that build your own vaults in 104.1:

```bash
./lab start 104.1
```

```text
$ ./lab check
  ok       the filesystem on /dev/vdb is clean
  ok       survivor.txt is in your home directory
  ok       /dev/vdc has the label archive
  ok       /dev/vdc is checked every 30 mounts
  ok       /dev/vdc reserves 1 %
  ok       largest is right
  ok       inodes is right

Passed: Check, repair and tune filesystems
```

## 🧙‍♂️ Chapter 2: The Tablet That Stops the Dawn

### ⚔️ Skills You'll Forge

- Naming a disk by what it *is*, not where it happened to be plugged in
- Testing a boot-time change without a boot

```bash
./lab start 104.3
./lab shell
```

Device names such as `/dev/sdb` depend on the order in which the kernel met the disks. A UUID belongs to the filesystem and travels with it. Write your entries with `UUID=` and `LABEL=`, and then, before you trust them:

```bash
sudo findmnt --verify
sudo mount -a
```

We carved a wrong UUID on purpose, to show you what the check says:

```text
/srv/projects
   [E] unreachable on boot required source: UUID=00000000-dead-beef-0000-000000000000

0 parse errors, 1 error, 1 warning
```

Then we rebooted anyway. The machine waited 90 seconds for a disk that does not exist, and stopped in emergency mode. The [full story of that morning](https://lifehacker.dev/hacks/fstab-typo-nofail-findmnt-verify/), with the way back in, is told by our jester cousins at lifehacker.dev.

![VM console: a red TIME mark for a device that never appeared, three yellow DEPEND marks for what needed it, and at the end You are in emergency mode with a prompt for the root password](/assets/images/quests/0011/paladins-oath-04-the-vault-foundations/01-the-dawn-that-stopped.webp)

*Figure 1. Chapter 2 checkpoint: where one wrong UUID leads. Red is the disk that never came, yellow is everything that waited for it. (Kernel messages are turned down here with `loglevel=3 audit=0`.)*

**Checkpoint.**

```text
$ ./lab check
  ok       /srv/projects is /dev/vdb, by UUID
  ok       it is mounted, without SUID
  ok       /srv/archive is /dev/vdc, by label
  ok       it is mounted read-only
  ok       both are mounted at boot
  ok       the stick is not mounted at boot
  ok       student can mount and unmount the stick
  ok       fstab has no errors

Passed: Mount filesystems at boot and by hand
```

## 🧙‍♂️ Chapter 3: Who May Enter

### ⚔️ Skills You'll Forge

- Reading and setting the three special bits
- Finding files by name, by link and by place

```bash
./lab start 104.5     # permissions
./lab start 104.6     # hard and symbolic links
./lab start 104.7     # finding files, and where they belong
```

In 104.5, `anna` and `ben` share a directory. Three demands meet in one mode: the group may write, new files belong to the group (SGID), and only owners may delete (the sticky bit). When it is right, it looks like this, and it behaves like this:

```text
$ ls -ld /srv/team
drwxrws--T 2 root dev 4096 Dec 26 05:45 /srv/team
$ sudo -u anna touch /srv/team/report; sudo -u ben rm -f /srv/team/report
rm: cannot remove '/srv/team/report': Operation not permitted
```

**Checkpoint.**

```text
$ ./lab check
  ok       anna can create a file in /srv/team
  ok       it belongs to the group dev
  ok       ben cannot delete it
  ok       other users cannot look inside
  ok       plan.txt belongs to anna and dev
  ok       plan.txt has the right mode
  ok       show-id has the SUID bit
  ok       new files of student get 640
  ok       new directories of student get 750

Passed: Share a directory with a team
```

> ⚠️ **A curse that travels.** This lab asks for a stricter `umask` in `~/.profile`. It is right, and it follows you: `sudo` carries it along, so files you later create in `/etc` can become unreadable to the programs that need them. You will meet it again in [Chapter VII](/quests/0101/paladins-oath-07-the-keepers-roster/).

## 🐉 The First Gate: The Paper Paladin

At the gate stands a knight in flawless armor. They know every answer in the book, and have never opened a shell. The Paper Paladin is not your enemy because they are ignorant. They are your enemy because, on the day of the exam, you could become them and pass.

To get past, you need both hands:

- [ ] **The word:** `./lab exam 101` — 60 questions, 90 minutes, and at least 48 right. LPI does not publish a percentage, so we ask for a margin
- [ ] **The deed:** three labs from Chapters I to IV that you pass again after `./lab reset`, without notes and without `./lab solution`
- [ ] **The proof:** one page in your grimoire about a check that failed, and what you had believed before it did

For the record, a golem has already faced this gate. It scored [60 of 60, and had broken the lab a quarter of an hour before](https://lifehacker.dev/posts/2026/12/25/perfect-score-broken-lab/).

## 🎮 Mastery Challenges

**🔴 Break the dawn, on purpose.** On the practice VM only: save `/etc/fstab`, add a wrong UUID, and reboot with `./lab console` open. Get back in with root's password, restore the file and boot again.

**Success Criteria:**

- [ ] You recovered the machine from its console, without `./lab reset`
- [ ] The Paper Paladin stepped aside

## 🏆 Quest Rewards & Achievements

- 🗝️ Vault Mason — repaired a filesystem and passed the First Gate
- 🏆 **120 XP** toward the campaign

## 🗺️ Next Steps in Your Journey

- ➡️ **Next chapter:** [Chapter V — The Written Ritual](/quests/0100/paladins-oath-05-the-written-ritual/)
- ⬅️ **Previous chapter:** [Chapter III — The River of Text](/quests/0011/paladins-oath-03-the-river-of-text/)
- 👑 **Campaign hub:** [The Paladin's Oath](/quests/codex/paladins-oath/)

## 🧭 The Same Road, Told Three Ways

This chapter is the story. The same topic exists in three other forms, and each is good at something the others are not:

- 📖 **Study:** [the course notes for topic 104](https://bash-365.github.io/bashos/lpic-1/104-devices-and-filesystems/) list every command, file and term LPI names, with no dragons
- 💼 **Apply:** [Servers you can rebuild on purpose](https://www.bash-365.com/tools/business/servers-you-can-rebuild/) is what this topic is worth to a business, for the person who has to pay for it
- 🃏 **Laugh, then learn:** lifehacker.dev on [the one-line typo that stops a server from booting](https://lifehacker.dev/hacks/fstab-typo-nofail-findmnt-verify/)

## 📚 Resources

- [Course notes: topic 104](https://bash-365.github.io/bashos/lpic-1/104-devices-and-filesystems/) and [all labs](https://bash-365.github.io/bashos/lpic-1/labs/) — the practice ground's own pages
- [LPIC-1 objectives](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — LPI's official list, version 5.0
- [fstab(5)](https://man7.org/linux/man-pages/man5/fstab.5.html) and [findmnt(8)](https://man7.org/linux/man-pages/man8/findmnt.8.html) — the tablet, and the one who proofreads it
- [e2fsck(8)](https://man7.org/linux/man-pages/man8/e2fsck.8.html) — repairing ext4
- [Filesystem Hierarchy Standard](https://refspecs.linuxfoundation.org/fhs.shtml) — where everything belongs

## 🤝 Quest Completion Checklist

- [ ] Labs 104.1 to 104.7 pass, and `./lab exam 101` gives at least 48 of 60
- [ ] `./lab quiz 104` no longer surprises you
- [ ] Your grimoire has one thing this chapter showed you that you had believed the other way round

*Lab output and pictures in this chapter were recorded on 25 December 2026 (26 December in UTC) from the course's own machines: Debian 13, Rocky Linux 10 and openSUSE Leap 16. The pictures show [CHUI](https://bash-365.github.io/bashos/chui/), bashOS's terminal environment, whose highlighting makes them easier to read. `./lab shell` gives you plain Bash, and the commands are the same. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses this quest.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Previous:** [[The River of Text: Pipelines, Patterns and Processes]] **Next:** [[The Written Ritual: Shell Environment and Scripts]] **Level hub:** [[Level 0011 - Development Tools & AI Integration]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The River of Text: Pipelines, Patterns and Processes]] **Unlocks:** [[The Written Ritual: Shell Environment and Scripts]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
