---
title: 'The Last Watch: Audit, Harden and Swear the Oath'
description: 'Audit a Linux machine for SUID programs, spare root accounts and open ports, then use SSH keys, tunnels and GnuPG: LPIC-1 topic 110, then the exam 102 gate.'
excerpt: 'Walk the walls, try every door, and meet the Paper Paladin again.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '1011'
difficulty: ⚔️ Epic
estimated_time: 5-8 hours
primary_technology: security
quest_type: main_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: 'The Second Trial: Exam 102'
skill_focus:
- security
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/1011/paladins-oath-10-the-last-watch/
fmContentType: quest
layout: quest
draft: false
comments: true
categories:
- Quests
- Linux
- Certification
tags:
- '1011'
- linux
- lpic-1
- certification
- security
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - lpic-1
  - linux
  - exam-102
  secondary:
  - topic-110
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
  - /quests/1000/paladins-oath-09-the-roads-between/
  - /quests/1011/security-fundamentals/
  unlocks_quests: []
rewards:
  badges:
  - '👑 Oathsworn Paladin — passed both gates and wrote the runbook'
  skills_unlocked:
  - '🛡️ Host auditing and hardening'
  - '🔑 SSH tunnels and GnuPG'
  progression_points: 200
validation_criteria:
  completion_requirements:
  - 'Labs 110.1, 110.2 and 110.3 pass, and `./lab exam 102` gives at least 48 of 60'
  skill_demonstrations:
  - 'Can solve the labs of topic 110 again on a fresh machine, without the solution'
environment:
  os:
  - linux
  shell:
  - bash
---
*You have learned to wake the castle, stock it, read it, mend its vaults, write its rituals, keep its roster and its roads. One duty remains. Walk the walls at night, alone, and try every door. Some of them are open. One has been open since before you came. And at the last gate, in armor without a scratch, somebody is waiting who already knows all the answers.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Audit a machine** for programs with root's power, open ports and forgotten accounts
- [ ] **Limit a user** to exactly one command as root
- [ ] **Close a service** so that it stays closed
- [ ] **Log in with a key**, build a tunnel, and sign and encrypt a file
- [ ] **Pass the Second Gate**, and swear the oath

## 🗺️ Quest Prerequisites

- **The practice ground** — the [LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) in the bashOS repository: `git clone https://github.com/bash-365/bashos.git && cd bashos/lpic-1`. Every `./lab` command below runs from there
- **Your fortress** — a Linux machine with Podman, Bash and Python 3.11 or newer. The practice machines are throwaway: `./lab reset debian` gives you a fresh one. Never practise on a machine that others depend on
- **[Security Fundamentals](/quests/1011/security-fundamentals/)** — why defenses come in layers
- **[Chapters V to IX](/quests/codex/paladins-oath/)** — the Second Gate tests all of them

> ⚠️ **Only your own walls.** The labs use `nmap` and look for weak accounts, on practice machines that exist for it. Point such tools only at systems you own, or have written permission to test.

## 🧙‍♂️ Chapter 1: Walking the Walls

### ⚔️ Skills You'll Forge

- Finding programs that lend out root's power
- Matching a port to a program, and the program to a user

```bash
./lab start 110.1
./lab shell
sudo find / -xdev -path /usr -prune -o -type f -perm -4000 -print
```

**Checkpoint.** One program outside `/usr` has the SUID bit. Run it, and see what the bit does:

```text
/opt/legacy/bin/oldtool
```

```text
$ /opt/legacy/bin/oldtool
uid=1000(student) gid=1000(student) euid=0(root) groups=1000(student),4(adm),27(sudo)
```

![Terminal in the vm: find prints /opt/legacy/bin/oldtool, ls shows its mode rwsr-xr-x with the name on a red background, and running it prints euid=0(root)](/assets/images/quests/1011/paladins-oath-10-the-last-watch/01-borrowed-power.webp)

*Figure 1. Chapter 1 checkpoint: `ls` paints a program with the SUID bit red, so that you notice.*

You are `student`, and for as long as this program runs, you are also root: that is `euid=0(root)`. This one only prints an identity. The next might open a shell.

Then the rule for `leo`: one command, no password, nothing else. Write it with `visudo -f`, which refuses to save a file that would lock everyone out. When it is right, `sudo -l -U leo` says only this:

```text
User leo may run the following commands on vm:
    (root) NOPASSWD: /usr/bin/systemctl restart cron
```

```text
$ ./lab check
  ok       oldtool has lost the SUID bit, and nothing else
  ok       the programs in /usr kept theirs
  ok       leo has to change the password at the next login
  ok       leo may have 50 processes
  ok       leo may restart cron without a password
  ok       leo may do nothing else
  ok       the rule has its own file, and it is valid
  ok       open_port is right
  ok       port_user is right

Passed: Audit a system and limit its users
```

## 🧙‍♂️ Chapter 2: The Second Crown

### ⚔️ Skills You'll Forge

- Knowing that root is a number, not a name

```bash
./lab start 110.2
./lab shell
awk -F: '$3 == 0' /etc/passwd
id toor
```

**Checkpoint.** Two crowns lie in the treasury, and the castle insists there is one:

```text
root:x:0:0:root:/root:/bin/bash
toor:x:0:0::/root:/bin/bash
```

```text
$ id toor
uid=0(root) gid=0(root) groups=0(root)
```

![Terminal on the debian machine: awk lists root and toor with number 0, getent shows only root, a locked toor still answers root to whoami, and an expired toor is refused](/assets/images/quests/1011/paladins-oath-10-the-last-watch/02-the-second-crown.webp)

*Figure 2. Chapter 2 checkpoint: locking the password does not stop the second crown. Expiring the account does, and removing it is the cure.*

