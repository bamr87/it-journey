---
title: 'IT Fundamentals: Your Digital Awakening Quest'
author: IT-Journey Team
description: 'Build core IT skills hands-on: file management, operating systems, networking basics, scripting, cloud, containers, and Git version control.'
excerpt: Learn the core principles of IT infrastructure, networking, and computing
preview: /images/previews/it-fundamentals.webp
date: '2023-11-25T14:12:43.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '0000'
difficulty: 🟢 Easy
estimated_time: 60-90 minutes
primary_technology: fundamentals
quest_type: main_quest
quest_series: Level 0000 Quest Line
quest_line: Foundation Path
quest_arc: Digital Awakening Arc
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/0000/hello-noob/
  - /quests/0000/begin-your-it-journey/
  unlocks_quests:
  - /quests/0000/os-selection/
skill_focus: fullstack
learning_style: hands-on
prerequisites:
  knowledge_requirements:
  - Basic computer operation (turning on, using mouse and keyboard)
  - Familiarity with using a web browser
  system_requirements:
  - Computer with internet access
  - Any operating system (Windows, macOS, or Linux)
  - Permission to install software (Python and Git; VirtualBox and Docker for the bonus steps)
  skill_level_indicators:
  - Absolute beginner with curiosity about how computers work
validation_criteria:
  completion_requirements:
  - Complete the five core chapters (files, operating system, networking, Python, scripting)
  - Demonstrate understanding of basic networking concepts
  - Successfully run basic commands on your operating system
  skill_demonstrations:
  - Can explain what an IP address and DNS are
  - Can navigate the file system and organize files
  knowledge_checks:
  - Understands the role of operating systems
  - Can describe the basics of networking (IP, DNS, DHCP)
rewards:
  badges:
  - 🏆 IT Foundations Badge
  - ⚡ Digital Literacy Achievement
  skills_unlocked:
  - 🛠️ Computer Architecture Awareness
  - 🎯 Networking Fundamentals
  progression_points: 75
  unlocks_features:
  - Access to OS Selection quest
  - Foundation for all technical quests
permalink: /quests/0000/it-fundamentals/
categories:
- Quests
- Init-World
- Foundation
tags:
- fundamentals
- it-basics
- '0000'
keywords:
  primary:
  - fundamentals
  secondary:
  - it-basics
  - '0000'
fmContentType: quest
draft: false
slug: fundamentals
layout: quest
verified:
  date: '2026-12-18'
  by: Claude Code session (commands run in a Linux sandbox)
  environment: 'linux (Ubuntu 24.04), bash 5.2; not run: macOS and Windows steps, GUI and sudo steps, the virtual machine, the cloud account, and the Docker containers (no engine)'
  versions:
    bash: 5.2.21
    python: 3.13.18
    requests: 2.34.2
    git: 2.43.0
    iproute2: 6.1.0
    nano: '7.2'
environment:
  os:
  - macos
  - windows
  - linux
  shell:
  - zsh
  - bash
  - powershell
  variables:
    project_dir: my-quest
---
*Welcome, aspiring IT adventurer! Before you can cast your first spells or build grand digital fortresses, you must understand the fundamental building blocks of the IT realm. This quest covers the essential skills every technology professional needs — from organizing files to understanding networks and cloud computing.*

## 🎯 Quest Objectives

### Primary Objectives (Required for Quest Completion)
- [ ] **Master Basic Computer Skills** — Organize files and navigate your operating system
- [ ] **Understand OS Fundamentals** — Explore system tools and practice basic commands
- [ ] **Learn Networking Basics** — Discover IP addresses, DNS, and home network configuration
- [ ] **Speak Your First Python** — Run a program that asks a question and answers back
- [ ] **Write Your First Script** — Create a simple automation script

### Secondary Objectives (Bonus Achievements)
- [ ] **Set Up a Virtual Machine** — Install a Linux VM using VirtualBox
- [ ] **Explore Cloud Computing** — Create a free cloud account and follow a guided Hello World quickstart
- [ ] **Create a Docker Container** — Pull and run your first container image
- [ ] **Guard Your Fortress** — Confirm malware protection is on and list the updates that are waiting
- [ ] **Configure Version Control** — Install Git and practice basic commands

### Mastery Indicators
- [ ] Can explain what an IP address, DNS, and DHCP do
- [ ] Can navigate the file system using command-line tools
- [ ] Can write a basic script to automate a simple task
- [ ] Understands the basics of virtualization and containers

## 🗺️ Quest Prerequisites

*Every adventurer must pack the right supplies before setting out. Gather these before you begin so no exercise leaves you stranded:*

