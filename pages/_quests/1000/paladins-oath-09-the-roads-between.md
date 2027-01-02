---
title: 'The Roads Between: Linux Networking Layer by Layer'
description: 'Split networks on paper, climb from link to port to find a hidden route, and make addresses and name lookups last: LPIC-1 topic 109, in four labs to repair.'
excerpt: 'The name resolves, the cable is fine, and still: Invalid argument.'
date: '2026-12-25T00:00:00.000Z'
lastmod: '2026-12-25T00:00:00.000Z'
level: '1000'
difficulty: 🔴 Hard
estimated_time: 4-6 hours
primary_technology: networking
quest_type: main_quest
quest_series: The Paladin's Oath
quest_line: The Paladin's Oath
quest_arc: 'The Second Trial: Exam 102'
skill_focus:
- infrastructure
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/1000/paladins-oath-09-the-roads-between/
fmContentType: quest
layout: quest
draft: false
comments: true
categories:
- Quests
- Linux
- Certification
tags:
- '1000'
- linux
- lpic-1
- certification
- networking
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - lpic-1
  - linux
  - exam-102
  secondary:
  - topic-109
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
  - /quests/0110/paladins-oath-08-the-daemons-watch/
  unlocks_quests:
  - /quests/1011/paladins-oath-10-the-last-watch/
rewards:
  badges:
  - '🏹 Ranger''s Apprentice — found the pit in the road'
  skills_unlocked:
  - '🏹 Layered network troubleshooting'
  - '🧮 Subnetting by hand'
  progression_points: 100
validation_criteria:
  completion_requirements:
  - 'Labs 109.1 to 109.4 pass'
  skill_demonstrations:
  - 'Can solve the labs of topic 109 again on a fresh machine, without the solution'
environment:
  os:
  - linux
  shell:
  - bash
---
*The name on the map is right. The road is on the chart. And still the rider returns, saying only: "Invalid argument." Between two castles lie five separate things that can fail, and each of them, when it fails, looks exactly like the other four. A Ranger knows them by name. Tonight, the Paladin learns the Ranger's trade.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Split a network by hand**: its address, its broadcast, its number of hosts
- [ ] **Find a fault layer by layer**, from the cable to the name
- [ ] **Give a card a fixed address** that survives a reboot
- [ ] **Find out which program holds a port**
- [ ] **Decide the order** in which a machine asks files and DNS

## 🗺️ Quest Prerequisites