The kernel knows only the number 0. `toor` *is* root, and in most logs it will be called `root`. Remove the account, and mind the home directory: it is root's own. [The paranoid version of this story](https://lifehacker.dev/hacks/find-every-uid-0-account/) is at lifehacker.dev.

In the same lab, a socket on port 7777 starts a service whenever somebody knocks. Stop the *service*, and the next knock wakes it again. Close the socket.

```text
$ ./lab check
  ok       nothing listens on port 7777
  ok       the socket does not come back at boot
  ok       no account is without a password
  ok       the account kiosk still exists
  ok       only root has the UID 0
  ok       the home directory of root is still there
  ok       sshd refuses other clients
  ok       sshd lets 10.0.0.0/8 in
  ok       nologin_file is right

Passed: Close what is open
```

## 🧙‍♂️ Chapter 3: Keys, Tunnels and Sealing Wax

### ⚔️ Skills You'll Forge

- Reaching a machine through another
- Proving that a file came from you

```bash
./lab start 110.3
```

**Checkpoint.** The first command logs in by key. The second reaches `rocky` through a tunnel that begins on your own port 8022. The third proves the seal:

```text
$ ssh r hostname
rocky
$ ssh -p 8022 localhost hostname
rocky
$ gpg --verify secret.txt.sig secret.txt
gpg: Good signature from "Student <student@lpic1.test>" [ultimate]
```

```text
$ ./lab check
  ok       there is an Ed25519 key pair
  ok       you get into rocky without a password
  ok       ssh r works too
  ok       port 8022 leads to rocky
  ok       there is a secret key for student@lpic1.test
  ok       ~/student.asc is a public key, as text
  ok       the encrypted file can be decrypted
  ok       the signature is valid

Passed: Use SSH keys, tunnels and GnuPG
```

## 🐉 The Second Gate: The Paper Paladin Returns

You have met before. The armor is still flawless. This time the Paper Paladin does not block the way, but holds out a hand: *come with me, it is so much easier.*

- [ ] **The word:** `./lab exam 102`, with at least 48 of 60 right
- [ ] **The deed:** the audit. Run `./lab reset debian vm`, then pass 110.1, 110.2 and 109.3 one after the other, from the manual pages alone
- [ ] **The proof:** a runbook in your own words, *How I look over a Linux machine I have never seen*: ten commands, and what each one tells you. This is your portfolio artifact

Then, if you want the certificate, register for the [real exams](https://www.lpi.org/our-certifications/lpic-1-overview/). You need both, 101 and 102.

And the oath? It is short. **I will look before I touch. I will know how to undo it. I will leave it written down.**

## 🎮 Mastery Challenges

**🔴 The honest audit.** Run your ten commands on your own computer. Write down one thing you did not expect, and decide whether it should be there.

**Success Criteria:**

- [ ] Someone else can follow your runbook without asking you anything
- [ ] Both gates are open

## 🏆 Quest Rewards & Achievements

- 👑 Oathsworn Paladin — passed both gates and wrote the runbook
- 🏆 **200 XP** toward the campaign

## 🗺️ Next Steps in Your Journey

- 🏰 **After the oath:** [The Sky Citadel](/quests/codex/sky-citadel/), where the machines you now understand are rented by the hour
- ⬅️ **Previous chapter:** [Chapter IX — The Roads Between](/quests/1000/paladins-oath-09-the-roads-between/)
- 👑 **Campaign hub:** [The Paladin's Oath](/quests/codex/paladins-oath/)

## 🧭 The Same Road, Told Three Ways

This chapter is the story. The same topic exists in three other forms, and each is good at something the others are not:

- 📖 **Study:** [the course notes for topic 110](https://bash-365.github.io/bashos/lpic-1/110-security/) list every command, file and term LPI names, with no dragons
- 💼 **Apply:** [Network and host checks you can repeat](https://www.bash-365.com/tools/business/network-and-host-checks/) is what this topic is worth to a business, for the person who has to pay for it
- 🃏 **Laugh, then learn:** lifehacker.dev on [the second account that is root](https://lifehacker.dev/hacks/find-every-uid-0-account/)

## 📚 Resources

- [Course notes: topic 110](https://bash-365.github.io/bashos/lpic-1/110-security/) and [all labs](https://bash-365.github.io/bashos/lpic-1/labs/) — the practice ground's own pages
- [LPIC-1 objectives](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — LPI's official list, version 5.0
- [sudoers(5)](https://man7.org/linux/man-pages/man5/sudoers.5.html) — the grammar of delegated power
- [OpenSSH manual pages](https://www.openssh.com/manual.html) — `ssh`, `ssh-keygen` and `ssh_config`
- [The GNU Privacy Handbook](https://www.gnupg.org/gph/en/manual.html) — encryption and signatures

## 🤝 Quest Completion Checklist

- [ ] Labs 110.1, 110.2 and 110.3 pass, and `./lab exam 102` gives at least 48 of 60
- [ ] `./lab quiz 110` no longer surprises you
- [ ] Your grimoire has one thing this chapter showed you that you had believed the other way round

*Lab output and pictures in this chapter were recorded on 25 December 2026 (26 December in UTC) from the course's own machines: Debian 13, Rocky Linux 10 and openSUSE Leap 16. The pictures show [CHUI](https://bash-365.github.io/bashos/chui/), bashOS's terminal environment, whose highlighting makes them easier to read. `./lab shell` gives you plain Bash, and the commands are the same. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses this quest.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Previous:** [[The Roads Between: Linux Networking Layer by Layer]] **Level hub:** [[Level 1011 - Feature Development]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Roads Between: Linux Networking Layer by Layer]] · [[Security Fundamentals: CIA Triad and Defense in Depth]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
