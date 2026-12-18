---
title: 'Bashcrawl Entrance: Your First Terminal Commands'
description: Learn pwd, ls, cat and cd in the Bashcrawl entrance. Find out where you are, list the room, read the first scroll, and step down into the cellar below.
date: '2026-05-22T00:00:00.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
author: IT-Journey Team
level: '0000'
fmContentType: quest
quest_type: side_quest
quest_series: Bashcrawl Adventure Path
quest_arc: Terminal Mastery Arc
quest_line: Foundation Path
difficulty: 🟢 Easy
estimated_time: 15-20 minutes
primary_technology: bash
skill_focus: fullstack
learning_style: hands-on
categories:
- Quests
- Terminal
- Bashcrawl
tags:
- bashcrawl
- terminal
- bash
- navigation
- '0000'
keywords:
  primary:
  - pwd command
  - ls command
  - cd command
  - cat command
  secondary:
  - terminal navigation
  - bash tutorial
  - command line basics
quest_dependencies:
  required_quests:
  - /quests/0000/bashcrawl/
  unlocks_quests:
  - /quests/0000/workshop/
  - /quests/0000/cellar/
  recommended_quests: []
validation_criteria:
- Run pwd and explain the output
- List the entrance contents with ls and ls -F
- Read the entrance scroll with cat
- Navigate to the cellar directory
prerequisites:
- Complete the Bashcrawl Hub quest
rewards:
- Terminal navigation proficiency
excerpt: Start Bashcrawl with pwd, ls, cat and cd. Read the first scroll, then take its advice and step down into the cellar.
draft: false
permalink: /quests/0000/entrance/
layout: quest
verified:
  date: '2026-12-18'
  by: Claude Code session (commands run in a Linux sandbox)
  environment: linux (Ubuntu 24.04), bash 5.2, in the game shell; browser version checked in headless Chromium; macOS, WSL and Windows not run
  versions:
    bashcrawl: 3.2.0 (commit 9e3667b)
    bash: 5.2.21
    git: 2.43.0
    browser_trainer: 0.4.0 (commit 82e1081)
redirect_from:
- /quests/0000/side-quests/entrance/
---
*The dungeon gate groans open. Cool air pours out carrying the scent of ancient scrolls. This is where every hero begins — four commands and the courage to type.*

## 🕹️ Play This Chamber

This page is your **walkthrough and strategy guide**. Play right here in the browser, or in a real terminal (the setup is under Quest Prerequisites), and follow the steps below.

{% include bashcrawl-terminal.html room="Entrance" %}

The frame opens on Bashcrawl's front page. Select **Skip setup, jump in**: the Story terminal opens with a short tour, which you can step through with **Next** or close with **Skip tour**. You are then already standing in the entrance, so there is nowhere to walk first. Click the command box at the bottom, type a command, and press Enter.

The browser version runs the same rooms and scrolls on a Bash emulator inside the page, and adds game extras a real terminal does not have: quests, XP and a map. A few answers look different there. Each step below shows what a real terminal prints and says where the browser differs.

## 🎯 Quest Objectives

- [ ] Print your current location with `pwd`
- [ ] List the dungeon entrance contents with `ls` and `ls -F`
- [ ] Read the entrance scroll with `cat`
- [ ] Follow the scroll's directions down to the cellar with `cd`

## 🗺️ Quest Prerequisites

