---
title: 'OS Selection: Choose Your Realm of Power'
author: IT-Journey Team
description: 'Compare Windows, macOS and Linux, match one to your IT goals, install Git with its package manager, and safely try a second OS in WSL or a virtual machine.'
excerpt: Selecting the right operating system is a crucial first step in your IT adventure
preview: /images/previews/os-selection.webp
date: '2023-11-25T14:12:43.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '0000'
difficulty: 🟢 Easy
estimated_time: 45-90 minutes
primary_technology: operating-system
quest_type: main_quest
quest_series: Level 0000 Quest Line
quest_line: Foundation Path
quest_arc: Character Creation Arc
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/0000/it-fundamentals/
  - /quests/0000/character-selection/
  unlocks_quests:
  - /quests/0000/install-windows-11/
  - /quests/0000/hello-windows/
  - /quests/0000/hello-macos/
  - /quests/0000/linux-fundamentals/
skill_focus: fullstack
learning_style: hands-on
prerequisites:
  knowledge_requirements:
  - Basic understanding of computer operation
  - Awareness of different devices and platforms
  - Can open a terminal on your computer
  system_requirements:
  - Computer with internet access
  - An account with administrator rights, to install software
  - 'Optional: VirtualBox for trying different operating systems'
  skill_level_indicators:
  - Beginner exploring their first OS choice
validation_criteria:
  completion_requirements:
  - Understand the strengths of Windows, macOS, and Linux
  - Select a primary operating system for your journey
  - Install Git with your system's package manager
  - Try at least one alternative OS through WSL, a virtual machine, a cloud shell, a live USB or a borrowed computer
  skill_demonstrations:
  - Can compare and contrast the three major operating systems
  - Can explain which OS best fits different career paths
  knowledge_checks:
  - Understands what makes Linux preferred for servers
  - Knows the advantages of macOS for development
rewards:
  badges:
  - 🏆 Realm Selector Badge
  - ⚡ Platform Awareness Achievement
  skills_unlocked:
  - 🛠️ Operating System Proficiency
  - 🎯 Platform-Specific Quest Access
  progression_points: 50
  unlocks_features:
  - Access to platform-specific Hello quests
  - Foundation for development environment setup
permalink: /quests/0000/os-selection/
redirect_from:
- /quickstart/machine-setup/
categories:
- Quests
- Init-World
tags:
- '0000'
- operating-systems
- beginner
keywords:
  primary:
  - '0000'
  secondary:
  - operating-systems
  - beginner
fmContentType: quest
draft: false
slug: os-selection
layout: quest
verified:
  date: '2026-12-18'
  by: Claude Code session (commands run in a Linux sandbox)
  environment: linux (Ubuntu 24.04), bash 5.2; the macOS (Homebrew), Windows (WinGet, WSL) and Chapter 3 virtual machine, cloud shell and live USB steps not run
  versions:
    ubuntu: 24.04.5 LTS
    bash: 5.2.21
    apt: 2.8.4
    git: 2.43.0
environment:
  os:
  - macos
  - windows
  - linux
  shell:
  - zsh
  - bash
  - powershell
---
*Welcome to the Realm Selection Chamber, brave adventurer! Choosing the right operating system is like selecting the right wand in the wizarding world — it's a deeply personal choice that shapes every spell you cast on your IT journey.*

## 🎯 Quest Objectives

### Primary Objectives (Required for Quest Completion)
- [ ] **Study All Three Worlds** — Understand the strengths of Windows, macOS, and Linux
- [ ] **Evaluate Your Needs** — Match your career goals to the best-fitting platform
- [ ] **Select Your Primary OS** — Make an informed decision on your main operating system
- [ ] **Meet Your Package Manager** — Install Git with your system's package manager
- [ ] **Try an Alternative** — Visit a second OS without risking your own computer

### Secondary Objectives (Bonus Achievements)
- [ ] **Install VirtualBox** — Set up a virtual machine to try Linux
- [ ] **Explore WSL** — If on Windows, run Linux inside Windows
- [ ] **Research Job Requirements** — Check which OS is preferred in your target roles
- [ ] **Find an OS Community** — Bookmark a help forum for your chosen platform

### Mastery Indicators
- [ ] Can name three strengths and two weaknesses of each operating system
- [ ] Can explain why Linux is the usual choice for servers
- [ ] Can describe use cases where each OS excels
- [ ] Has hands-on experience with at least two operating systems

