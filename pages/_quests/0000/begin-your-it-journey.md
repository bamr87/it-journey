---
title: 'Begin Your IT Journey: Survey the Realm'
author: IT-Journey Team
description: 'Survey the major IT domains, from development to cloud and security, pick the specialization that fits you, and chart your first learning plan.'
excerpt: Start your adventure with the essential skills and mindset for IT success
preview: /images/previews/begin-your-it-journey.webp
date: '2023-11-25T14:12:43.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '0000'
difficulty: 🟢 Easy
estimated_time: 30-45 minutes
primary_technology: getting-started
quest_type: main_quest
quest_series: Level 0000 Quest Line
quest_line: Foundation Path
quest_arc: Digital Awakening Arc
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/0000/hello-noob/
  - /quests/0000/it-fundamentals/
  unlocks_quests:
  - /quests/0000/character-building/
  - /quests/0000/character-selection/
skill_focus: fullstack
learning_style: hands-on
prerequisites:
  knowledge_requirements:
  - Basic computer operation (web browsing, file management)
  - Curiosity about technology and willingness to learn
  system_requirements:
  - Computer with internet access
  - Web browser
  - A terminal with Bash and Python 3 for the first-script chapter (PowerShell and Python on Windows)
  - A plain-text editor such as nano, Notepad or VS Code
  skill_level_indicators:
  - Absolute beginner with no prior IT experience
validation_criteria:
  completion_requirements:
  - Identify at least one IT career path of interest
  - Understand the fundamental areas of IT
  - Create a basic learning plan
  skill_demonstrations:
  - Can describe the major IT specialization areas
  - Can articulate personal learning goals
  knowledge_checks:
  - Understands the difference between development, infrastructure, and security
  - Can explain why continuous learning matters in IT
rewards:
  badges:
  - 🏆 Journey Initiate Badge
  - ⚡ IT Awareness Achievement
  skills_unlocked:
  - 🛠️ Career Path Awareness
  - 🎯 Goal Setting Foundation
  progression_points: 50
  unlocks_features:
  - Access to Character Building quest
  - Access to specialization selection
permalink: /quests/0000/begin-your-it-journey/
categories:
- Quests
- Init-World
- Career-Development
tags:
- getting-started
- beginner
- '0000'
keywords:
  primary:
  - getting-started
  secondary:
  - beginner
  - '0000'
fmContentType: quest
draft: false
slug: journey
layout: quest
verified:
  date: '2026-12-18'
  by: Claude Code session (commands run in a Linux sandbox)
  environment: linux (Ubuntu 24.04), bash 5.2 and zsh 5.9, files written in nano 7.2; macOS and Windows steps and the account sign-up not run
  versions:
    bash: 5.2.21
    python: 3.13.18
    nano: '7.2'
    zsh: '5.9'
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
    project_dir: first-spells
---
*Welcome, brave newcomer, to the threshold of the IT realm! Every legendary wizard, architect, and guardian began exactly where you stand now — with curiosity as their compass and determination as their shield. This quest will illuminate the vast landscape of Information Technology and help you chart your first steps.*

## 🎯 Quest Objectives

### Primary Objectives (Required for Quest Completion)
- [ ] **Survey the IT Landscape** — Understand the major domains of information technology
- [ ] **Identify Your Path** — Discover which IT specialization resonates with your interests
- [ ] **Learn the Apprenticeship Pattern** — See how every path runs from fundamentals to tools to real projects
- [ ] **Create Your Learning Plan** — Set initial goals and chart your progression

### Secondary Objectives (Bonus Achievements)
- [ ] **Write Your First Script** — Automate a simple task on your computer
- [ ] **Join a Community** — Sign up for Stack Overflow, GitHub, or a tech forum

### Mastery Indicators
- [ ] Can describe the major IT career paths and their focuses
- [ ] Can explain why continuous learning is essential in technology
- [ ] Has a written learning plan with specific short-term goals
- [ ] Feels confident about the direction of their IT journey

## 🗺️ Quest Prerequisites