- **To play in the browser:** nothing to install. Use the frame above, or open [bamr87.github.io/bashcrawl](https://bamr87.github.io/bashcrawl/).
- **To play in a real terminal:** Bash and Git. macOS and Linux come with a terminal that has Bash. On Windows, install WSL and use its Linux terminal, or stay with the browser version: the game is made of Bash scripts, so PowerShell and Command Prompt cannot run it.

The 15-20 minutes for this quest assume the browser, or a terminal that already has Git. This spell checks: any version number means you are set, and yours will differ.

```bash
git --version
```

```text
git version 2.43.0
```

To play in a real terminal, clone the dungeon and run its one-time setup:

```bash
git clone https://github.com/bamr87/bashcrawl.git
cd bashcrawl
./setup.sh
```

`git clone` downloads the game into a new `bashcrawl` folder, `cd bashcrawl` steps into it, and `./setup.sh` makes sure the game's scripts are allowed to run. Setup ends with this message:

```text
  ⚔  Bashcrawl is ready.

  Begin your descent with real terminal commands:

      cd entrance
      cat scroll

  Read every scroll you find, and let the dungeon teach you bash.
  Stuck? Run:  bash help.sh

  Prefer a browser? https://bamr87.github.io/bashcrawl/  — or locally:  make web-dev
```

Now enter the game shell:

```bash
bin/bashcrawl play
```

```text
  Entering the dungeon. Read the scroll:  cat scroll
  Lost? bash /home/you/bashcrawl/help.sh   ·   Leave: exit

bashcrawl:entrance $
```

The prompt now reads `bashcrawl:entrance $`. You are in the game's own Bash shell, standing in the `entrance` directory inside the folder you just cloned: `/home/you/bashcrawl/entrance` if your home directory is `/home/you` and you cloned there. Type `exit` when you want to leave the game shell and return to your normal prompt.

The setup message suggests `cd entrance` instead, and that works too. `bin/bashcrawl play` does the `cd` for you and adds the `hint` command used in Step 4.

## ⚡ Command Cheatsheet

| Command | What It Does | Where It Works |
|---------|-------------|----------------|
| `pwd` | **P**rint **w**orking **d**irectory — shows where you are | Everywhere |
| `ls` | **L**i**s**t directory contents | Everywhere |
| `ls -F` | List with type markers: `/` = dir, `*` = executable, `@` = symlink | Everywhere |
| `cat file` | Print file contents to the terminal | Everywhere |
| `cd dir` | **C**hange **d**irectory | Everywhere |
| `cd ..` | Go up one level | Everywhere |
| `hint` | Ask the game what to do next | The browser version and the game shell |
| `quest` | Display the current objective | The browser version only |

`pwd`, `ls`, `cat` and `cd` are the four real commands: they work in every terminal you will ever open. `hint` and `quest` belong to the game. This version of Bashcrawl has no `merlin` command, in the browser or in the terminal.

## 🗺️ Walkthrough

Each step shows the spell to cast and what a real terminal printed when this walkthrough was last run. Where the output shows `/home/you`, you will see your own home folder.

### Step 1 — Where am I?

```bash
pwd
```

```text
/home/you/bashcrawl/entrance
```

`pwd` always shows your absolute path. Use it whenever you feel lost. The part before `bashcrawl/entrance` is wherever you cloned the game. In the browser version the answer is just `/entrance`: the emulator's world begins at the entrance.

### Step 2 — What's here?

```bash
ls
```

```text
README.md  cellar  scroll
```

```bash
ls -F
```

```text
README.md  cellar/  scroll
```

The trailing `/` after `cellar` tells you it is a directory (a doorway to the next chamber). `scroll` has no marker — it is a plain text file. So is `README.md`: it is the game's own welcome note for this room, and `cat README.md` reads it the same way.

Some systems sort capital letters differently and print `cellar  README.md  scroll`. The browser version does too. Same three names, same room.

### Step 3 — Read the scroll

```bash
cat scroll
```

```text
================================================================================
                           ANCIENT SCROLL OF SIGHT
================================================================================

It is pitch black in these catacombs.
You have magickal spells that reveal the world around you.
```

That is only the top. The scroll runs to 85 lines, so most of it rushes past: scroll back up in your terminal window and read it from the start. It lists the movement spells (`ls`, `cd`, `cd ..`, `pwd`) and the viewing spells (`cat`, `less`, `head`, `tail`, `wc`). Read it carefully: every room below assumes you know them.

There is no key or other item to collect in this room. Near its end, the scroll sends you on your way:

```text
NEXT DESTINATION:
When you are ready, seek the CELLAR -- a chamber that lies beneath this
entrance. The cellar holds ancient secrets about seeing through illusions
and distinguishing between doorways and objects.

    cd cellar
```

Before that line, the scroll offers two things to try first. Its first challenge is to read the scroll again with the other viewing spells: `less scroll` (press `q` to leave), `head scroll`, `tail scroll` and `wc scroll`. Its side path is to build a room of your own with `mkdir workshop`, which is the Workshop quest linked under Next Steps.

### Step 4 — Ask for a hint

```bash
hint
```

In the browser version, `hint` names your current quest and the way there:

```text
🔮 First Steps
   Use 'cd cellar' to descend into the cellar.
   🧭 You're in the entrance. The cellar is 1 room away, at /entrance/cellar. Next: cd cellar
   Here: You stand at the entrance to the catacombs. Read the 'scroll' for guidance.
```

In the game shell, `hint` prints a longer help panel for the room you are standing in. The part to read is near the top:

```text
📍 Location-Specific Guidance:
   🚪 THE ENTRANCE HALL
   • This is your starting point - learn basic navigation here
   • Key files: scroll (documentation), README.md (overview)
   • Next steps: Explore the cellar/ directory
   • Essential commands:
     - cat scroll      # Read the area documentation
     - ls -F           # List files with type indicators
     - cd cellar       # Move to the next area
```

The rest of the panel runs ahead of the story and even names rooms that are still hidden, so stay with `cd cellar` for now. It closes with a list of subcommands written as `help commands` and `help map`: in the game shell, type them as `hint commands` and `hint map`. Whenever you are stuck, `hint` is your first stop.

### Step 5 — Check your objectives

This step is for the browser version only, where a quest log shows what to do in the current chamber:

```bash
quest
```

At this point in the walkthrough it printed:

```text
First Steps
Use 'cd cellar' to descend into the cellar.
Hint: Use 'cd cellar' to descend into the cellar.
```

A real terminal has no quest log, and `quest` there answers `bash: quest: command not found`. Your objective is the last thing the scroll told you, and `hint` repeats it.

### Step 6 — Enter the cellar

```bash
cd cellar
pwd
```

```text
/home/you/bashcrawl/entrance/cellar
```

`cd` prints nothing when it works, so `pwd` is how you confirm the move. In the game shell the prompt changes too, to `bashcrawl:cellar $`. The browser version adds a line of its own, `Moved to /entrance/cellar`, and its `pwd` answers `/entrance/cellar`.

### ✅ Checkpoint

You have left the entrance if these two spells answer like this:

```bash
pwd
ls -F
```

```text
/home/you/bashcrawl/entrance/cellar
README.md  armoury/  scroll  treasure*
```

A new scroll, a door to the armoury, and a `treasure` marked `*`, which means something you can run. In the browser the path is `/entrance/cellar` and the same four names appear in a different order. Congratulations — the cellar is yours to explore.

## 💡 Common Pitfalls

Each message below is what Bash 5.2 printed on Linux when the mistake was made on purpose.

| What You See | Cause | Fix |
|--------------|-------|-----|
| `bash: merlin: command not found` | This version of the game has no `merlin` command. The browser says `Unknown command: merlin. Try help.` | Type `hint`. In the game shell, `hint merlin "what should I do first?"` still reaches the wizard |
| `bash: quest: command not found` | `quest` exists only in the browser version | In a terminal, type `hint` |
| `bash: hint: command not found` | You are in your normal shell, not the game shell | From the `bashcrawl` folder, run `bin/bashcrawl play` |
| `bash: ./main.sh: No such file or directory` | An older guide told you to run `./main.sh`. This version of the game has no such file | Run `bin/bashcrawl play` |
| `cat: scroll: No such file or directory` | Wrong directory. If `ls` shows a long list that includes `setup.sh` and `entrance`, you are still in the `bashcrawl` folder | Run `pwd`, then `cd entrance` |
| `bash: cd: Cellar: No such file or directory` | Linux file names are case-sensitive, and the room is `cellar` | `cd cellar`, all lowercase |
| `cat: cellar: Is a directory` | `cat` reads files, and `cellar` is a room | Walk in with `cd cellar`. `ls -F` marks rooms with `/` |
| `bash: pdw: command not found` | A typo. Bash says this for any word it does not know | Retype the command: `pwd` |
| `bash: cd: too many arguments` | Rare edge case: a path with a space in it, typed without quotes | Wrap it in quotes: `cd "my dir"` |

Outside the game shell, your own shell may word these differently. zsh, the default shell on macOS, says `zsh: command not found: merlin` and `cd: no such file or directory: Cellar`.

## ✅ Validation

Before marking this side-quest complete, verify:

- [ ] You can explain what `pwd` returns without running it
- [ ] You know the difference between `ls` and `ls -F`
- [ ] You read the scroll and can name the next destination it gives you
- [ ] You successfully navigated into cellar: `pwd` there ends in `entrance/cellar`

## ➡️ Next Steps

You are now ready to explore deeper. Choose your path:

- **Continue the main line** → [Cellar](/quests/0000/cellar/)
- **Side trip first** → [Workshop](/quests/0000/workshop/): go back up with `cd ..` and build the room the scroll describes
- **Back to hub** → [Bashcrawl Hub](/quests/0000/bashcrawl/)

---

The box below is shared by every Bashcrawl page. This walkthrough was run with the setup under Quest Prerequisites: `./setup.sh`, then `bin/bashcrawl play`. If the box tells you to run `./main.sh`, skip that line, because this version of the game has no such file.

{% include bashcrawl-play-local.html %}

## 📚 External Resources

Continue your terminal adventure with these resources:

- [Bashcrawl Web Demo](https://bamr87.github.io/bashcrawl/) — Play in your browser, no installation required
- [Bashcrawl on GitHub](https://github.com/bamr87/bashcrawl) — Source code, setup, and open contributions
- [GNU Bash Manual](https://www.gnu.org/software/bash/manual/) — Official Bash reference for heroes
- [IT-Journey Bashcrawl Hub](/quests/0000/bashcrawl/) — Full quest series and walkthroughs
- [The Linux Command Line](https://linuxcommand.org/tlcl.php) — Free book covering every command you'll meet

---

*Four commands mastered. Hundreds to go. The dungeon opens before you.* 🕯️

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 0000 - Foundation & Init World]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Unlocks:** [[Bashcrawl Workshop: File Management Fundamentals]] · [[Bashcrawl Cellar: File Types, Aliases, and Emerald Amulet]] **Sequel quests:** [[Bashcrawl Workshop: File Management Fundamentals]] · [[Bashcrawl Cellar: File Types, Aliases, and Emerald Amulet]] **Prerequisites:** [[Bashcrawl Quest: Terminal Adventure RPG]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]