## 🗺️ Quest Prerequisites

Chapter 1 needs only somewhere to take notes. Chapters 2 and 3 need a terminal ([Begin Your IT Journey](/quests/0000/begin-your-it-journey/) shows how to open one), an internet connection and administrator rights, because installing software asks for your password. Only the optional live USB in Chapter 3 can erase anything, and it carries a warning.

## 🌍 Choose Your Adventure Platform

*Your package manager and your safest second world depend on the system you already have. Each path starts with a command that names the world you are standing in.*

### 🍎 macOS Kingdom Path

<details markdown="1">
<summary>Click to expand macOS instructions</summary>

Open Terminal (`Cmd + Space`, type `Terminal`, press `Return`) and ask which Mac you have:

```bash
uname -m
sw_vers -productVersion
```

`uname -m` prints `arm64` on a Mac with Apple silicon (an M-series chip) and `x86_64` on an Intel Mac. `sw_vers -productVersion` prints your macOS version. Homebrew, the Mac's package manager in Chapter 2, needs both to be recent. Your safest second world is Linux in a virtual machine.

</details>

### 🪟 Windows Empire Path

<details markdown="1">
<summary>Click to expand Windows instructions</summary>

Open PowerShell, Windows' own command shell (press the `Windows` key, type `PowerShell`, press `Enter`), and ask which Windows you have:

```powershell
winver
```

A small **About Windows** window shows your version and OS build; Chapter 3's table says what WSL needs. For WSL you also need PowerShell **as administrator**: right-click PowerShell in the Start menu and choose **Run as administrator**.

</details>

### 🐧 Linux Territory Path

<details markdown="1">
<summary>Click to expand Linux instructions</summary>

Open a terminal (`Ctrl + Alt + T` on Ubuntu) and ask which Linux you have:

```bash
cat /etc/os-release
```

Trimmed, with `...` for the lines left out, Ubuntu answers like this; your name and version may differ:

```text
PRETTY_NAME="Ubuntu 24.04.5 LTS"
...
ID=ubuntu
ID_LIKE=debian
...
```

The `ID` and `ID_LIKE` lines name your package manager for Chapter 2: `ubuntu` or `debian` means APT, `fedora` means dnf, and `arch` means pacman. Your second world can be another distribution in a virtual machine, or Windows or macOS on a borrowed computer.

</details>

## 🧙‍♂️ Chapter 1: Study the Three Worlds

*An operating system (OS) is the software that runs your computer: it starts the machine, looks after its files and memory, and lets every other program run. IT-Journey calls each one a world.*

### 1. **Windows**
- **Pros**:
  - **User-Friendly**: Familiar interface for most users, easy to navigate.
  - **Software Compatibility**: Supports a wide range of software, including most major development tools and office applications.
  - **Gaming**: Best support for PC gaming and most game development tools.
  - **Hardware Compatibility**: Runs on a wide variety of hardware.
- **Cons**:
  - **A Different Command Line**: Its shell (the program that reads the commands you type), PowerShell, uses different commands from the Linux and macOS shells most tutorials and servers use. WSL (Chapter 3) closes that gap.
  - **Less Preferred for Some Programming**: Many open-source tools and guides are written for Linux and macOS first.

### 2. **Linux**
- **Pros**:
  - **Scriptable Command Line Interface (CLI)**: Every task can be typed, and saved commands (scripts) repeat the work. Ideal for programming and server management.
  - **Open Source**: Its source code is published; it is free to use, modify, and distribute. It comes in many distributions (distros), each Linux packaged with a desktop, a package manager and apps, like Ubuntu, Fedora, and Debian.
  - **Customization**: Highly customizable to suit different needs.
  - **Security and Privacy**: Generally considered more secure and privacy-focused.
  - **Preferred for Development**: Especially for web, server-side, and open-source projects.
- **Cons**:
  - **Steep Learning Curve**: Can be intimidating for beginners, especially those not familiar with the CLI.
  - **Software Compatibility**: Some commercial software and games may not be available natively.

That is why Linux is the usual choice for servers: most distributions cost nothing per machine, Linux runs without a desktop so memory goes to the real work, and because everything can be scripted, one person can look after many servers from afar.

