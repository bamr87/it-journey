---
title: 'The First Light: Follow a Linux Machine Through Its Boot'
description: 'Follow a Linux machine from firmware to login prompt, find the service that failed and why, load kernel modules, and change boot targets: LPIC-1 topic 101, in labs.'
excerpt: 'Four stages, one failed service, and the journal line that explains it.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '0010'
difficulty: 🟡 Medium
estimated_time: 2-4 hours
primary_technology: systemd
quest_type: main_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: 'The First Trial: Exam 101'
skill_focus:
- infrastructure
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/0010/paladins-oath-01-the-first-light/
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
- systemd
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - lpic-1
  - linux
  - exam-101
  secondary:
  - topic-101
  - system-administration
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Can move around in a terminal and run commands
  - Has seen a Linux login prompt before
  system_requirements:
  - A Linux machine with Podman, Bash and Python 3.11 or newer
  - Access to /dev/kvm for the labs that use the virtual machine
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/codex/paladins-oath/
  unlocks_quests:
  - /quests/0010/paladins-oath-02-the-stocked-keep/
rewards:
  badges:
  - '🕯️ Keeper of the First Light — found a failed service and its cause in the journal'
  skills_unlocked:
  - '🕯️ Reading a Linux boot'
  - '🔎 Finding failures with systemctl and journalctl'
  progression_points: 40
validation_criteria:
  completion_requirements:
  - 'Labs 101.1, 101.2 and 101.3 pass'
  skill_demonstrations:
  - 'Can solve the labs of topic 101 again on a fresh machine, without the solution'
environment:
  os:
  - linux
  shell:
  - bash
---
*Before the first command, before the login prompt, before even the kernel has a name for itself, something wakes. A Paladin who does not know what happens in those four seconds can only stand before a dark castle and hope. Tonight you will watch the waking from the inside, find the servant who failed to rise, and learn who told on them.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Name the four stages of the waking** — firmware, boot loader, kernel, init — and say what each hands to the next
- [ ] **Find a failed service** and the line in the journal that explains it
- [ ] **Read what the boot loader told the kernel**, and prove whether the machine woke by UEFI or BIOS
- [ ] **Load a kernel module with an option**, now and at every boot
- [ ] **Change the target** a machine boots into, and plan a reboot that warns people first

## 🗺️ Quest Prerequisites

- **The practice ground** — the [LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) in the bashOS repository: `git clone https://github.com/bash-365/bashos.git && cd bashos/lpic-1`. Every `./lab` command below runs from there
- **Your fortress** — a Linux machine with Podman, Bash and Python 3.11 or newer. The practice machines are throwaway: `./lab reset debian` gives you a fresh one. Never practise on a machine that others depend on
- **The virtual machine** — this chapter needs a machine that really boots, so its labs run in the `vm`. The first start downloads about 420 MB and prepares an image, which took a little over two minutes when we ran it, once the container image was built.

## 🧙‍♂️ Chapter 1: Four Seconds in the Dark

### ⚔️ Skills You'll Forge

- Telling the four boot stages apart
- Knowing which tool can see which stage

Each stage does one job and then steps aside. When a machine will not start, the first question is always *how far did it get?*

| Stage | Its job | How you look at it afterwards |
|---|---|---|
| **Firmware** (UEFI or BIOS) | Finds a disk and starts the boot loader | `/sys/firmware/efi` exists only after a UEFI boot |
| **Boot loader** (GRUB) | Loads the kernel and the initramfs, with options | `/proc/cmdline` |
| **Kernel** | Finds the hardware and mounts the root filesystem | `dmesg`, `journalctl -k` |
| **init** (systemd, process 1) | Starts everything else | `systemctl`, `journalctl -b` |

Raise the machine, set the lab up, and step inside:

```bash
./lab start 101.2
./lab shell
```

Then ask the machine how it woke:

```bash
ls -d /sys/firmware/efi; cat /proc/cmdline
systemd-analyze
```

**Checkpoint.** Our machine answered like this. Your identifiers and times will differ:

```text
/sys/firmware/efi
BOOT_IMAGE=/boot/vmlinuz-6.12.122+deb13-amd64 root=PARTUUID=599eef9f-1a8f-454a-ab06-83ca0a8abc05 ro console=tty0 console=ttyS0,115200 earlyprintk=ttyS0,115200 consoleblank=0
Startup finished in 2.394s (kernel) + 2.134s (userspace) = 4.528s
```

The directory exists, so the firmware was UEFI. The second line is every word GRUB said to the kernel.

## 🧙‍♂️ Chapter 2: The Servant Who Did Not Rise

### ⚔️ Skills You'll Forge

- Going from "something is wrong" to the exact missing file in two commands

![VM console during the boot: a column of green OK marks beside service names, and one red FAILED mark beside inventory.service, Inventory agent](/assets/images/quests/0010/paladins-oath-01-the-first-light/01-the-failed-line.webp)

*Figure 1. The console during the boot, from `./lab console`. One line is red. Everything below it went on as if nothing had happened.*

A castle can look awake while one servant lies cold in the cellar. Do not go from door to door. Ask for the list:

```bash
systemctl --failed
sudo journalctl -b -u inventory.service
```

**Checkpoint.** The Ship's Log names the culprit, the crime and the time:

```text
  UNIT              LOAD   ACTIVE SUB    DESCRIPTION
● inventory.service loaded failed failed Inventory agent
```

```text
systemd[1]: Starting inventory.service - Inventory agent...
cat[1329]: cat: /etc/lpic1-inventory.conf: No such file or directory
systemd[1]: inventory.service: Main process exited, code=exited, status=1/FAILURE
systemd[1]: inventory.service: Failed with result 'exit-code'.
systemd[1]: Failed to start inventory.service - Inventory agent.
```

