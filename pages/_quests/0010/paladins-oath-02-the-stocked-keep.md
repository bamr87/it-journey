---
title: 'The Stocked Keep: Packages, Libraries, LVM and GRUB'
description: 'Cure a program that cannot find its library, verify packages on Debian, Rocky and openSUSE, grow an LVM volume and configure GRUB: LPIC-1 topic 102, in labs.'
excerpt: 'Three package ledgers, one missing library, and a disk that grows while in use.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '0010'
difficulty: 🟡 Medium
estimated_time: 4-6 hours
primary_technology: linux
quest_type: main_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: 'The First Trial: Exam 101'
skill_focus:
- infrastructure
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/0010/paladins-oath-02-the-stocked-keep/
fmContentType: quest
layout: quest
draft: false
comments: true
categories:
- Quests
- Linux
- Certification
tags:
- '0010'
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
  - topic-102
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
  - /quests/0010/paladins-oath-01-the-first-light/
  unlocks_quests:
  - /quests/0011/paladins-oath-03-the-river-of-text/
rewards:
  badges:
  - '📦 Quartermaster of Three Provinces — answered one question with dpkg, rpm and zypper'
  skills_unlocked:
  - '📦 Package management on three distributions'
  - '🧱 LVM and GRUB 2'
  progression_points: 50
validation_criteria:
  completion_requirements:
  - 'Labs 102.1 to 102.6 pass, on all four machines'
  skill_demonstrations:
  - 'Can solve the labs of topic 102 again on a fresh machine, without the solution'
environment:
  os:
  - linux
  shell:
  - bash
---
*A keep is only as strong as its stores. Somewhere in this one, a loyal program stands at its post and cannot speak, because the book it reads from was shelved in the wrong wing. Elsewhere a scroll was altered after it was sealed, and nobody noticed. The quartermasters of three provinces keep three different ledgers. You will learn to read all of them.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Cure a program that cannot find its library**, for every user and after a reboot
- [ ] **Ask the package ledger** which package owns a file, and which files were altered
- [ ] **Translate one task** between Debian's, Red Hat's and SUSE's package tools
- [ ] **Lay out a disk with LVM**, and grow a volume while it is in use
- [ ] **Change GRUB's settings** without touching the file that says it is generated
- [ ] **Give a cloned machine an identity of its own**

## 🗺️ Quest Prerequisites

- **The practice ground** — the [LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) in the bashOS repository: `git clone https://github.com/bash-365/bashos.git && cd bashos/lpic-1`. Every `./lab` command below runs from there
- **Your fortress** — a Linux machine with Podman, Bash and Python 3.11 or newer. The practice machines are throwaway: `./lab reset debian` gives you a fresh one. Never practise on a machine that others depend on
- **[Chapter I](/quests/0010/paladins-oath-01-the-first-light/)** — you can find a failure in the journal

## 🧙‍♂️ Chapter 1: The Mute Program

### ⚔️ Skills You'll Forge

- Reading a dynamic linker error
- Fixing the cause instead of one user's shell

```bash
./lab start 102.3
./lab shell
greet
ldd /usr/local/bin/greet
```

**Checkpoint.** The program fails, and `ldd` shows exactly which book is missing:

```text
greet: error while loading shared libraries: libgreet.so.1: cannot open shared object file: No such file or directory
```

```text
	linux-vdso.so.1 (0x00007f3a88018000)
	libgreet.so.1 => not found
	libc.so.6 => /lib/x86_64-linux-gnu/libc.so.6 (0x00007f3a87e13000)
	/lib64/ld-linux-x86-64.so.2 (0x00007f3a8801a000)
```

The library is on the machine: `find /opt -name 'libgreet*'` finds it. The linker does not look there. `LD_LIBRARY_PATH` would quiet the error in *your* shell and leave it for everyone else, which is why the lab forbids it. Tell the linker's own configuration about the directory, and rebuild its cache with `ldconfig`.

![Terminal on the debian machine: greet fails with an error about libgreet.so.1, ldd shows libgreet.so.1 as not found, and find locates the file in /opt/greet/lib](/assets/images/quests/0010/paladins-oath-02-the-stocked-keep/01-the-missing-book.webp)

*Figure 1. Chapter 1 checkpoint: the program fails, `ldd` names the missing book, and `find` shows that it was in the castle all along.*

```text
$ ./lab check
  ok       missing_library is right
  ok       greet works for student
  ok       greet works for every user
  ok       the library is still in /opt/greet/lib
  ok       the linker configuration names the directory

Passed: Repair a program that cannot find its library
```

## 🧙‍♂️ Chapter 2: Three Ledgers, One Question

### ⚔️ Skills You'll Forge

- Asking the same question in three dialects
- Detecting a file that changed after it was installed

| The question | Debian | Red Hat | SUSE |
|---|---|---|---|
| Install a package | `apt-get install tree` | `yum install tree` | `zypper install tree` |
| Who owns this file? | `dpkg -S FILE` | `rpm -qf FILE` | `rpm -qf FILE` |
| Which files came with it? | `dpkg -L PACKAGE` | `rpm -ql PACKAGE` | `rpm -ql PACKAGE` |
| Was anything altered? | `dpkg -V PACKAGE` | `rpm -V PACKAGE` | `rpm -V PACKAGE` |
| Keep it at this version | `apt-mark hold PACKAGE` | the versionlock plugin | `zypper addlock PACKAGE` |

```bash
./lab start 102.4        # Debian
./lab start 102.5-rpm    # Rocky Linux
./lab start 102.5-zypper # openSUSE
```

**Checkpoint.** In the Debian lab, the ledger catches a forged scroll and a ghost:

```text
$ dpkg -V bc
??5??????   /usr/share/man/man1/bc.1.gz
$ dpkg -l colordiff | tail -1
rc  colordiff      1.0.21-1     all          tool to colorize 'diff' output
```

The `5` means the checksum differs from the one in the package. The `rc` means *removed, configuration remains*: the program left, and its settings still haunt `/etc`.

```text
$ ./lab check
  ok       tree is installed
  ok       pgrep_package is right
  ok       cron_config is right
  ok       nothing is left of colordiff
  ok       the files of bc are the original ones
  ok       nano stays at its version

Passed: Manage packages on Debian
```

## 🧙‍♂️ Chapter 3: Foundations, Gate and Name

### ⚔️ Skills You'll Forge

- Growing a mounted filesystem
- Editing the source, never the output

Three labs in the `vm` complete the keep:

```bash
./lab start 102.1     # a disk with LVM
./lab start 102.2     # GRUB
./lab start 102.6     # a cloned machine
```

In 102.1 you will build a volume, find it too small, and grow it without unmounting it. `lvextend -r` grows the volume *and* the filesystem inside it. Without `-r` you own a bigger box with the same small shelf.

**Checkpoint.** `lsblk /dev/vdb` afterwards:

```text
NAME          MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
vdb           254:16   0    2G  0 disk
├─vdb1        254:17   0  200M  0 part
└─vdb2        254:18   0  1.8G  0 part
  ├─data-web  252:0    0  800M  0 lvm  /srv/web
  └─data-swap 252:1    0  256M  0 lvm  [SWAP]
```

In 102.2 the law of the scribes applies: `/boot/grub/grub.cfg` is written by a golem. Change `/etc/default/grub` and `/etc/grub.d/`, then let the golem write again.

![GRUB menu on the VM console with the Debian entry selected, further entries below it, and a new entry named Power off](/assets/images/quests/0010/paladins-oath-02-the-stocked-keep/02-the-gate-of-grub.webp)

*Figure 2. Chapter 3 checkpoint: after 102.2, the menu waits ten seconds and has a door that you built: Power off.*

## 🎮 Mastery Challenges

**🟡 Break the seal yourself.** Alter one file of a harmless package on the practice machine, detect it with `dpkg -V`, and restore it with a reinstall. Now do it on `rocky` with `rpm -V`.

**🔴 See GRUB obey.** After 102.2, run `sudo reboot` and watch `./lab console`. Press `e` in the menu and add `systemd.unit=rescue.target` to the `linux` line, for one boot only.

**Success Criteria:**

- [ ] You can answer "which package owns this file?" on all three machines without looking it up
- [ ] You can say why two clones with the same SSH host keys are a danger

## 🏆 Quest Rewards & Achievements

- 📦 Quartermaster of Three Provinces — answered one question with dpkg, rpm and zypper
- 🏆 **50 XP** toward the campaign

## 🗺️ Next Steps in Your Journey

- ➡️ **Next chapter:** [Chapter III — The River of Text](/quests/0011/paladins-oath-03-the-river-of-text/)
- ⬅️ **Previous chapter:** [Chapter I — The First Light](/quests/0010/paladins-oath-01-the-first-light/)
- 👑 **Campaign hub:** [The Paladin's Oath](/quests/codex/paladins-oath/)

## 🧭 The Same Road, Told Three Ways

This chapter is the story. The same topic exists in three other forms, and each is good at something the others are not:

- 📖 **Study:** [the course notes for topic 102](https://bash-365.github.io/bashos/lpic-1/102-installation-and-packages/) list every command, file and term LPI names, with no dragons
- 💼 **Apply:** [Servers you can rebuild on purpose](https://www.bash-365.com/tools/business/servers-you-can-rebuild/) is what this topic is worth to a business, for the person who has to pay for it
- 🃏 **Laugh, then learn:** lifehacker.dev on [the exam commands that have left your server](https://lifehacker.dev/hacks/linux-exam-commands-that-left-your-server/)

## 📚 Resources

- [Course notes: topic 102](https://bash-365.github.io/bashos/lpic-1/102-installation-and-packages/) and [all labs](https://bash-365.github.io/bashos/lpic-1/labs/) — the practice ground's own pages
- [LPIC-1 objectives](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — LPI's official list, version 5.0
- [ld.so(8)](https://man7.org/linux/man-pages/man8/ld.so.8.html) — the order in which the linker searches
- [Debian Reference, chapter 2](https://www.debian.org/doc/manuals/debian-reference/ch02.en.html) — package management in depth
- [GRUB manual](https://www.gnu.org/software/grub/manual/grub/grub.html) — the settings in `/etc/default/grub`

## 🤝 Quest Completion Checklist

- [ ] Labs 102.1 to 102.6 pass, on all four machines
- [ ] `./lab quiz 102` no longer surprises you
- [ ] Your grimoire has one thing this chapter showed you that you had believed the other way round

*Lab output and pictures in this chapter were recorded on 25 December 2026 (26 December in UTC) from the course's own machines: Debian 13, Rocky Linux 10 and openSUSE Leap 16. The pictures show [CHUI](https://bash-365.github.io/bashos/chui/), bashOS's terminal environment, whose highlighting makes them easier to read. `./lab shell` gives you plain Bash, and the commands are the same. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses this quest.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Previous:** [[The First Light: Follow a Linux Machine Through Its Boot]] **Next:** [[The River of Text: Pipelines, Patterns and Processes]] **Level hub:** [[Level 0010 - Terminal Enhancement & Shell Mastery]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The First Light: Follow a Linux Machine Through Its Boot]] **Unlocks:** [[The River of Text: Pipelines, Patterns and Processes]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