Chapters 1, 2 and 4 need only a browser and somewhere to write. Chapter 3, where you cast your first script, also needs three tools: a **terminal** that understands **Bash** commands, **Python 3**, and a **plain-text editor**. A terminal is a window where you type commands and the computer answers in text, and Bash is the most common language for those commands. Most Linux systems carry all three already. macOS and Windows may need a small install first, and your platform path in the next section covers it.

Never opened a terminal? The next section shows how on your machine. Once one is open, check your tools: type each command and press `Enter`.

```bash
bash --version
```

```text
GNU bash, version 5.2.21(1)-release (x86_64-pc-linux-gnu)
```

```bash
python3 --version
```

```text
Python 3.13.18
```

Your version numbers will differ, and Bash prints a few more lines after its first one. Any Bash works, and so does any Python from 3.6 up. On Windows PowerShell, skip these two checks and use the one in the Windows path.

Want a gentler warm-up first? [Bashcrawl Entrance](/quests/0000/entrance/) teaches your first terminal commands as a dungeon crawl, and [Terminal Fundamentals](/quests/0000/terminal-fundamentals/) goes deeper. Both are optional: this quest explains every command it uses.

## 🌍 Choose Your Adventure Platform

*Opening a terminal, pasting into it and getting the tools all differ by system, so follow the path that matches your machine. The environment control at the top of the page hides the others. Every path ends in the same place: a terminal standing in a new folder named `first-spells`. Leave it open. You will return to it in Chapter 3.*

### 🍎 macOS Kingdom Path

<details markdown="1">
<summary>Click to expand macOS instructions</summary>

**Open a terminal.** Press `Cmd + Space`, type `Terminal`, and press `Return`.

**Make a folder for your spells and step into it.** Type each line and press `Return` after it:

```bash
mkdir -p ~/first-spells
cd ~/first-spells
```

`mkdir` makes a new folder, which terminals call a *directory*, and `cd` moves you into it. The `-p` keeps `mkdir` from complaining if the folder is already there. `~` is shorthand for your home folder, so the new folder is `/Users/you/first-spells`, with your own user name in place of `you`. Neither command prints anything: in a terminal, silence usually means success.

**Check your tools.** Run the two checks from Quest Prerequisites above.

**macOS-Specific Notes:**
- Paste into the terminal with `Cmd + V`.
- The program that reads your commands is called a *shell*. On a Mac it is zsh, a close relative of Bash. Every command in this quest works in it unchanged, and Bash itself is built in.
- The first time you run `python3`, macOS may offer to install its command line developer tools. Accept, because they include Python 3.
- `nano`, the editor Chapter 3 uses, is built in. Its shortcuts use the `Control` key, not `Cmd`.

</details>

### 🪟 Windows Empire Path

<details markdown="1">
<summary>Click to expand Windows instructions</summary>

**Open a terminal.** Press the `Windows` key, type `PowerShell`, and press `Enter`.

**Make a folder for your spells and step into it.** Type each line and press `Enter` after it:

```powershell
mkdir $HOME\first-spells
cd $HOME\first-spells
```

`mkdir` makes a new folder, which terminals call a *directory*, and `cd` moves you into it. `$HOME` is PowerShell's name for your home folder, so the new folder is `C:\Users\you\first-spells`, with your own user name in place of `you`.

**Check your tools.** On Windows, Python usually answers to `python` or `py` instead of `python3`:

```powershell
python --version
```