- **A modern operating system** — Windows 10/11, macOS, or a Linux distribution. Any of them works for this quest.
- **Internet access** — for downloading tools, reaching cloud platforms, and a couple of online exercises.
- **Administrator / install rights** — Chapter 4 installs Python and Chapter 9 installs Git. The bonus steps install VirtualBox (Chapter 2) and Docker (Chapter 7). All four need permission to install software on your machine.
- **Free disk space** — the core chapters need almost none. The virtual machine bonus is the hungry one: the Ubuntu image is a download of about 6 GB, and Ubuntu's own requirements list 25 GB of disk and 6 GB of memory for the installed system.
- **A payment card, for the cloud bonus only** — expect Google Cloud and AWS to ask for one when you create an account, even though the Chapter 6 exercise stays inside their free tiers.

You need no experience: the sidebar lists the little this quest assumes you already know.

> 🧭 **No admin rights?** If you're on a locked-down school or work computer, you can still complete the file-management and networking-exploration chapters, and the Python chapter wherever Python is already installed. Save the VM and Docker secondary objectives for a machine you fully control.

## 🌍 Choose Your Adventure Platform

*The realm calls operating systems Worlds, and this quest works in three of them. Hands-on exercises are like spells and incantations: they're best learned by doing. So open the path for your world and find the two tools the chapters use: the terminal (your Spellbook) and a plain-text editor.*

The **Your Environment** panel at the top of this page can hide the steps written for the other worlds. If a step you need seems to be missing, open **Configure** there and choose **Show all paths**.

### 🍎 macOS Kingdom Path

<details markdown="1">
<summary>Click to expand macOS instructions</summary>

- **Open your Spellbook:** press `Cmd + Space`, type `Terminal` and press `Return`. The commands in this quest's `bash` blocks work there as written.
- **Write a file:** in the terminal, type `nano` and the file name (for example `nano notes.txt`), then type or paste your text. Press `Ctrl + O` and `Return` to save, then `Ctrl + X` to leave. The file lands in the folder your terminal is standing in. TextEdit works too, but only after you choose **Format → Make Plain Text**.
- **Python's name:** `python3`.

</details>

### 🪟 Windows Empire Path

<details markdown="1">
<summary>Click to expand Windows instructions</summary>

- **Open your Spellbook:** open the Start menu, type `PowerShell` and press `Enter`. The Windows commands in this quest are written for PowerShell.
- **Write a file:** use Notepad. In the save dialog set **Save as type** to **All files** and type the whole name, such as `greet.py`, so Notepad does not add `.txt` to it.
- **Python's name:** `python`. Wherever a shared step says `python3`, type `python`.
- **Your home folder:** `C:\Users\you`, with your own user name in place of `you`. PowerShell also answers to `~` and `$HOME` for it.

</details>

### 🐧 Linux Territory Path

<details markdown="1">
<summary>Click to expand Linux instructions</summary>

- **Open your Spellbook:** on Ubuntu press `Ctrl + Alt + T`, or search your applications menu for `Terminal`.
- **Write a file:** type `nano` and the file name (for example `nano notes.txt`), then type or paste your text. In most Linux terminals, paste is `Ctrl + Shift + V`. Press `Ctrl + O` and `Enter` to save, then `Ctrl + X` to leave. The file lands in the folder your terminal is standing in.
- **Python's name:** `python3`.
- **Commands that start with `sudo`** run as the administrator and ask for your password. Nothing appears on screen while you type it, and that is normal.

</details>

## 🧙‍♂️ Chapter 1: Basic Computer Skills

*A tidy Fortress is easier to defend. Before you cast anything, give your work a home.*

**Exercise:** organize your files and folders.

- Create a new folder structure on your computer. In your home folder make `projects`, inside it `my-quest`, and inside that `docs`, `scripts` and `images`. The later chapters save their files there.
- Organize your documents, images, and other files into these folders. To practice safely, copy two or three of your own documents into `docs` and a few pictures into `images`.
- You can build the folders with your file manager (File Explorer, Finder or Files). Prefer the terminal? Conjure the whole structure in one command.

**macOS and Linux:**

```bash
mkdir -p ~/projects/my-quest/{docs,scripts,images}
```

This creates `my-quest` with three sub-folders in one stroke: `~` is shorthand for your home folder, `-p` makes parent folders as needed, and the `{...}` brace expansion creates all three at once.

**Windows (PowerShell):**

```powershell
mkdir $HOME\projects\my-quest\docs, $HOME\projects\my-quest\scripts, $HOME\projects\my-quest\images
```

PowerShell has no brace expansion, so the three folders are spelled out with commas between them.

### ✅ Checkpoint

List the new folder. The command is the same in all three worlds:

```bash
ls ~/projects/my-quest
```

```text
docs  images  scripts
```