### 3. **macOS**
- **Pros**:
  - **User-Friendly and Stable**: Known for its intuitive interface and reliability.
  - **Software Ecosystem**: Well-integrated with Apple’s ecosystem (iPhone, iPad, Apple Watch).
  - **Development Friendly**: The only world that runs Xcode, Apple's tool for building iPhone and Mac apps; good for web development too. macOS is built on Unix, the family Linux was modeled on, so its terminal speaks most of the same commands.
  - **Security**: Generally secure with regular updates from Apple.
- **Cons**:
  - **Hardware Limitation**: Only runs natively on Apple hardware, which can be expensive.
  - **Less Customizable**: Not as customizable as Linux.

### 🧭 Things to Consider
- **Your Primary Goals**: Are you aiming to become a software developer, a system administrator, or something else? The table below matches common goals to a first world.
- **Hardware Availability**: If you already have a PC, Windows or Linux would be more accessible. For macOS, you need an Apple device. A PC with a new, empty drive can follow [Install Windows 11](/quests/0000/install-windows-11/).
- **Learning Curve**: If you're new to technology, starting with a more user-friendly OS like Windows or macOS might be more comfortable.
- **Community and Support**: Linux, while it has a steep learning curve, has a vast and supportive community. Windows and macOS also have extensive support and knowledge bases.

| If you want to… | A good first world |
| --- | --- |
| Run servers and cloud systems | Linux, or WSL on Windows |
| Build iPhone, iPad or Mac apps | macOS |
| Build Windows apps or PC games | Windows |
| Build websites, analyze data or learn to program | Any of the three |
| Defend networks (cybersecurity) | Linux, plus the world the people you protect use |

Choose the world that fits your goals today; many IT professionals work in several, and you can explore others as you advance. 🖥️🌟🔍

### ⚔️ Make Your Choice

Already named an OS on your character sheet in [Character Building](/quests/0000/character-building/)? Test it against this chapter. Then write four things in your notes:

1. **Your comparison chart:** one strength and one weakness of each world that matter to you.
2. **Your choice:** your primary OS and two reasons from Things to Consider. The computer you already own is a sound first choice.
3. **Your market research:** the operating systems named in three job postings for the role you want.
4. **Your guild hall:** a bookmarked help forum for your choice (Resources lists one per world).

### ✅ Checkpoint

Your notes hold all four. If the job postings name a world you did not choose, make it your second world in Chapter 3.

## 🧙‍♂️ Chapter 2: Meet Your Package Manager

Every world gives you a **package manager**: the trusted gateway for installing software, fetching its dependencies (the other packages a program needs) and keeping your tools updated. It checks that each download is exactly what its publisher released, and you'll lean on it in nearly every future quest. Your first install is Git, the tool every class needs; [Character Building](/quests/0000/character-building/) had you check whether it is already in your inventory.

### 🍎 macOS — Homebrew