If no version number comes back, try `py --version`. If that fails too, install Python by following [Using Python on Windows](https://docs.python.org/3/using/windows.html), then close and reopen PowerShell.

**Windows-Specific Notes:**
- Paste into PowerShell with `Ctrl + V`.
- PowerShell casts the Python spell but not the Bash one, and it has no `nano`. Where Chapter 3 says `nano hello.py`, type `notepad hello.py`, let Notepad create the file if it asks, and save with `Ctrl + S`.
- The Bash spell needs a Bash terminal. [Git for Windows](https://git-scm.com/install/windows) adds one named **Git Bash**, with `nano` included. Open Git Bash and Chapter 3 works there as written. If you already use WSL (Windows Subsystem for Linux, a Linux system that runs inside Windows), open it, switch the environment control to Linux and follow that path instead.
- Nothing to install today? Cast only the Python spell. One spell completes the objective.

</details>

### 🐧 Linux Territory Path

<details markdown="1">
<summary>Click to expand Linux instructions</summary>

**Open a terminal.** On Ubuntu and many other desktops, press `Ctrl + Alt + T`. Otherwise open your applications menu and search for `Terminal`.

**Make a folder for your spells and step into it.** Type each line and press `Enter` after it:

```bash
mkdir -p ~/first-spells
cd ~/first-spells
```

`mkdir` makes a new folder, which terminals call a *directory*, and `cd` moves you into it. The `-p` keeps `mkdir` from complaining if the folder is already there. `~` is shorthand for your home folder, so the new folder is `/home/you/first-spells`, with your own user name in place of `you`. Neither command prints anything: in a terminal, silence usually means success.

**Check your tools.** Run the two checks from Quest Prerequisites above.

**Linux-Specific Notes:**
- Paste into the terminal with `Ctrl + Shift + V`. Plain `Ctrl + V` does not paste in most Linux terminals.
- Bash, Python 3 and `nano` come with most distributions. If one is missing on Ubuntu or Debian, install it with `sudo apt install python3` or `sudo apt install nano`. `sudo` runs one command as the administrator and asks for your password first.

</details>

## 🗺️ Chapter 1: Forge Your IT Career Map

*Before you can chart a learning plan, you need a map of the realm. This chapter hands you three: a starter map of the whole journey, a table of the paths you can take, and one path walked end to end.*

### 🧭 Your Starter Map

Ah, embarking on your IT adventure, are we? Fantastic! To become an IT wizard, you'll need to gather your tools and learn the incantations (or, in our world, the technologies and languages). Here's your starter map:

1. **Choose Your Path**: IT is a realm with many paths - development, system administration, network engineering, security, and cloud technologies, to name a few. Reflect on what excites you most. Do you enjoy creating things (development)? Solving puzzles (security)? Building and maintaining systems (system admin or network engineer)? Or perhaps you're drawn to the vast skies of cloud technologies?

2. **Learn the Basics**: Before you can cast complex spells, you need to understand the fundamentals. This includes basic computer literacy, understanding how operating systems work (like Windows, Linux), and getting familiar with networking concepts.

3. **Select Your First Language**: In the realm of development, learning a programming language is crucial. Python is a great starter—it's like the "Lumos" spell of programming languages, illuminating the path ahead. If you're leaning towards web development, HTML, CSS, and JavaScript are your basic trifecta.

4. **Hands-On Practice**: Set up your own laboratory (or in our world, a computer lab). Experiment, build small projects, or set up a network at home. Real-world experience is like the potion-making of IT—you learn a lot from practical experimentation.

5. **Explore the Clouds**: For an aspiring cloud wizard, understanding cloud platforms (computers and services you rent over the internet) like Google Cloud Platform (GCP) or Azure is essential. Start with the basics of cloud computing, then dive into one of these platforms. They often offer free tiers or trial periods, so you can practice without turning your gold into lead (spending money).

6. **Seek Knowledge and Companions**: Read books, follow online tutorials, and join communities. Wizards don't learn everything in isolation; they're part of guilds and communities. Sites like Stack Overflow, GitHub, or community forums can be your guild.

7. **Embark on Quests**: Apply your skills in real-world scenarios. This could be as simple as automating a task on your computer, contributing to an open-source project, or helping a non-profit with their IT needs.

8. **Never Stop Learning**: The IT realm is ever-changing. New technologies are like new lands to explore. Keep your curiosity alive, and continue learning.

Remember, every great wizard started as an apprentice. Mistakes are part of the journey—they're like misfired spells; you learn from them. Most importantly, have fun on your quest. The IT world is vast and full of wonders. Ready your wand, and off you go! 🌟💻📚

### ⚔️ The Paths of the Realm

Every path in the realm has its own apprenticeship, but they all follow the same approach: learn the fundamentals, pick your tools, then practice on real projects. The table below shows how each path leads to real-world roles and the first skills worth gathering. Find the row that excites you most — that's your direction.

| Path | Sample Roles | First Skills to Gather |
|---|---|---|
| **Development** | Web Developer, Software Engineer, Mobile Dev | Python or JavaScript, Git, HTML/CSS |
| **Systems / Sysadmin** | System Administrator, DevOps Engineer | Linux, Bash scripting, networking basics |
| **Security** | Security Analyst, Penetration Tester | Networking, Linux, the security mindset |
| **Cloud** | Cloud Engineer, Solutions Architect | One cloud platform (AWS, Azure or Google Cloud), Linux, automation |
| **Networking** | Network Engineer, Network Admin | TCP/IP, DNS, routing & switching concepts |

If half the words in this table are new to you, good. They are the names of things you will learn along the way, not things you need to know today.

### 🏰 A Worked Example: Walking the Systems Builder Path

To show you what an apprenticeship looks like, let's walk one path end-to-end — the *systems builder*. As you read it, notice the pattern; a developer, a security guardian, or a cloud wizard would chart a nearly identical course with their own tools swapped in. (Use the [Developer Roadmaps](https://roadmap.sh/) to trace your chosen path the same way.)

Ah, a systems builder! Crafting robust and efficient systems is akin to constructing magical fortresses and intricate contraptions in our fantastical IT realm. Here's how you can start your journey as a system architect:

1. **Understand the Fundamentals**: Before you start building, you need to understand the basics of computer systems. This includes hardware components, operating systems, and networking. It's like learning the foundation of castle-building before creating your own fortress.

2. **Learn About Operating Systems**: Get comfortable with different operating systems, especially Linux, as it's widely used in server environments. Think of Linux as an arcane language that, once mastered, can control the systems that run the world's servers.

3. **Dive into Networking**: Systems don't exist in isolation; they communicate with each other. Learn about network protocols, IP addresses, DNS, and firewalls. It's like understanding the ley lines and teleportation spells that connect different locations in a magical world.

4. **Study System Architecture**: Learn how to design scalable, reliable, and efficient systems. This involves understanding concepts like load balancing, redundancy, and disaster recovery. Imagine designing a fortress that can withstand sieges and natural calamities.

5. **Scripting and Automation**: Learn a scripting language like Python or Bash. Automating routine tasks is like having a spell to do your bidding – it saves time and reduces errors.

6. **Explore Virtualization and Containers**: Technologies like Docker and Kubernetes are revolutionizing how systems are built and deployed. They allow you to encapsulate your applications in containers, making them portable and easy to deploy, much like creating self-contained magical artifacts that can be invoked anywhere.

7. **Practice, Practice, Practice**: Build your own projects. Set up a home lab, create a network, or build a small server. Each project is a step towards mastering system building.

8. **Cloud Platforms Knowledge**: Understanding cloud services like AWS, Azure, or GCP is crucial, as many systems now leverage cloud infrastructure. It's like learning to harness the power of the clouds to augment your terrestrial creations.

9. **Security Mindset**: Always consider security in your designs. Protecting your systems from intruders is as essential as a fortress's walls and moats.

10. **Stay Curious and Updated**: The field of system building is constantly evolving. Keep learning about new technologies and best practices. Your quest for knowledge is never-ending.

Remember, becoming a master system builder is a journey of continuous learning and practice. Each challenge you encounter is a puzzle to be solved, adding to your expertise and wisdom. Happy building! 🏰💾🔧

That's the pattern: fundamentals first, then tools, then real projects, with security and curiosity woven throughout. If you chose a different path, swap in the tools from the career-map table above and follow the same pattern — the steps map onto every specialization in the realm.

### ✅ Checkpoint

This chapter has no command to run, so its checkpoint is a sentence. Finish it, out loud or on paper:

> I am heading toward the **(path)** path because **(reason)**, and the first skill I will gather is **(skill)**.

The path is a row of the table, and the skill comes from that row. Can't choose yet? Pick the row you are most curious about. The choice is yours to change, and Chapter 2 gives it a home.

## 📝 Chapter 2: Create Your Learning Plan

This is the heart of your quest. Copy the template below into a note, a document, or a `learning-plan.md` file, then fill in each blank. A plan you can actually read back to yourself is worth more than a hundred good intentions.

```markdown
# My IT Learning Plan

- **My goal (why I'm here):** _______________________________________
- **My chosen path:** ___________ (Development / Systems / Security / Cloud / Networking)
- **3 skills I'll learn first:**
  1. _______________________________________
  2. _______________________________________
  3. _______________________________________
- **First quest I'll tackle next:** _______________________________________
- **Target date for my first skill:** ______ / ______ / ______
```

The `#`, `-` and `**` marks are Markdown, a plain-text way to write headings, lists and bold text. Leave them in. For the *first quest* line, [Character Building](/quests/0000/character-building/) continues the main story, and Next Steps near the end of this page suggests others.

Keep this file somewhere you'll see it. You'll revisit and grow it as you progress through the realm.

### ✅ Checkpoint

Read your plan back to yourself. It is ready when you can tick every line:

- [ ] The goal says why you are here, in your own words
- [ ] The path is one of the five from Chapter 1
- [ ] Three first skills are listed
- [ ] The next quest is named
- [ ] The target date is a real date

## 🪄 Chapter 3: Cast Your First Script

Every wizard remembers their first spell. Yours automates a tiny, real task — greeting the world and stamping it with the current date. A **script** is a plain-text file of instructions that the computer carries out from top to bottom. You will write the same spell in two languages: Bash, the language of the terminal itself, and Python, a general-purpose programming language. Cast both if you can. One is enough for the objective.

### 🧭 Step 1: Stand in Your Spell Folder

Go to the terminal you opened in Choose Your Adventure Platform, or open a new one, and run:

```bash
cd ~/first-spells
pwd
```

`pwd` prints the folder your terminal is standing in:

```text
/home/you/first-spells
```

Your path shows your own user name, and it starts with `/Users/` on macOS or `C:\Users\` in Windows PowerShell. Every file you create in this chapter is saved in this folder, because that is where the terminal is standing. If `cd` answers that the folder does not exist, go back to your platform path and make it first.

### 📜 Step 2: Write the Bash Spell

In Windows PowerShell, skip to Step 3: this step needs a Bash terminal such as Git Bash.

**Open a new file.** Type `nano hello.sh` and press `Enter`. nano is a small text editor that lives inside the terminal, and it opens an empty file with that name. The two rows at the bottom list its shortcuts, where `^` stands for the `Ctrl` key.

**Write the spell.** Type these two lines exactly as shown, or paste them:

```bash
#!/usr/bin/env bash
echo "Hello, IT realm! My journey begins on $(date)."
```

**Save and leave.** Press `Ctrl + O` (the letter O). nano shows the file name; press `Enter` to confirm it, and nano answers `[ Wrote 2 lines ]`. Then press `Ctrl + X` to leave nano.

Prefer a graphical editor such as VS Code? Paste the same lines there and save the file as `hello.sh` inside your `first-spells` folder. If you use macOS TextEdit, first choose **Format → Make Plain Text**, or it saves unusable rich text.

**Cast it.** Hand the file to Bash:

```bash
bash hello.sh
```

```text
Hello, IT realm! My journey begins on Fri Dec 18 18:37:19 UTC 2026.
```

The date and time are your own, so that part will differ, and its layout follows your system's language settings. Got an error instead? Open the file again with `nano hello.sh` and compare it with the two lines above, character by character.

Here is what the spell says. The first line names the program that should run the file. `echo` prints the text in quotes, and `$(date)` runs the `date` command and drops its answer into the sentence.

### 🐍 Step 3: Write the Python Spell

Same ritual, new language. Type `nano hello.py` and press `Enter` to open a new file named `hello.py`, then type or paste:

```python
from datetime import date
print(f"Hello, IT realm! My journey begins on {date.today()}.")
```

Save with `Ctrl + O` and `Enter`, leave with `Ctrl + X`, and cast it:

```bash
python3 hello.py
```

```text
Hello, IT realm! My journey begins on 2026-12-18.
```

Again, the date is your own. The first line borrows Python's built-in date tool. `print` writes the sentence, and the `f` in front of the quote marks makes it an *f-string*: Python replaces `{date.today()}` with today's date.

> On Windows, use `python hello.py` or `py hello.py` if `python3` isn't recognized. In PowerShell, open the file with `notepad hello.py` in place of `nano`.

### ✅ Checkpoint

List what is in your spell folder:

```bash
ls
```

```text
hello.py  hello.sh
```

You should see one file for each spell you wrote, and each one answered with a greeting when you cast it. That's it — you just made the computer do your bidding. Trivial today, but it's the same idea behind every automation spell you'll ever cast. 🪄

If a spell answers with an error ending in `No such file or directory`, the file is not in the folder your terminal is standing in. Run `pwd` and `ls` to see where you are and what is there. In the wrong folder? Run `cd ~/first-spells`. File missing? Save it again, into that folder.

## 🤝 Chapter 4: Join Your First Guild

No wizard learns alone. Claim your place in a community so you have somewhere to ask questions and share your spells. The simplest first move: create a free **GitHub** account at [github.com/signup](https://github.com/signup) — it's where you'll store your projects and join the wider IT realm. (Prefer somewhere else? A free account on [Stack Overflow](https://stackoverflow.com/), the question-and-answer site where programmers help each other, or a tech community forum works just as well.) Sign up now, before you move on — that account is one of your quest artifacts.

Already made a GitHub account in [Hello n00b](/quests/0000/hello-noob/)? Then this artifact is yours already, and one account is all you need.

### ✅ Checkpoint

Sign in to the community you chose and open your own profile page. On GitHub it lives at `github.com/` followed by your username. When that page shows your username, you are a guild member.

## 🎮 Mastery Challenges

*Three small stretches for the spells from Chapter 3. Each one works on a copy, so your original spells keep casting. `cp` copies a file: `cp hello.sh greet.sh` makes a second file named `greet.sh`. Open the copy with `nano greet.sh` and move around it with the arrow keys.*

### 🟢 Novice Challenge: Greet Yourself by Name

**Objective**: Make a spell that greets you instead of the realm, with your name kept in a **variable**: a named box that holds a value.

**Requirements**:
- [ ] Work on a copy: `greet.sh` copied from `hello.sh`, or `greet.py` copied from `hello.py`
- [ ] Store your name in a variable on a line of its own
- [ ] Use the variable in the greeting in place of `IT realm`

**Hints**: Bash stores a value with `name="Ada"` (no spaces around the `=`) and reads it back with `$name`. Python stores it with `name = "Ada"` and reads it back inside the f-string with `{name}`.

**Validation**: Cast the copy. With the name Ada, `bash greet.sh` prints:

```text
Hello, Ada! My journey begins on Fri Dec 18 18:41:16 UTC 2026.
```

Now change only the name on the variable line and cast it again. If the greeting follows, the variable is doing the work.

### 🟡 Intermediate Challenge: Name the Day

**Objective**: Teach the Python spell to say which day of the week your journey begins on.

**Requirements**:
- [ ] Work on a copy named `weekday.py`
- [ ] Get the weekday's name from Python instead of typing it
- [ ] Print it in the greeting

**Hints**: `date.today().strftime("%A")` gives the name of today's weekday. Store it in a variable on a line of its own, as in the first challenge, and use the variable in the greeting. Putting it straight inside the braces trips over the quote marks on Python versions before 3.12.

**Validation**: On a Friday, `python3 weekday.py` prints:

```text
Hello, IT realm! My journey begins on a Friday.
```

Check the day against your calendar, or ask a Bash terminal:

```bash
date +%A
```

```text
Friday
```

Your day will differ. If your system is set to another language, `date` answers in it, while Python answers in English.

### 🔴 Advanced Challenge: Run the Spell by Its Own Name

**Objective**: So far you have handed your spell to Bash yourself with `bash hello.sh`. Make the file runnable on its own, so that `./hello.sh` casts it. This one needs a Bash terminal: macOS, Linux, WSL or Git Bash.

**Requirements**:
- [ ] Try `./hello.sh` first and read the error
- [ ] Give the file permission to run
- [ ] Cast it with `./hello.sh`

**Hints**: `chmod` changes what may be done with a file, and its `+x` option adds permission to execute. The `./` in front means "the file in this folder". This is where the spell's first line earns its keep: `#!/usr/bin/env bash` tells the system to run the file with Bash.

**Validation**: Before the change, the terminal refuses. In Bash the refusal reads:

```text
bash: ./hello.sh: Permission denied
```

After the change, `./hello.sh` prints the same greeting as `bash hello.sh`, and `ls -l hello.sh` starts with `-rwx`, where the `x` marks a file that may be executed. zsh on a Mac words the refusal a little differently, and Git Bash on Windows may run the file at the first try, because Windows does not track this permission.

## 🗺️ Next Steps in Your Journey

This quest unlocks two main quests, and the order is yours. If Chapter 1 left you torn between paths, start with [Character Selection: Choose Your IT Class](/quests/0000/character-selection/) and compare the classes. If you already know your direction, go to [Character Building: Forge Your IT Hero Identity](/quests/0000/character-building/).

Two more are worth a look. [IT Fundamentals: Your Digital Awakening Quest](/quests/0000/it-fundamentals/) puts your hands on the basics your starter map named. If Chapter 3 was your first time in a terminal, [Bashcrawl Entrance](/quests/0000/entrance/) is more practice at the same gentle pace.

## 📚 Resources

- [CompTIA Tech+ (formerly ITF+, IT Fundamentals+)](https://www.comptia.org/en-us/certifications/tech/)
- [freeCodeCamp — Learn to Code for Free](https://www.freecodecamp.org/)
- [roadmap.sh — Developer Roadmaps](https://roadmap.sh/)
- [The Odin Project — Full Stack Curriculum](https://www.theodinproject.com/)
- [Harvard CS50 — Introduction to Computer Science](https://cs50.harvard.edu/)
- [The Python Tutorial — Official Python Documentation](https://docs.python.org/3/tutorial/)
- [GNU nano Cheat Sheet — The Editor from Chapter 3](https://www.nano-editor.org/dist/latest/cheatsheet.html)

## 🤝 Quest Completion Checklist

If you cast both spells, run the final check from any Bash terminal:

```bash
cd ~/first-spells
bash hello.sh
python3 hello.py
```

```text
Hello, IT realm! My journey begins on Fri Dec 18 18:41:54 UTC 2026.
Hello, IT realm! My journey begins on 2026-12-18.
```

You should see two greetings, each stamped with your own date. If you cast only one spell, run only its line.

### Portfolio Artifacts Created
- [ ] **IT Career Map** — Your chosen path from the map and your reason for it, in one sentence
- [ ] **Learning Plan** — Your goal, path, first three skills, next quest and target date, written down
- [ ] **First Spell** — `hello.sh`, `hello.py`, or both, saved in your `first-spells` folder (bonus)
- [ ] **First Account** — GitHub, Stack Overflow, or community forum membership (bonus)

### Skills Demonstrated
- [ ] **Self-Assessment** — Honest evaluation of current skills and interests
- [ ] **Research Skills** — Ability to explore and compare IT career paths
- [ ] **Goal Setting** — Creating actionable, time-bound learning objectives

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 0000 - Foundation & Init World]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[Hello n00b: Your First Steps into the IT Journey]] · [[IT Fundamentals: Your Digital Awakening Quest]] **Unlocks:** [[Character Building: Forge Your IT Hero Identity]] · [[Character Selection: Choose Your IT Class]] **Sequel quests:** [[Character Building: Forge Your IT Hero Identity]] **Parallel quests:** [[IT Fundamentals: Your Digital Awakening Quest]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]