PowerShell shows the same three names, one per row.

## 🧙‍♂️ Chapter 2: Operating System Basics

*Every world keeps a control room where you can watch it work, and every world answers to a handful of typed incantations. Meet both.*

### 🔭 Tour Your System Tools

Open the two tools your world provides: one for settings, one for watching what is running.

- **Windows:** learn to navigate the Control Panel and Task Manager. Open the Start menu, type `Control Panel` and explore the different settings. Then press `Ctrl + Shift + Esc` to open Task Manager and familiarize yourself with tabs like Processes, Performance, and Services.
- **macOS:** open **System Settings** from the Apple menu and explore it. Then press `Cmd + Space`, type `Activity Monitor` and look through its CPU, Memory, Energy, Disk and Network tabs.
- **Linux (Ubuntu):** open **Settings** and explore it. Then search your applications menu for **System Monitor** and look through its Processes and Resources tabs.

Before you close the monitor, sort the list by memory and note which program uses the most right now.

### ⌨️ Practice Five Incantations

These five commands move you around the file system. They are the same on macOS, on Linux and inside a Linux virtual machine.

| Incantation | What it does |
| --- | --- |
| `pwd` | Prints the folder you are standing in ("print working directory") |
| `ls` | Lists what is in that folder |
| `cd` | Moves you into another folder ("change directory"); `cd ..` steps back out |
| `mkdir` | Makes a new folder |
| `rm` | Removes a file, for good |

> ⚠️ **Handle `rm` with care.** Unlike dragging a file to the trash, `rm` permanently deletes files — there is **no recycle bin** and no undo. Practice on throwaway files you created (like a test folder), and use `rm -i` to make the shell ask for confirmation before each deletion. Never run `rm -rf` on a path you don't fully understand.

Type these one line at a time. When `rm -i` asks its question, answer `y` and press `Enter`.

```bash
pwd
cd ~/projects/my-quest
ls
mkdir practice
cd practice
echo "delete me" > scrap.txt
ls
rm -i scrap.txt
ls
cd ..
rmdir practice
ls
```

Two helpers appear along the way. `echo "delete me" > scrap.txt` writes that text into a new file, so you have something safe to delete. `rmdir` removes a folder only when it is empty, so it can never take your files with it.

**Windows (PowerShell):** PowerShell answers to the same five words, and to `echo` and `rmdir` as well. One line differs: type `rm -Confirm scrap.txt` in place of `rm -i scrap.txt`, and PowerShell asks before it deletes.

### 🖥️ Bonus: Build a Virtual Machine

A virtual machine (VM) is a whole computer simulated in a window on your real one: a safe place to explore the Penguin's Domain without touching your own disk.

> ⚠️ **Check your supplies first.** This is the largest download in the quest (see the prerequisites), and the install takes a while. Everything happens inside the VirtualBox window: when Ubuntu's installer offers to erase the disk, it means the empty virtual disk VirtualBox just created, not the disk of your computer.