Read it from the middle outwards. `Failed to start` is only the verdict. The line from `cat` is the testimony. Travelers who stop at the verdict restart the service three times and learn nothing.

![Terminal in the vm: systemctl lists inventory.service as failed in red, and the journal below it shows cat reporting that /etc/lpic1-inventory.conf does not exist](/assets/images/quests/0010/paladins-oath-01-the-first-light/02-the-testimony.webp)

*Figure 2. Chapter 2 checkpoint: the verdict in red, and the testimony one line after the start.*

Now finish the lab's four tasks, leave the shell, and call the examiner:

```bash
./lab check
```

```text
$ ./lab check
  ok       firmware is right
  ok       init is right
  ok       failed_unit is right
  ok       missing_file is right
  ok       ~/cmdline.txt holds the kernel options
  ok       ~/warnings.txt holds the kernel warnings
  ok       the service runs

Passed: Read what happened during the boot
```

## 🧙‍♂️ Chapter 3: Modules, Targets and a Polite Farewell

### ⚔️ Skills You'll Forge

- Giving a module an option that survives a reboot
- Knowing the difference between *now* and *from now on*

Two labs finish this chapter, and one idea runs through both: **every change has two halves, the running machine and the next boot.** Most lost points, in the exam and at work, come from doing only one.

| You want | Now | At every boot |
|---|---|---|
| A module | `modprobe brd rd_nr=2` | a file in `/etc/modules-load.d/`, and its option in `/etc/modprobe.d/` |
| A different target | `systemctl isolate …` | `systemctl set-default …` |
| A service off | `systemctl stop …` | `systemctl disable …` |

```bash
./lab start 101.1     # hardware and kernel modules
./lab start 101.3     # targets, and a reboot with a warning
```

**Checkpoint.** `./lab check` for 101.3 ends like this when both halves are done:

```text
$ ./lab check
  ok       the default target is multi-user
  ok       Ctrl+Alt+Del does nothing
  ok       a reboot is planned
  ok       it is about two hours away
  ok       users see the message
  ok       runlevel_1 is right

Passed: Change the boot target and plan a reboot
```

> 🕯️ **Old scrolls:** the exam still asks for `/etc/inittab`, runlevels and `telinit`. On the Debian 13 machine there is no `/etc/inittab`, and `telinit` is a link to `systemctl`. Learn the old names as history, and the targets as practice.

## 🎮 Mastery Challenges

**🟢 Watch the whole waking.** Run `sudo reboot` in the machine, and `./lab console` in a second terminal. You see GRUB's menu, then the kernel, then every service in order.

**🟡 Enter the lantern room.** From the console, run `sudo systemctl rescue`. Which services are still running? Return with `systemctl default`.

**Success Criteria:**

- [ ] You can point at the moment the kernel hands over to init
- [ ] You can explain why a module's option does not belong in `/etc/modules-load.d/`

## 🏆 Quest Rewards & Achievements

- 🕯️ Keeper of the First Light — found a failed service and its cause in the journal
- 🏆 **40 XP** toward the campaign

## 🗺️ Next Steps in Your Journey

- ➡️ **Next chapter:** [Chapter II — The Stocked Keep](/quests/0010/paladins-oath-02-the-stocked-keep/)
- 👑 **Campaign hub:** [The Paladin's Oath](/quests/codex/paladins-oath/)

## 🧭 The Same Road, Told Three Ways

This chapter is the story. The same topic exists in three other forms, and each is good at something the others are not:

- 📖 **Study:** [the course notes for topic 101](https://bash-365.github.io/bashos/lpic-1/101-system-architecture/) list every command, file and term LPI names, with no dragons
- 💼 **Apply:** [Servers you can rebuild on purpose](https://www.bash-365.com/tools/business/servers-you-can-rebuild/) is what this topic is worth to a business, for the person who has to pay for it
- 🃏 **Laugh, then learn:** lifehacker.dev on [the exam commands that have left your server](https://lifehacker.dev/hacks/linux-exam-commands-that-left-your-server/)

## 📚 Resources

- [Course notes: topic 101](https://bash-365.github.io/bashos/lpic-1/101-system-architecture/) and [all labs](https://bash-365.github.io/bashos/lpic-1/labs/) — the practice ground's own pages
- [LPIC-1 objectives](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — LPI's official list, version 5.0
- [bootup(7)](https://man7.org/linux/man-pages/man7/bootup.7.html) — systemd's own map of the boot
- [journalctl(1)](https://man7.org/linux/man-pages/man1/journalctl.1.html) — `-b`, `-k`, `-u` and `-p`, the four you will use most

## 🤝 Quest Completion Checklist

- [ ] Labs 101.1, 101.2 and 101.3 pass
- [ ] `./lab quiz 101.1` no longer surprises you (and the same for 101.2 and 101.3: a bare `101` means the whole exam)
- [ ] Your grimoire has one thing this chapter showed you that you had believed the other way round

*Lab output and pictures in this chapter were recorded on 25 December 2026 (26 December in UTC) from the course's own machines: Debian 13, Rocky Linux 10 and openSUSE Leap 16. The pictures show [CHUI](https://bash-365.github.io/bashos/chui/), bashOS's terminal environment, whose highlighting makes them easier to read. `./lab shell` gives you plain Bash, and the commands are the same. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses this quest.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Next:** [[The Stocked Keep: Packages, Libraries, LVM and GRUB]] **Level hub:** [[Level 0010 - Terminal Enhancement & Shell Mastery]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Unlocks:** [[The Stocked Keep: Packages, Libraries, LVM and GRUB]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