When this quest was checked in December 2026, the installer of Homebrew, the usual Mac package manager, refused Intel Macs, and Homebrew supported macOS Sequoia (15) or newer ([installation page](https://docs.brew.sh/Installation)). Install it with the command from [brew.sh](https://brew.sh/):

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

It explains what it will do, asks for your Mac password, waits for `Return`, and may spend a few minutes installing Apple's command line developer tools. At the end, run the commands it prints under **Next steps**, or your terminal will not find `brew`. Then install Git:

```bash
brew install git
```

On an Intel Mac the installer stops with `Homebrew on macOS is only supported on Apple Silicon processors!`. Get Git from Apple instead: run `xcode-select --install` and accept the dialog.

### 🪟 Windows — WinGet

WinGet, Microsoft's package manager, comes with Windows 11 and current Windows 10 in App Installer. Check it, then install Git as [Microsoft's WinGet guide](https://learn.microsoft.com/en-us/windows/package-manager/winget/install) does:

```powershell
winget --version
winget install --id Git.Git -e --source winget
```

The first command prints WinGet's version; if `winget` is not recognized, install **App Installer** from the Microsoft Store. In the second, `--id Git.Git -e` names exactly one package and `--source winget` searches only WinGet's own catalog. Answer `Y` if WinGet asks you to accept an agreement, and **Yes** if Windows asks whether the installer may make changes. Then close and reopen PowerShell so it finds `git`.

### 🐧 Linux — APT (Debian/Ubuntu)

APT is the package manager of Ubuntu and Debian. Refresh its list of packages, then install Git:

```bash
sudo apt update
sudo apt install -y git
```

`sudo` runs one command as the administrator and asks for your own password first; `-y` answers yes if APT asks whether to continue. `sudo apt update` lists the servers it checked and ends like this (your count will differ):

```text
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
185 packages can be upgraded. Run 'apt list --upgradable' to see them.
```

`sudo apt install -y git` says what it will change, downloads it and sets it up. Trimmed, with `...` for the lines left out:

```text
The following packages will be upgraded:
  git git-man
2 upgraded, 0 newly installed, 0 to remove and 183 not upgraded.
...
Setting up git (1:2.43.0-1ubuntu7.5) ...
```

This machine had an older Git, so APT upgraded it. Without Git, the list reads `The following NEW packages will be installed:`; with the newest Git, APT answers `git is already the newest version`. Fedora casts the same spell with `sudo dnf install git`, Arch with `sudo pacman -S git`.

### ✅ Checkpoint

```bash
git --version
```

```text
git version 2.43.0
```

Your number, and any text after it, will differ: a version number means Git is in your inventory. If the command is not found, open a new terminal and try again.

## 🧙‍♂️ Chapter 3: Visit a Second World

*You don't have to buy a second computer, or risk your own, to visit another world. Pick the safest door that works for you.*

### 🚪 Pick the Safest Door

| Door | What you need | What it can change |
| --- | --- | --- |
| WSL (Windows only) | Windows 11, or Windows 10 version 2004 (build 19041) or later; admin rights | Adds a Windows feature; your files stay put |
| A virtual machine | VirtualBox, a large download, free disk space | Nothing: it lives in files you can delete |
| A cloud shell | A browser and a cloud account | Nothing: it runs in a data center |
| A borrowed computer | A friend's Mac or a library PC | Nothing of yours |
| A live USB | A USB stick of 8 GB or more you can erase | Erases the stick; nothing else while you choose **Try Ubuntu** |
| ⚠️ Dual boot | A second OS on your own disk | Changes how your computer starts and can erase your files: not for this quest |

### 🪟 Windows — WSL

The **Windows Subsystem for Linux (WSL)** runs a real Linux kernel (the core of an operating system) *inside* Windows, so you wield Linux's command line without changing how your computer starts. These steps follow [Microsoft's WSL install page](https://learn.microsoft.com/en-us/windows/wsl/install).

1. Right-click **PowerShell** in the Start menu and choose **Run as administrator**.
2. Run the install, which turns on the features WSL needs and installs Ubuntu, then restart your computer:

   ```powershell
   wsl --install
   ```

3. Open **Ubuntu** from the Start menu, wait while it unpacks, and create a Linux user name and password. They need not match your Windows ones, and nothing appears while you type the password: that is normal.

If `wsl --install` prints help text instead, WSL is already there: `wsl --install -d Ubuntu` adds Ubuntu. Other errors are covered in Microsoft's [troubleshooting guide](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting). This completes the **Explore WSL** bonus objective.

### 🖥️ A Virtual Machine

A virtual machine (VM) is a whole computer simulated in a window on your real one. Build an Ubuntu VM in VirtualBox with the Chapter 2 bonus of [IT Fundamentals](/quests/0000/it-fundamentals/), which also says which Ubuntu download fits your computer. When Ubuntu's installer offers to erase the disk, it means the empty virtual disk, not yours. This completes the **Install VirtualBox** bonus objective.

### 🌐 A Cloud Shell

A cloud shell is a Linux terminal in a data center that opens in your browser, like the AWS CloudShell in Chapter 6 of [IT Fundamentals](/quests/0000/it-fundamentals/). Cloud accounts usually ask for a payment card; with no account yet, choose another door and let [Hello Cloud](/quests/0000/hello-cloud/) set one up later.

### 💾 A Live USB

> ⚠️ **Read this first: this door can erase things.** Writing Ubuntu to a USB stick erases the stick, and the writing tool lists your computer's own disk too, so pick the stick. Starting from the stick leaves your computer untouched only while you choose **Try Ubuntu**; **Install Ubuntu** can erase your disk. Use the one-time startup menu key the guide names, and change nothing in your computer's firmware setup screen.

A live USB starts a PC or an Intel Mac into Linux from the stick; Ubuntu's [Try Ubuntu Desktop](https://ubuntu.com/os/docs/latest/tutorial/try-ubuntu-desktop/) guide shows how. Macs with Apple silicon need a virtual machine instead.

### ✅ Checkpoint

In your second world, ask which world it is. Any Linux (WSL, a VM, a cloud shell or a live USB) answers to `cat /etc/os-release`; Ubuntu's first lines were:

```text
PRETTY_NAME="Ubuntu 24.04.5 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
```

On a borrowed Mac run `sw_vers -productVersion`, on a Windows PC `winver`. The answer should name a different system from your own.

## 🎮 Mastery Challenges

### 🟢 Novice Challenge: Open Your Inventory
**Objective**: Ask your package manager to list what it installed.

**Requirements**:
- [ ] Run `apt list --installed git` on Ubuntu or Debian, `brew list` on a Mac, or `winget list --id Git.Git` in PowerShell
- [ ] Find Git in the answer and note its version

**Validation**: On Ubuntu the answer was:

```text
Listing... Done
git/noble-updates,noble-security,now 1:2.43.0-1ubuntu7.5 amd64 [installed]
N: There is 1 additional version. Please use the '-a' switch to see it
```

`[installed]` means Git is in your inventory; the `N:` line is a note, not an error. `brew list` names every package Homebrew installed, and WinGet prints a table with a row for Git.

### 🟡 Intermediate Challenge: One Spell, Two Worlds
**Objective**: Run the same commands in both worlds and compare.

**Requirements**:
- [ ] In your own terminal, run `cd ~` (go to your home folder), then `pwd` (print working directory)
- [ ] Run the same two commands in your second world
- [ ] Write both answers side by side, with one sentence on why they differ

**Validation**: Linux answered, with your user name in place of `you`:

```text
/home/you
```

A Mac answers `/Users/you`. PowerShell prints a table headed `Path` holding `C:\Users\you`: Windows starts with a drive letter and uses backslashes. WSL answers `/home/` and the Linux user name you created.

## 🗺️ Next Steps in Your Journey

Follow the quest for the world you chose: [Hello macOS](/quests/0000/hello-macos/), [Hello Windows](/quests/0000/hello-windows/) or [Linux Fundamentals](/quests/0000/linux-fundamentals/). Each sets that world up for the rest of your journey.

## 📚 Resources

- [Ubuntu — Download and Install](https://ubuntu.com/download)
- [Ubuntu — Try Ubuntu Desktop from a USB stick](https://ubuntu.com/os/docs/latest/tutorial/try-ubuntu-desktop/)
- [VirtualBox — Free Virtualization Software](https://www.virtualbox.org/)
- [WSL — Install the Windows Subsystem for Linux](https://learn.microsoft.com/en-us/windows/wsl/install)
- [WinGet — Install and manage applications](https://learn.microsoft.com/en-us/windows/package-manager/winget/)
- [Homebrew — macOS Package Manager](https://brew.sh/)
- [DistroWatch — Compare Linux Distributions](https://distrowatch.com/)
- Help forums: [Ask Ubuntu](https://askubuntu.com/), [Microsoft Q&A: Windows for home](https://learn.microsoft.com/en-us/answers/tags/824/windows-home/), [Apple Support Community](https://discussions.apple.com/)

## 🤝 Quest Completion Checklist

Run the final check in both worlds:

- [ ] `git --version` answers with a version number in your main world
- [ ] Your second world's name command (`cat /etc/os-release` on any Linux) names a different system from your own

### Portfolio Artifacts Created
- [ ] **OS Comparison Chart** — A strength and a weakness of Windows, macOS, and Linux
- [ ] **Platform Decision Document** — Your chosen OS with two reasons
- [ ] **A Second World Visited** — Through WSL, a VM, a cloud shell, a live USB or a borrowed computer

### Skills Demonstrated
- [ ] **Critical Evaluation** — Comparing platforms based on objective criteria
- [ ] **Self-Awareness** — Matching technology choices to personal goals
- [ ] **Safe Exploration** — Installing a tool and visiting a second OS without risking your files

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 0000 - Foundation & Init World]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[IT Fundamentals: Your Digital Awakening Quest]] · [[Character Selection: Choose Your IT Class]] **Unlocks:** [[Install Windows 11: Summon a Fresh World onto a Blank Drive]] · [[Hello Windows: Mastering the Windows Development Environment]] · [[Hello macOS: Setting Up the Apple Kingdom]] · [[Linux Fundamentals: Enter the Penguin's Domain]] **Sequel quests:** [[Hello Windows: Mastering the Windows Development Environment]] · [[Hello macOS: Setting Up the Apple Kingdom]] · [[Linux Fundamentals: Enter the Penguin's Domain]] **Parallel quests:** [[Character Selection: Choose Your IT Class]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]