1. Use software like VirtualBox to create a virtual machine. Download it from the [VirtualBox downloads page](https://www.virtualbox.org/wiki/Downloads), choosing the package for your computer (Windows, macOS on Intel, macOS on Apple silicon, or Linux).
2. Download the Ubuntu ISO from the [Ubuntu Desktop download page](https://ubuntu.com/download/desktop). Pick **Intel or AMD 64-bit** for most PCs and Intel Macs, and **ARM 64-bit** for a Mac with Apple silicon.
3. In VirtualBox, create a new machine, point it at the `.iso` file you downloaded, and install Ubuntu on your virtual machine. The [VirtualBox User Manual](https://www.virtualbox.org/manual/) explains each screen.
4. Open the Terminal inside Ubuntu and practice the five incantations there.

### ✅ Checkpoint

Your practice session should read like this. The `$` stands for your prompt, and the lines without it are what the terminal answered:

```text
$ pwd
/home/you
$ cd ~/projects/my-quest
$ ls
docs  images  scripts
$ mkdir practice
$ cd practice
$ echo "delete me" > scrap.txt
$ ls
scrap.txt
$ rm -i scrap.txt
rm: remove regular file 'scrap.txt'? y
$ ls
$ cd ..
$ rmdir practice
$ ls
docs  images  scripts
```

The first answer is the folder your terminal starts in, usually your own home folder, so it will differ (on macOS it begins with `/Users/`). macOS also words the `rm` question a little differently. You can also name the program that was using the most memory on your machine.

## 🧙‍♂️ Chapter 3: Networking Fundamentals

*Roads and Trade Routes carry everything in the realm. Time to find your own address on them.*

### 🧭 Five Words Every Traveler Needs

- **IP address** — your machine's number on the network, such as `192.168.1.23`. Other machines use it to reach you.
- **Default gateway** — the address of your router, the door every message takes to leave your home network.
- **DHCP** — the router's service that hands each device an IP address when it joins, so you never set one by hand.
- **DNS** — the Cartographers' Guild: the service that turns a name like `it-journey.dev` into the IP address your computer needs.
- **NAT** — the trick that lets every device in your home share the single public address your internet provider gave the router.

**Exercise:** explore your home network. Find out your computer's IP address and default gateway. Open your terminal and run the command for your world.

### 🍎 Find Your Address on macOS

```bash
ipconfig getifaddr en0
ifconfig
netstat -nr | grep default
```

`ipconfig getifaddr en0` is the shortcut: it prints just your Wi-Fi IP (if it prints nothing, try `en1`). `ifconfig` lists everything. `netstat -nr` prints the routing table, and `grep default` keeps only the lines that name your gateway.

### 🪟 Find Your Address on Windows

In Command Prompt or PowerShell:

```powershell
ipconfig
```

Your IPv4 address is the `IPv4 Address` line; the gateway is `Default Gateway`. Read them under the adapter you are connected through, Wi-Fi or Ethernet.

### 🐧 Find Your Address on Linux

The first command lists your addresses; the second shows the gateway (the IP after `default via`):

```bash
ip addr show
ip route show
```

A trimmed sample of the two answers:

```text
1: lo: <LOOPBACK,UP,LOWER_UP> ...
    inet 127.0.0.1/8 scope host lo
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> ...
    inet 192.0.2.10/24 brd 192.0.2.255 scope global eth0
```

```text
default via 192.0.2.1 dev eth0
```

The addresses in this sample are placeholders from a range reserved for documentation, so yours will differ: home networks usually hand out addresses that begin with `192.168.` or `10.`, and your interface may be called `wlan0`, `enp3s0` or similar instead of `eth0`. Skip `lo` (that is Your Home Village, the machine talking to itself) and find the line that starts with `inet` under the other interface: the number before the `/` is your IP address. In the second answer, the number after `default via` is your gateway.

### 🚪 Visit Your Router

> ⚠️ **Look, don't touch.** Only sign in to a router you own or have permission to manage, and change nothing on this visit: one wrong setting can cut every device in the house off from the internet.

- Log into your router’s admin page by typing the default gateway IP (for example `192.168.1.1`) into your browser’s address bar. The sign-in name and password are often printed on a label on the router.
- Explore the settings and match them to the five words above. The DHCP page shows the range of addresses the router hands out, and the internet (or WAN) page shows the DNS servers it uses.
- Write your two numbers down. Create `network-notes.txt` in your `docs` folder, with one line for your IP address and one for your default gateway. With nano, that is `nano ~/projects/my-quest/docs/network-notes.txt`.

### ✅ Checkpoint

`cat` prints what a file holds:

```bash
cat ~/projects/my-quest/docs/network-notes.txt
```

```text
My IP address: 192.0.2.10
My default gateway: 192.0.2.1
```

Your file shows your own two numbers in place of these placeholders. You can also say, in a sentence each, what DHCP and DNS do.

## 🧙‍♂️ Chapter 4: Basic Programming with Python

*Python is the Sages' tongue: plain words that a machine obeys. Two lines are enough for a first spell.*

### 🧰 Install Python

> ⚠️ **Download only from the source.** Get Python from [python.org](https://www.python.org/downloads/) or your system's own store or package manager. Look-alike download sites are a favorite hiding place for the Plague (malware).

- **Windows:** download the **Python install manager** from [python.org](https://www.python.org/downloads/) and run it (the Microsoft Store offers the same tool). Then close PowerShell and open it again. The first time you run `python`, it may download the newest Python for you: let it finish. If you meet an older installer instead, check the box to add Python to your PATH.
- **macOS:** download the macOS installer from [python.org](https://www.python.org/downloads/) and run it.
- **Linux:** Python 3 is already part of Ubuntu and most other distributions, so there is nothing to install.

Verify the install by asking Python for its version (on Windows, type `python --version`):

```bash
python3 --version
```

```text
Python 3.13.18
```

Your number will differ. Any answer that begins with `Python 3.` will do.

### 🐍 Write a Greeting Spell

Move into your `scripts` folder first, so the file you are about to write lands there:

```bash
cd ~/projects/my-quest/scripts
```

Write a script that takes user input and prints a personalized greeting. Save this as `greet.py`:

```python
name = input("What is your name, adventurer? ")
print(f"Welcome to the IT realm, {name}! 🧙")
```

The first line asks a question and keeps your answer under the name `name`. The second prints a greeting with that answer dropped into the `{name}` slot.

Run it (on Windows, `python greet.py`). Type your name when it asks and press `Enter`.

```bash
python3 greet.py
```

If Python answers `can't open file`, your terminal is standing in a different folder from the script. Run `ls`: if `greet.py` is not listed, `cd` into the folder where you saved it.

### 🌦️ Bonus: Explore a Library

Fetch the current weather using a public endpoint that needs **no API key or sign-up**. A library is a Potion: code that someone else brewed, which gives your spell a new ability. First install the `requests` library with `pip`, Python's installer for libraries (on Windows, start the line with `python`):

```bash
python3 -m pip install requests
```

Calling pip through the interpreter (`-m pip`) makes sure the library lands in the same Python that runs your scripts. The last line pip prints begins with `Successfully installed`, or the first begins with `Requirement already satisfied` if the library was already there.

**If pip refuses with `error: externally-managed-environment`, or Python answers `No module named pip`:** Ubuntu, Debian and Homebrew protect the Python that the system itself depends on, and a fresh Ubuntu leaves pip out altogether. Do not use the `--break-system-packages` switch that the first message mentions. Give this project a private Python instead:

```bash
python3 -m venv ~/projects/my-quest/venv
~/projects/my-quest/venv/bin/python -m pip install requests
```

The first line builds a private copy of Python (a virtual environment) in a `venv` folder, and the second installs `requests` into it. From then on, run the weather script with `~/projects/my-quest/venv/bin/python` in place of `python3`. If the first line stops with a message about `ensurepip`, the message itself names the `apt install` command that adds the missing piece: run it with `sudo` in front, then try again.

Then, still in your `scripts` folder, save this as `weather.py`:

```python
import requests

# wttr.in is a free weather service — no API key required.
# "?format=3" returns one short line: place, sky, temperature.
response = requests.get("https://wttr.in/Tokyo?format=3")
print(response.text)
```

Run it (on Windows, `python weather.py`):

```bash
python3 weather.py
```

Try changing `Tokyo` in the URL to your own city, or delete the city name to let the service guess where you are from your internet address. You've just made your first program talk to the internet! 🌦️

### ✅ Checkpoint

`greet.py` asks, waits for you, and answers with the name you typed:

```text
What is your name, adventurer? Ada
Welcome to the IT realm, Ada! 🧙
```

If you took the bonus, `weather.py` prints one line shaped like this. The sky, the temperature and its unit depend on the day and on where you are:

```text
Tokyo: ☁️  +61°F
```

## 🧙‍♂️ Chapter 5: Scripting and Automation

*A script is a spell written down: a list of incantations the machine casts in order, as often as you ask.*

### 📜 A Bash Spell

This exercise is for macOS and Linux. On Windows, cast it inside your virtual machine, or skip ahead to the Batch spell.

Your scripts already have a home, the `scripts` folder from Chapter 1. Move into it:

```bash
cd ~/projects/my-quest/scripts
```

Save the script below there as `list_by_size.sh`.

```bash
#!/bin/bash
echo "Hello from your first Bash script!"
echo "Files in this directory, largest first:"
# -l = long listing, -S = sort by size, -h = human-readable sizes
ls -lSh
```

The first line tells the system which program reads the script. `echo` prints a line of text, and a line that starts with `#` is a note for human readers.

Make it runnable with `chmod +x`, then run it:

```bash
chmod +x list_by_size.sh
./list_by_size.sh
```

`chmod +x` marks the file as a program you may run, and `./` means "the file right here in this folder". If the answer is `Permission denied`, the `chmod` line was skipped.

### 🪟 A Batch Spell on Windows

Open Notepad, paste the script below, and save it as `hello.bat` in your `scripts` folder (choose "All Files" as the file type so it doesn't become `hello.bat.txt`). Double-click the file, or run it from PowerShell with `cd $HOME\projects\my-quest\scripts` and then `.\hello.bat`.

```batch
@echo off
echo Hello from your first Batch script!
echo The current date and time is: %date% %time%
echo Files in this folder:
dir /b
pause
```

`@echo off` stops Windows from repeating each command before it runs. `%date%` and `%time%` are filled in by Windows, `dir /b` lists the folder as bare names, and `pause` keeps the window open until you press a key.

### ✅ Checkpoint

`./list_by_size.sh` prints its greeting, then your files with the largest on top:

```text
Hello from your first Bash script!
Files in this directory, largest first:
total 12K
-rw-r--r-- 1 you you 220 Dec 18 18:59 weather.py
-rwxr-xr-x 1 you you 175 Dec 18 18:59 list_by_size.sh
-rw-r--r-- 1 you you  96 Dec 18 18:59 greet.py
```

Your user name and dates will differ, and `weather.py` is listed only if you took the Chapter 4 bonus. On Windows, `hello.bat` prints its greeting, the date and time, and the names of the files in the folder, then waits for a key.

## 🧙‍♂️ Chapter 6: Introduction to Cloud Computing

*The Digital Heavens are what mortals call the cloud: computers in someone else's data center that you rent by the hour and steer from a web browser.*

> ⚠️ **Guard your Treasury.** Both platforms have a free tier, but always check what counts as free before deploying — spinning down resources when you're done keeps your bill at zero. Expect to enter a payment card when you sign up: Google Cloud will not deploy anything until billing is enabled on your project.

**Exercise:** create a free account on a cloud platform like Google Cloud Platform (GCP) or AWS.

- Explore the dashboard and familiarize yourself with the interface.
- Follow a guided "Hello World" quickstart so the cloud stops being abstract. Pick one:
  - **Google Cloud Run** — deploy a sample container with the [Cloud Run quickstart](https://cloud.google.com/run/docs/quickstarts/deploy-container). On your own machine you can start the CLI with `gcloud init` after installing the [gcloud CLI](https://cloud.google.com/sdk/docs/install).
  - **AWS CloudShell** — open a free browser terminal already signed in to your account from the [CloudShell guide](https://docs.aws.amazon.com/cloudshell/latest/userguide/getting-started.html); run `aws --version` to confirm you're talking to AWS.
- When you finish, delete what you created. The quickstart you followed says how.

For the full ritual, with an account locked down properly, continue later with the [Hello Cloud quest](/quests/0000/hello-cloud/).

### ✅ Checkpoint

- **Google Cloud Run:** the quickstart ends by giving your service a public web address. Open it in your browser and the sample page loads.
- **AWS CloudShell:** `aws --version` answers with a single line that begins with `aws-cli/`.

## 🧙‍♂️ Chapter 7: Virtualization and Containers

*The virtual machine from Chapter 2 simulates a whole computer, operating system included. A container is lighter: it borrows the operating system that is already running and wraps one program together with everything that program needs. The realm calls containers Summoning Circles, because whatever is summoned inside behaves the same in every world.*

**Exercise:** create a Docker container.

Install Docker on your machine first. It is a large install and needs administrator rights.

- **Windows and macOS:** [Docker Desktop](https://www.docker.com/products/docker-desktop/) is the easiest way. Install it, then start it and wait until it reports that it is running.
- **Linux:** follow [Docker's install guide](https://docs.docker.com/engine/install/) for your distribution. Put `sudo` in front of every `docker` command below, unless you also complete Docker's optional [post-install steps](https://docs.docker.com/engine/install/linux-postinstall/).

Confirm it works with `docker --version`:

```bash
docker --version
```

```text
Docker version 29.9.3, build 5457199
```

Your version will differ. For a deeper dive later, see the [Frontend Docker quest](/quests/0100/frontend-docker/).

**Run your very first container.** This pulls the image and prints a welcome message, then exits:

```bash
docker run hello-world
```

The first time, Docker downloads the image, so a few progress lines come first. Then the container prints its message, which begins like this (quoted from the image's page on Docker Hub):

```text
Hello from Docker!
This message shows that your installation appears to be working correctly.
```

If Docker answers instead that it failed to connect to the Docker API, the engine is not running: start Docker Desktop, wait until it is ready, and try again.

**Run a real web server** you can visit in your browser. This starts the `nginx` web server and maps it to port 8080 on your computer:

```bash
docker run -d -p 8080:80 --name my-web nginx
```

Three switches do the work. `-d` runs the container in the background and prints its ID, a long line of letters and digits. `-p 8080:80` opens City Gate 8080 on your computer and connects it to gate 80 inside the container. `--name my-web` gives the container a name to use in the next commands.

Now open **<http://localhost:8080>** in your browser — you'll see the nginx welcome page being served from inside the container. 🎉

**Stop and clean up** when you're done:

```bash
docker stop my-web
docker rm my-web
```

`stop` shuts the container down, and `rm` deletes the stopped container. The downloaded `nginx` image stays on your disk, ready for next time.

### ✅ Checkpoint

- `docker run hello-world` ends with the message that begins `Hello from Docker!`.
- While `my-web` runs, <http://localhost:8080> shows the nginx welcome page. After `docker stop my-web`, the same address no longer answers.

## 🧙‍♂️ Chapter 8: Basic System Security

*Wards beat cures. The Plague (malware) gets in through unpatched systems and careless downloads, so this chapter checks two wards: your scanner and your updates.*

### 🛡️ Check Your Plague Wards

**Exercise:** install and use an antivirus software. Most systems already carry one, so start there.

- **Windows:** antivirus is built in. Open the Start menu, type `Windows Security`, and choose **Virus & threat protection**. Perform a full system scan: under **Scan options**, pick **Full scan** and start it (it can run in the background for an hour or more). Then explore the settings on the same page and confirm that real-time protection is on.
- **macOS:** malware protection is built into the system and runs on its own, with no scan button to press. Your part is the update check below.
- **Linux:** Ubuntu ships without an antivirus scanner. Its main ward is the stream of security updates you check next.

If you install a different antivirus, explore its settings and schedule regular scans.

**Exercise:** check your system for pending updates. Outdated software is one of the most common ways attackers break in — patching closes known holes before someone walks through them. See what's waiting to be updated on your world.

### 🍎 Pending Updates on macOS

List available system updates. `-l` means "list", so nothing is installed:

```bash
softwareupdate -l
```

### 🪟 Pending Updates on Windows

> ⚠️ `winget upgrade --all` **installs every available upgrade immediately** — it is not a preview. Run plain `winget upgrade` to review the list, then add `--all` only when you're ready to apply them all.

In PowerShell, list what's upgradable first (review before installing):

```powershell
winget upgrade
```

### 🐧 Pending Updates on Linux

On Debian or Ubuntu, refresh the package list, then see what can be upgraded. `sudo apt update` only refreshes the list of what is available; it installs nothing.

```bash
sudo apt update
apt list --upgradable
```

The answer is one line per package, like these two from a longer list:

```text
Listing... Done
bsdutils/noble-updates,noble-security 1:2.39.3-9ubuntu6.7 amd64 [upgradable from: 1:2.39.3-9ubuntu6.6]
tmux/noble-updates 3.4-1ubuntu0.3 amd64 [upgradable from: 3.4-1ubuntu0.2]
```

Each line names a package, the new version, and after `upgradable from` the version you have now. Your list will be different, and a system that is fully up to date prints only the `Listing... Done` line.

### ✅ Checkpoint

You can answer two questions about your own machine: is malware protection switched on, and how many updates are waiting? On Linux, every line after `Listing... Done` is one waiting update.

## 🧙‍♂️ Chapter 9: Version Control with Git

*Git is the realm's school of time magic. It keeps a Chronicle of your project: every saved moment, in order, each one a single command away.*

**Exercise:** set up Git and practice basic commands.

Install Git from [git-scm.com/downloads](https://git-scm.com/downloads). That page lists every option; the short version:

- **Windows:** download the installer from that page, run it and accept its suggested settings. Then close PowerShell and open it again.
- **macOS:** type `git --version` in the terminal. If Git is missing, macOS offers to install its command line developer tools, which include Git: accept.
- **Linux:** on Debian or Ubuntu, run `sudo apt install git`.

Then confirm it's ready with `git --version`:

```bash
git --version
```

```text
git version 2.43.0
```

Create your first repository and make your first commit. Run these one at a time, with your own name and email address in the second and third lines:

```bash
cd ~/projects
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git init my-repo
cd my-repo
echo "# My first repo" > README.md
git add .
git commit -m "first commit"
```

The two `git config` lines set your identity — Git refuses to commit without them on a fresh install — and `--global` saves it for every repository on this computer. `git init` creates the repo, `git add .` stages your new file (the `.` means "everything in this folder"), and `git commit` records a snapshot with the message that follows `-m`. `git init` may also print several lines that start with `hint:` about branch names. They are advice, not an error.

Run `git log` to see your commit in the project's history. 🎉 The checkpoint below shows what to expect.

Now clone an existing repository from GitHub and explore its contents. Step back out of `my-repo` first, so the copy does not land inside it:

```bash
cd ~/projects
git clone --depth 1 https://github.com/bamr87/it-journey.git
ls it-journey
```

`--depth 1` downloads only the newest snapshot instead of the whole history. For this repository, the source of the site you are reading, that was a download of about 75 MB instead of more than 500 MB when this quest was last checked. The copy takes about 175 MB on your disk, and you can delete the `it-journey` folder with your file manager whenever you like.

**Want to go deeper?** This is just the spark — the dedicated [Git Basics quest](/quests/0000/git-basics/) walks you through version control end-to-end.

### ✅ Checkpoint

Your Chronicle holds one entry:

```bash
cd ~/projects/my-repo
git log
```

```text
commit c833d8b1e4d7cb7191e8a84b20a3411dbf7dc39b (HEAD -> master)
Author: Your Name <you@example.com>
Date:   Fri Dec 18 18:59:47 2026 +0000

    first commit
```

The long commit ID, the name, the email address and the date will be your own, and the branch may be called `main` instead of `master`. If you cloned the repository too, your `projects` folder now holds three projects:

```bash
ls ~/projects
```

```text
it-journey  my-quest  my-repo
```

## 🎮 Mastery Challenges

*Three trials that combine what the chapters taught. Complete at least one.*

### 🟢 Novice Challenge: The Dated Chest

**Objective**: Write a Bash script that makes a folder named for today's date, then lists the current folder to show it. (Bash only: on Windows, use your virtual machine or pick another challenge.)

**Requirements**:
- [ ] Saved in your `scripts` folder as `dated_chest.sh` and made runnable
- [ ] Creates a folder such as `chest-2026-12-18`
- [ ] Lists the current folder so the new chest shows up
- [ ] Can run twice on the same day without an error

**Hint**: Bash replaces `$(date +%F)` with today's date, so `mkdir -p "chest-$(date +%F)"` does most of the work.

**Validation**: `./dated_chest.sh` prints a listing that includes a folder named `chest-` followed by today's date, both the first and the second time you run it.

### 🟡 Intermediate Challenge: The Name on the Gate

**Objective**: Write a Python script that asks for your name, then tells you what your computer is called on the network.

**Requirements**:
- [ ] Saved in your `scripts` folder as `gate_name.py`
- [ ] Asks for a name with `input()`, the way `greet.py` does
- [ ] Prints one sentence that contains that name and the computer's hostname

**Hint**: Python already knows the hostname, with nothing to install. Put `import socket` on the first line, then use `socket.gethostname()`.

**Validation**: Run your script, then type `hostname` in the same terminal. The computer name in your script's sentence matches the one `hostname` prints.

### 🔴 Advanced Challenge: Chronicle Your Spells

**Objective**: Put your `scripts` folder under version control and record two Chronicle Entries.

**Requirements**:
- [ ] `git init` run inside your `scripts` folder
- [ ] A first commit that holds every script in the folder
- [ ] A change to one script (a new `echo` line, for example), recorded as a second commit

**Validation**: `git log --oneline` shows one line per commit. It prints exactly two lines, with your second commit on top.

## 🗺️ Next Steps in Your Journey

These exercises are your first steps. As you complete each one, you'll build a strong foundation in IT. Remember, the key is to practice regularly and keep challenging yourself with more complex tasks as you grow. Happy learning! 🌟💻🔧

Each taste in this quest has a full quest behind it:

- **Liked comparing the Worlds?** [OS Selection](/quests/0000/os-selection/) helps you choose one to master.
- **Liked the Spellbook?** [Terminal Fundamentals](/quests/0000/terminal-fundamentals/) teaches command-line navigation in depth.
- **Liked the Digital Heavens?** [Hello Cloud](/quests/0000/hello-cloud/) sets up a cloud account the careful way.
- **Liked the Chronicle?** [Git Basics](/quests/0000/git-basics/) covers commits, branches and the everyday workflow.

## 📚 Resources

- [CompTIA Tech+ Certification](https://www.comptia.org/en-us/certifications/tech/) — the entry-level certification that replaced CompTIA IT Fundamentals
- [Cisco Networking Academy](https://www.netacad.com/)
- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [Docker Getting Started Guide](https://docs.docker.com/get-started/)
- [Git Official Documentation](https://git-scm.com/doc)
- [VirtualBox User Manual](https://www.virtualbox.org/manual/)

## 🤝 Quest Completion Checklist

Run the final check. Your `scripts` folder holds the spells you wrote:

```bash
ls ~/projects/my-quest/scripts
```

```text
greet.py  list_by_size.sh  weather.py
```

`weather.py` is there only if you took the Chapter 4 bonus, Windows adventurers see `hello.bat` in place of `list_by_size.sh`, and anything you made for the Mastery Challenges is listed too.

### Portfolio Artifacts Created
- [ ] **Organized File System** — Well-structured folder hierarchy on your computer
- [ ] **First Script** — A working Bash or Batch script that automates a task
- [ ] **Network Notes** — Documentation of your home network configuration

### Skills Demonstrated
- [ ] **File Management** — Creating, organizing, and navigating directories
- [ ] **System Exploration** — Using OS tools like Task Manager or System Monitor
- [ ] **Networking Awareness** — Finding IP addresses and understanding router settings
- [ ] **Scripting Basics** — Writing and executing simple automation scripts
- [ ] **Mastery** — At least one Mastery Challenge completed

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 0000 - Foundation & Init World]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[Hello n00b: Your First Steps into the IT Journey]] · [[Begin Your IT Journey: Survey the Realm]] **Unlocks:** [[OS Selection: Choose Your Realm of Power]] **Sequel quests:** [[OS Selection: Choose Your Realm of Power]] **Parallel quests:** [[Begin Your IT Journey: Survey the Realm]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]