- **The practice ground** — the [LPIC-1 course](https://bash-365.github.io/bashos/lpic-1/) in the bashOS repository: `git clone https://github.com/bash-365/bashos.git && cd bashos/lpic-1`. Every `./lab` command below runs from there
- **Your fortress** — a Linux machine with Podman, Bash and Python 3.11 or newer. The practice machines are throwaway: `./lab reset debian` gives you a fresh one. Never practise on a machine that others depend on
- **Pencil and paper** — the exam gives you no calculator

## 🧙‍♂️ Chapter 1: Borders on Paper

### ⚔️ Skills You'll Forge

- Finding the block an address belongs to

A `/26` leaves 6 bits for hosts, so blocks are 64 addresses long: 0, 64, 128, 192. The host `192.168.37.140` lies in the block that begins at 128 and ends at 191. The first address names the network, the last is the broadcast, and the 62 between them are for hosts. That is the whole trick: find the block size, then find the block.

```bash
./lab start 109.1
```

**Checkpoint.** Ten answers, all worked out by hand:

```text
$ ./lab check
  ok       network is right
  ok       broadcast is right
  ok       hosts is right
  ok       mask is right
  ok       prefix is right
  ok       private is right
  ok       ipv6 is right
  ok       ldaps is right
  ok       imaps is right
  ok       snmp_trap is right

Passed: Work out networks, addresses and ports
```

## 🧙‍♂️ Chapter 2: The Rider Who Came Back

### ⚔️ Skills You'll Forge

- Asking one question per layer
- Believing the routing table over your assumptions

```bash
./lab start 109.3
./lab shell
ping -c 1 rocky
```

```text
ping: connect: Invalid argument
```

Not "no reply". Not "unknown host". Climb the ladder, one rung at a time:

| Rung | The question | The command |
|---|---|---|
| Link | Is the card up? | `ip link` |
| Address | Do I have one? | `ip address` |
| Route | Which way would I go? | `ip route get ADDRESS` |
| Reach | Does the other side answer? | `ping`, `tracepath` |
| Name | Is it the address I think? | `getent hosts NAME` |
| Port | Is somebody listening? | `ss -tlnp` |

**Checkpoint.** The name resolves, so it is not DNS. The third rung gives way:

```text
$ getent hosts rocky
10.89.11.2      rocky.dns.podman
$ ip route
default via 10.89.11.1 dev eth0 proto static metric 100
10.89.11.0/24 dev eth0 proto kernel scope link src 10.89.11.4
blackhole 10.89.11.2
```

![Terminal on the debian machine: ping fails with Invalid argument, the name rocky resolves, ip route ends with a blackhole entry for the same address, and ss shows a program named watchpost on a port that begins with 7](/assets/images/quests/1000/paladins-oath-09-the-roads-between/01-the-pit-in-the-road.webp)

*Figure 1. Chapter 2 checkpoint: compare the address in the second answer with the last line of the third.*

Someone dug a pit in the road for this one address. The most specific route wins, so the good road beside it does not help. Remove the pit, and look for the stranger at the gate while you are there: `sudo ss -tlnp` shows a program with a port between 7000 and 7999 that nobody mentioned.

```text
$ ./lab check
  ok       lab0 is up
  ok       lab0 has the address 10.50.0.2/24
  ok       10.60.0.0/16 goes through 10.50.0.1
  ok       rocky answers
  ok       port is right
  ok       program is right

Passed: Configure and repair a network by hand
```

## 🧙‍♂️ Chapter 3: Roads That Last, and Who Is Asked First

### ⚔️ Skills You'll Forge

- Making a network configuration permanent
- Reading `/etc/nsswitch.conf`

What you did with `ip` is gone after a reboot. In the `vm`, NetworkManager makes it last:

```bash
./lab start 109.2     # a fixed address with nmcli
./lab start 109.4     # files, DNS and their order
```

**Checkpoint.** After 109.2, the second card has an address of its own and the hosts file knows the gateway:

```text
$ ip -br address show enp0s5
enp0s5           UP             10.0.3.50/24 fe80::c710:534a:3a:953b/64
$ getent hosts gateway
10.0.3.2        gateway
```

In 109.4 you add a name to `/etc/hosts`, and it still does not resolve. `dig` cannot tell you why, because `dig` asks only DNS. `getent` asks the way programs do. When the two disagree, read `/etc/nsswitch.conf`.

> 🕯️ **Old scrolls:** `ifconfig`, `route` and `netstat` are still in the exam. The practice VM does not have them. [What your server has instead](https://lifehacker.dev/hacks/linux-exam-commands-that-left-your-server/) is a short list worth pinning up.

## 🎮 Mastery Challenges

**🟡 Dig your own pit.** On the practice machine, add a `blackhole` route for an address, then find it as if you had not. Time yourself.

**🔴 Six rungs, six faults.** Cause one fault on each rung of the ladder, and write down the exact message each one gives. That table is worth more than any cheat sheet, because you made it.

**Success Criteria:**

- [ ] You can split any `/25` to `/30` in under a minute, on paper
- [ ] You ask `ip route get` before you blame DNS

## 🏆 Quest Rewards & Achievements

- 🏹 Ranger's Apprentice — found the pit in the road
- 🏆 **100 XP** toward the campaign

## 🗺️ Next Steps in Your Journey

- ➡️ **Next chapter:** [Chapter X — The Last Watch](/quests/1011/paladins-oath-10-the-last-watch/)
- ⬅️ **Previous chapter:** [Chapter VIII — The Daemons' Watch](/quests/0110/paladins-oath-08-the-daemons-watch/)
- 👑 **Campaign hub:** [The Paladin's Oath](/quests/codex/paladins-oath/)

## 🧭 The Same Road, Told Three Ways

This chapter is the story. The same topic exists in three other forms, and each is good at something the others are not:

- 📖 **Study:** [the course notes for topic 109](https://bash-365.github.io/bashos/lpic-1/109-networking-fundamentals/) list every command, file and term LPI names, with no dragons
- 💼 **Apply:** [Network and host checks you can repeat](https://www.bash-365.com/tools/business/network-and-host-checks/) is what this topic is worth to a business, for the person who has to pay for it
- 🃏 **Laugh, then learn:** lifehacker.dev on [the exam commands that have left your server](https://lifehacker.dev/hacks/linux-exam-commands-that-left-your-server/)

## 📚 Resources

- [Course notes: topic 109](https://bash-365.github.io/bashos/lpic-1/109-networking-fundamentals/) and [all labs](https://bash-365.github.io/bashos/lpic-1/labs/) — the practice ground's own pages
- [LPIC-1 objectives](https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0) — LPI's official list, version 5.0
- [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html) — route types, `blackhole` among them
- [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html) — sockets and their owners
- [nsswitch.conf(5)](https://man7.org/linux/man-pages/man5/nsswitch.conf.5.html) — who is asked, and in which order

## 🤝 Quest Completion Checklist

- [ ] Labs 109.1 to 109.4 pass
- [ ] `./lab quiz 109` no longer surprises you
- [ ] Your grimoire has one thing this chapter showed you that you had believed the other way round

*Lab output and pictures in this chapter were recorded on 25 December 2026 (26 December in UTC) from the course's own machines: Debian 13, Rocky Linux 10 and openSUSE Leap 16. The pictures show [CHUI](https://bash-365.github.io/bashos/chui/), bashOS's terminal environment, whose highlighting makes them easier to read. `./lab shell` gives you plain Bash, and the commands are the same. LPI and LPIC are trademarks of the Linux Professional Institute, which neither made nor endorses this quest.*

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Paladin's Oath — LPIC-1]] **Previous:** [[The Daemons' Watch: Time, Logs, Mail and Printing]] **Next:** [[The Last Watch: Audit, Harden and Swear the Oath]] **Level hub:** [[Level 1000 (8) - Cloud Computing Fundamentals]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Daemons' Watch: Time, Logs, Mail and Printing]] **Unlocks:** [[The Last Watch: Audit, Harden and Swear the Oath]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
