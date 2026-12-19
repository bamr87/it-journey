---
title: 'Git Basics: Version Control Introduction'
author: IT-Journey Team
description: Learn Git fundamentals including repositories, commits, branches, and basic workflow for tracking code changes and collaborating with developers.
excerpt: Master Git fundamentals to track changes, manage versions, and collaborate effectively with teams.
preview: /images/previews/git-basics-version-control-introduction-descriptiv.webp
date: '2025-11-29T22:51:57.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '0000'
difficulty: 🟢 Easy
estimated_time: 60-75 minutes
primary_technology: git
quest_type: main_quest
quest_series: Version Control Mastery
quest_line: Init World
quest_arc: Version Control Arc
quest_dependencies:
  required_quests:
  - /quests/0000/terminal-fundamentals/
  recommended_quests: []
  unlocks_quests: []
skill_focus: devops
learning_style: hands-on
prerequisites:
  knowledge_requirements:
  - Basic command line navigation (cd, ls, mkdir)
  - Understanding of files and directories
  system_requirements:
  - Modern OS (macOS, Windows 10+, Linux)
  - Permission to install software (Git and the GitHub CLI)
  - A free GitHub account
  - Text editor (VS Code recommended)
  skill_level_indicators:
  - Beginner-friendly, no prior Git experience required
validation_criteria:
  completion_requirements:
  - All primary objectives completed
  - Git repository with multiple commits created
  skill_demonstrations:
  - Can initialize repos and make commits
  - Can create and merge branches
  knowledge_checks:
  - Understands staging area vs working directory
  - Can resolve a basic merge conflict
permalink: /quests/0000/git-basics/
redirect_from:
- /quickstart/github/
- /quickstart/github-setup/
categories:
- Quests
- DevOps
- Beginner
tags:
- '0000'
- git
- main_quest
- devops
- hands-on
- gamified-learning
keywords:
  primary:
  - '0000'
  - git
  - main_quest
  secondary:
  - devops
  - hands-on
  - gamified-learning
fmContentType: quest
draft: false
comments: true
sub_title: 'Level 0000 (0) Quest: Main Quest - Git'
rewards:
  badges:
  - 🏆 Version Control Initiate
  - 🌿 Branch Weaver - Created, merged, and resolved conflicts across branches
  - ☁️ Remote Ranger - Connected local and remote repositories
  - ⏪ Time Traveler - Demonstrated safe undo operations
  skills_unlocked:
  - 🛠️ Git Repository Management
  - 🛠️ Branch & Merge Operations
  - 🛠️ Remote Collaboration
  - 🛠️ History Navigation
  - 🛠️ Safe Undo
  progression_points: 50
  unlocks_features:
  - Collaborative development workflows
  - Code review via pull requests
layout: quest
mermaid: true
verified:
  date: '2026-12-18'
  by: Claude Code session (commands run in a Linux sandbox)
  environment: 'linux (Ubuntu 24.04), bash 5.2; a local bare repository stood in for GitHub; not run: macOS and Windows steps, the sudo install commands, gh auth login, gh repo fork and the pull request in Challenge 3'
  versions:
    bash: 5.2.21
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
*Greetings, brave adventurer! Welcome to the Git Basics quest — where you'll learn the version control system that powers nearly every software project on the planet. Git lets you track changes, collaborate with others, and fearlessly experiment with code knowing you can always roll back. This is the single most important tool in any developer's inventory.*

## 📖 The Legend Behind This Quest

*Long before the age of cloud realms and container kingdoms, developers toiled in darkness — overwriting each other's scrolls, losing ancient code to careless keystrokes, and deploying broken incantations with no way to revert. Then came Git, forged by Linus Torvalds in the fires of the Linux kernel. It granted developers the power of perfect memory: every change recorded, every experiment safely branched, every mistake reversible. Today, Git is the foundation spell in every developer's grimoire — and mastering it is your first step toward true digital sorcery.*

## 🎯 Quest Objectives

### Primary Objectives (Required for Quest Completion)
- [ ] **Initialize a Git Repository** — Create a new repo and understand the `.git` directory
- [ ] **Track Changes with Commits** — Stage files and write meaningful commit messages
- [ ] **Work with Branches** — Create, switch, and merge branches
- [ ] **Collaborate with Remotes** — Create a repository on GitHub, sign in, then push to it and pull from it

### Secondary Objectives (Bonus Achievements)
- [ ] **Resolve a Merge Conflict** — Handle conflicting changes between branches
- [ ] **Use `.gitignore`** — Exclude files from version control
- [ ] **Explore Git Log** — Navigate commit history with various log formats
- [ ] **Undo Mistakes** — Use `git restore`, `git reset`, and `git revert`

### Mastery Indicators
- [ ] Can explain the difference between working directory, staging area, and repository
- [ ] Can create a feature branch, make changes, and merge it back
- [ ] Can push code to GitHub and clone a remote repository
- [ ] Can resolve a merge conflict manually

## 🗺️ Quest Prerequisites

Three things to have before Chapter 1; the sidebar lists the rest.

- **A terminal you can move around in.** [Terminal Fundamentals](/quests/0000/terminal-fundamentals/) teaches `cd`, `ls` and `mkdir`, and [Begin Your IT Journey](/quests/0000/begin-your-it-journey/) shows how to open a terminal on each system.
- **A free GitHub account.** Chapter 1 uses its private email address and Chapter 3 pushes to it. [Hello n00b](/quests/0000/hello-noob/) walks you through creating one.
- **Permission to install software**, for the two tools below.

## 🌍 Choose Your Adventure Platform

*Two tools go in your pack: **Git**, which keeps the history, and the **GitHub CLI** (`gh`), which signs you in to GitHub in Chapter 3.*

### 🍎 macOS Kingdom Path

<details markdown="1">
<summary>Click to expand macOS instructions</summary>

Run `git --version` in Terminal. If Git is missing, macOS offers to install its command line developer tools, which include Git: accept. Install the GitHub CLI with [Homebrew](https://brew.sh/), whose page also installs Homebrew itself:

```bash
brew install gh
```

</details>

### 🪟 Windows Empire Path

<details markdown="1">
<summary>Click to expand Windows instructions</summary>

Install both from PowerShell, or download them from [git-scm.com](https://git-scm.com/install/windows) and [cli.github.com](https://cli.github.com/):

```powershell
winget install --id Git.Git -e --source winget
winget install --id GitHub.cli --source winget
```

Then open **Git Bash** from the Start menu and do the rest of this quest there: its commands match Linux and macOS, as in GitHub's own documentation.

</details>

### 🐧 Linux Territory Path

<details markdown="1">
<summary>Click to expand Linux instructions</summary>

On Ubuntu or Debian, Git comes from the system's packages and `gh` from [GitHub's own package repository](https://github.com/cli/cli/blob/trunk/docs/install_linux.md). Ubuntu's own `gh` (2.45 on Ubuntu 24.04) is a release the GitHub CLI maintainers say is broken.

```bash
sudo apt update && sudo apt install git

(type -p wget >/dev/null || (sudo apt update && sudo apt install wget -y)) \
  && sudo mkdir -p -m 755 /etc/apt/keyrings \
  && out=$(mktemp) && wget -nv -O$out https://cli.github.com/packages/githubcli-archive-keyring.gpg \
  && cat $out | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null \
  && sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg \
  && sudo mkdir -p -m 755 /etc/apt/sources.list.d \
  && echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
  && sudo apt update \
  && sudo apt install gh -y
```

On Fedora, run `sudo dnf install git gh`. `sudo` asks for your password and shows nothing while you type it.

</details>

Check that both tools answer (your versions may be newer):

```bash
git --version
gh --version
```

```text
git version 2.43.0
gh version 2.89.0 (2026-03-26)
https://github.com/cli/cli/releases/tag/v2.89.0
```

---

## 🧙‍♂️ Chapter 1: Your First Repository — The Origin Story

*Every great codebase starts with `git init`. In this chapter, you'll create your first repository and learn the fundamental rhythm of Git: edit → stage → commit.*

### ⚙️ Initial Configuration

Before your first commit, tell Git who you are, and name your first branch the way GitHub does:

```bash
git config --global user.name "Your Name"
git config --global user.email "ID+USERNAME@users.noreply.github.com"
git config --global init.defaultBranch main
git config --global --list
```

Use your own name. Every commit carries the email, and pushing makes it public, so use GitHub's private **noreply** address, shown under **Settings → Emails → Keep my email addresses private**: your account's ID number and username replace `ID` and `USERNAME`. The third line makes Git name a new repository's first branch `main`, as GitHub does, instead of `master`. The last command reads the settings back:

```text
user.name=Your Name
user.email=ID+USERNAME@users.noreply.github.com
init.defaultbranch=main
```

### 🏗️ Creating a Repository

```bash
cd ~
mkdir my-first-repo
cd my-first-repo
git init
```

```text
Initialized empty Git repository in /home/you/my-first-repo/.git/
```

`git init` made a hidden folder named `.git` (`ls -a` shows it). That folder *is* the repository: every commit is stored inside it, so deleting `.git` turns the project back into an ordinary folder with no history.

### 📝 The Git Workflow: Edit → Stage → Commit

Create a file, then ask Git what it sees:

```bash
echo "# My First Project" > README.md
git status
```

```text
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md

nothing added to commit but untracked files present (use "git add" to track)
```

**Untracked** means Git sees the file but has never recorded it. Stage it, which puts it in the *staging area*: the list of changes your next commit will record. Then look again:

```bash
git add README.md
git status
```

```text
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
	new file:   README.md
```

`git add README.md` stages that one file; `git add .` would stage every change in the folder (the `.` means "this folder"). Now commit with a descriptive message:

```bash
git commit -m "docs: add initial README"
```

```text
[main (root-commit) 97ea383] docs: add initial README
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
```

`97ea383` is the start of the commit's ID, its *hash*; yours will differ, here and in every output below. The `docs:` prefix follows [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `chore:`), like every commit in this quest.

### 🔍 Understanding the Three Areas

```mermaid
flowchart LR
    WD["📂 Working Directory\n(your files)"] -->|git add| SA["📋 Staging Area\n(index)"]
    SA -->|git commit| REPO["🏛️ Repository\n(.git history)"]
    SA -->|"git restore (discard edits)"| WD
    REPO -->|"git restore --staged (unstage)"| SA
    
    style WD fill:#ffcccc,stroke:#cc0000
    style SA fill:#fff3cd,stroke:#cc9900
    style REPO fill:#d4edda,stroke:#28a745
```

`git add` copies a change from the working directory into the staging area, and `git commit` stores what is staged as a permanent snapshot. Chapter 4 uses the arrows that point back.

### ✅ Checkpoint

```bash
git status
git log --oneline
```

```text
On branch main
nothing to commit, working tree clean
97ea383 (HEAD -> main) docs: add initial README
```

- [ ] `git config user.name` returns your name
- [ ] `git status` shows a clean working tree and `git log --oneline` shows your commit with a proper message

**🧠 Knowledge Check:**
- [ ] Can you explain what `.git/` contains and why deleting it removes all history?
- [ ] What is the difference between `git add .` and `git add README.md`?
- [ ] Why does `git status` show a file as "untracked" before staging?

---

## 🧙‍♂️ Chapter 2: Branching — Parallel Universes

*Branches let you work on features in isolation without affecting the main codebase. Think of them as parallel timelines you can merge together when ready.*

### 🔀 Branch Lifecycle Diagram

You will build this history: a branch that merges straight back, then two that change the same line.

```mermaid
gitGraph
    commit id: "add README"
    commit id: "add greeting"
    branch feature/shout
    checkout feature/shout
    commit id: "shout the greeting"
    checkout main
    commit id: "greet the adventurer"
    merge feature/shout id: "resolve conflict"
```

### 🌿 Creating and Switching Branches

```bash
cd ~/my-first-repo
git branch feature/greeting
git switch feature/greeting
```

```text
Switched to branch 'feature/greeting'
```

`git branch` creates the branch and `git switch` moves you onto it. `git switch -c` does both in one command; you'll use it below.

### 📝 Making Changes on a Branch

```bash
echo "Hello, World!" > greeting.txt
git add greeting.txt
git commit -m "feat: add greeting message"
git branch
```

`git branch` lists the branches, and `*` marks the one you are on:

```text
* feature/greeting
  main
```

Switch to `main` now and `greeting.txt` disappears from the folder, because it exists only on the branch; switch back and it returns.

### 🔀 Merging Branches

```bash
git switch main
git merge feature/greeting
git branch -d feature/greeting
```

```text
Switched to branch 'main'
Updating 97ea383..16da2d7
Fast-forward
 greeting.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 greeting.txt
Deleted branch feature/greeting (was 16da2d7).
```

**Fast-forward**: `main` had not moved, so Git slid it forward. When both branches have new commits, Git makes a *merge commit* instead, as you'll see next. `git branch -d` deletes only a merged branch; `-D` deletes unmerged work too.

### ⚠️ Handling Merge Conflicts

When two branches modify the same lines, Git asks you to resolve the conflict. Make one on purpose:

```bash
git switch -c feature/shout
echo "HELLO, WORLD!" > greeting.txt
git add greeting.txt
git commit -m "feat: shout the greeting"
git switch main
echo "Hello, adventurer!" > greeting.txt
git add greeting.txt
git commit -m "feat: greet the adventurer"
git merge feature/shout
```

The merge stops:

```text
Auto-merging greeting.txt
CONFLICT (content): Merge conflict in greeting.txt
Automatic merge failed; fix conflicts and then commit the result.
```

Look at the file and ask Git where you stand:

```bash
cat greeting.txt
git status
```

```text
<<<<<<< HEAD
Hello, adventurer!
=======
HELLO, WORLD!
>>>>>>> feature/shout
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   greeting.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

Above `=======` is what `main` has (`HEAD`, the branch you are on); below it is what `feature/shout` brings.

**To resolve:**
1. Open the file in your editor (for example `nano greeting.txt`)
2. Choose which content to keep (or combine both)
3. Remove the conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`)
4. Stage and commit

This file has one line, so the first command does steps 1 to 3, keeping `main`'s version:

```bash
echo "Hello, adventurer!" > greeting.txt
git add greeting.txt
git commit -m "fix: resolve merge conflict in greeting"
```

### ✅ Checkpoint

```bash
git log --oneline --graph --all
```

```text
*   16aa569 (HEAD -> main) fix: resolve merge conflict in greeting
|\  
| * 7f189df (feature/shout) feat: shout the greeting
* | b3ac248 feat: greet the adventurer
|/  
* 16da2d7 feat: add greeting message
* 97ea383 docs: add initial README
```

The two paths that join at the top are the merge commit.

- [ ] `git branch` shows at least two branches (including `main`)
- [ ] `git log --oneline --graph --all` shows a merge commit
- [ ] You resolved a merge conflict and no conflict marker is left in `greeting.txt`

**🧠 Knowledge Check:**
- [ ] What happens to your working directory files when you `git switch` between branches?
- [ ] Why is `git branch -d` safer than `git branch -D`?
- [ ] When does Git create a merge commit vs. a fast-forward merge?

---

## 🧙‍♂️ Chapter 3: Remote Repositories — Connecting to the World

*Local Git works fully offline, but the real magic happens when you connect to a remote like GitHub. This enables collaboration, backup, and sharing.* A **remote** is another copy of your repository that yours sends commits to and fetches them from.

### 🌐 Local ↔ Remote Sync Flow

```mermaid
sequenceDiagram
    participant WD as 💻 Working Directory
    participant LOCAL as 🏛️ Local Repo
    participant REMOTE as ☁️ GitHub (Remote)
    
    WD->>LOCAL: git commit
    LOCAL->>REMOTE: git push
    REMOTE->>LOCAL: git fetch
    LOCAL->>WD: git merge / git pull
    REMOTE-->>WD: git pull (fetch + merge)
    
    Note over WD,REMOTE: git clone creates LOCAL + WD from REMOTE
```

### 🏰 Create an Empty Repository on GitHub

1. On github.com, select the **+** icon in the upper-right corner, then **New repository**, and name it `my-first-repo`. Public or private both work.
2. Leave the README, `.gitignore` and license options off: your local repository already has history, and a file created on GitHub would make your first push fail.
3. Click **Create repository**.

GitHub's Quick Setup page then shows the address `https://github.com/yourusername/my-first-repo.git`. Use your own username wherever this quest says `yourusername`.

### 🔐 Authenticate Once, Push Forever

GitHub accepts a push only from someone signed in, and Git cannot use your account password. Sign in once with the GitHub CLI, then confirm:

```bash
gh auth login
gh auth status
```

Answer **GitHub.com**, **HTTPS**, **Yes** (authenticate Git with your GitHub credentials) and **Login with a web browser**, then enter the one-time code it prints on the GitHub page that opens. `gh auth status` should report `✓ Logged in to github.com account` and your username. That **Yes** lets `git push` use your sign-in — no personal access token juggling. GitHub's [authentication guide](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github#authenticating-with-the-command-line) covers other methods, such as SSH keys.

### 🔗 Connecting to GitHub

```bash
cd ~/my-first-repo
git remote add origin https://github.com/yourusername/my-first-repo.git
git remote -v
git push -u origin main
```

`origin` is the usual name for your main remote; `git remote -v` lists it for fetch and push:

```text
origin	https://github.com/yourusername/my-first-repo.git (fetch)
origin	https://github.com/yourusername/my-first-repo.git (push)
```

The push sends your commits and ends with:

```text
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

`-u` makes `origin/main` your branch's *upstream*, so plain `git push` and `git pull` know where to go. Skip the `git branch -M main` line on the Quick Setup page: your branch is already `main`.

### 🔄 Staying in Sync

```bash
git pull origin main
git push origin main
```

Now they answer `Already up to date.` and `Everything up-to-date`. If GitHub rejects a push because it has commits you don't, `git pull`, then push again.

### 📄 The `.gitignore` File

Tell Git to ignore files that shouldn't be tracked, then make one it should ignore:

```bash
cat > .gitignore << 'EOF'
# OS files
.DS_Store
Thumbs.db

# Dependencies
node_modules/
__pycache__/

# Environment files
.env
*.log
EOF
echo "debug output" > debug.log
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.gitignore

nothing added to commit but untracked files present (use "git add" to track)
```

`debug.log` is not listed: the `*.log` rule hides it. A `.env` file usually holds passwords and keys, which anyone could read once pushed, so it always belongs in `.gitignore`. Commit and push the rules:

```bash
git add .gitignore
git commit -m "chore: add gitignore for common files"
git push
```

### 📜 Exploring History

```bash
git log
git log --oneline
git log --oneline --graph --all
git show HEAD
```

Press `q` if `git log` waits at a screen's end. `git show` takes `HEAD` (the latest commit) or any hash from `git log --oneline`.

### 📥 Cloning an Existing Repository

`git clone` copies a repository and its full history into a new folder. Step out of `my-first-repo` first, so the copy does not land inside it:

```bash
cd ~
git clone https://github.com/octocat/Hello-World.git
cd Hello-World
git log --oneline
```

```text
7fd1a60 (HEAD -> master, origin/master, origin/HEAD) Merge pull request #6 from Spaceghost/patch-1
7629413 New line at end of file. --Signed off by Spaceghost
553c207 first commit
```

These hashes match yours: everyone clones the same commits of GitHub's demo repository, which still calls its branch `master`.

### ✅ Checkpoint

```bash
cd ~/my-first-repo
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

- [ ] `gh auth status` reports you are logged in
- [ ] `git remote -v` shows your GitHub URL for both fetch and push
- [ ] Your repository is visible at `https://github.com/yourusername/my-first-repo`, with `README.md`, `greeting.txt` and `.gitignore`
- [ ] `git status` says your branch is up to date with `origin/main`

**🧠 Knowledge Check:**
- [ ] What does the `-u` flag in `git push -u origin main` do?
- [ ] What is the difference between `git fetch` and `git pull`?
- [ ] Why should `.env` files always be in `.gitignore`?

---

## 🧙‍♂️ Chapter 4: Undoing Mistakes — The Time-Travel Spells

*Every adventurer makes mistakes. The mark of a true Git sorcerer is knowing how to undo them safely without destroying the timeline.*

### ↩️ Undo Decision Flowchart

```mermaid
flowchart TD
    A{"What do you want to undo?"} -->|"Unstage a file\n(keep changes)"| B["git restore --staged file"]
    A -->|"Discard local changes\n(lose edits)"| C["git restore file"]
    A -->|"Undo last commit\n(keep changes)"| D["git reset --soft HEAD~1"]
    A -->|"Undo last commit\n(discard changes)"| E["git reset --hard HEAD~1"]
    A -->|"Create a new commit\nthat reverses a previous one"| F["git revert <commit-hash>"]
    
    style B fill:#d4edda,stroke:#28a745
    style C fill:#ffcccc,stroke:#cc0000
    style D fill:#fff3cd,stroke:#cc9900
    style E fill:#ffcccc,stroke:#cc0000
    style F fill:#d4edda,stroke:#28a745
```

`HEAD` is the commit you are on, and `HEAD~1` is the one before it.

### 🔧 Common Undo Operations

Practice each spell in `my-first-repo` on throwaway changes. First, stage an edit and unstage it (the edit stays):

```bash
cd ~/my-first-repo
echo "A line I regret" >> README.md
git add README.md
git restore --staged README.md
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   README.md

no changes added to commit (use "git add" and/or "git commit -a")
```

Now discard the edit (⚠️ destructive: it is gone for good). `cat README.md` afterwards shows only `# My First Project` again:

```bash
git restore README.md
```

Undo the last commit but keep its changes staged:

```bash
echo "Draft notes" > notes.txt
git add notes.txt
git commit -m "docs: add draft notes"
git reset --soft HEAD~1
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	new file:   notes.txt
```

The commit is gone and `notes.txt` waits, staged. Commit it again, then undo the commit AND discard its changes (⚠️ destructive):

```bash
git commit -m "docs: add draft notes"
git reset --hard HEAD~1
```

Git answers `HEAD is now at b5db6e7 chore: add gitignore for common files`, and `notes.txt` is gone from the folder. Last, safely reverse a published commit: push a mistake, then revert it.

```bash
echo "BROKEN CONTENT" >> README.md
git add README.md
git commit -m "feat: this is a mistake"
git push
git revert HEAD --no-edit
git push
```

`git revert` adds a commit that reverses `HEAD` (or any hash you give it), and `--no-edit` skips the message editor. Nothing is rewritten, so it is safe on a branch others have pulled.

### ⚠️ Safety Rules

| Command | Destructive? | Safe for shared branches? |
|---------|-------------|---------------------------|
| `git restore --staged` | No | Yes |
| `git restore` | **Yes** — loses edits | Yes |
| `git reset --soft` | No | ⚠️ Only before pushing |
| `git reset --hard` | **Yes** | ⚠️ Only before pushing |
| `git revert` | No | **Yes** — preferred method |

### ✅ Checkpoint

```bash
git log --oneline -3
cat README.md
```

```text
023b742 (HEAD -> main, origin/main) Revert "feat: this is a mistake"
e35c1b0 feat: this is a mistake
b5db6e7 chore: add gitignore for common files
# My First Project
```

- [ ] You unstaged an edit with `git restore --staged`, then discarded it with `git restore`
- [ ] You undid a commit with `git reset --soft HEAD~1`
- [ ] Your history shows a `Revert` commit and `README.md` no longer contains `BROKEN CONTENT`

---

## 🧙‍♂️ Chapter 5: The GitHub CLI — Summoning the Gateway

*The GitHub web interface is fine, but true sorcerers never leave the terminal. You already signed in with the GitHub CLI (`gh`); it also forks repositories and opens pull requests without breaking your command-line trance — and it makes the fork-and-PR flow in the challenges below far smoother.*

### 🍴 Fork a Repository from the Terminal

Forking creates your own copy of someone else's repo on GitHub — the foundation of open-source contribution (and Challenge 3 below). GitHub keeps `octocat/Spoon-Knife` for exactly this practice:

```bash
cd ~
gh repo fork octocat/Spoon-Knife --clone
cd Spoon-Knife
git remote -v
```

This creates `yourusername/Spoon-Knife` and clones it; `git remote -v` lists `origin` (your fork) and `upstream` (the original). A clone is a copy on your computer; a fork is your copy on GitHub.

### 🧩 Working with Submodules

Some projects embed other Git repositories as **submodules** — repos nested inside repos, each pinned to one commit. Add GitHub's demo repository to yours as one:

```bash
cd ~/my-first-repo
git submodule add https://github.com/octocat/Hello-World.git vendor/hello-world
git commit -m "chore: add Hello-World as a submodule"
git push
```

Git records the folder as a pointer to one commit, plus a `.gitmodules` file saying where it came from. In a fresh clone of a project with submodules, `git submodule update --init` fills their empty folders.

### ✅ Checkpoint

```bash
git submodule status
```

```text
 7fd1a60b01f91b314f59955a4e4d4e80d8edf11d vendor/hello-world (heads/master)
```

This hash is the same for everyone: it names a commit in GitHub's demo repository.

- [ ] `yourusername/Spoon-Knife` appears on GitHub, and `git remote -v` inside `~/Spoon-Knife` lists `origin` and `upstream`
- [ ] `git submodule status` lists `vendor/hello-world`

**🧠 Knowledge Check:**
- [ ] Why does authenticating with `gh` remove the need to paste a personal access token on every push?
- [ ] What is the difference between forking a repo and cloning it directly?
- [ ] When would a project use a submodule instead of just copying files in?

---

## 🎮 Mastery Challenges

*Four trials, each in a new folder of its own outside `my-first-repo`. The last is the Boss Battle, which uses everything.*

### Challenge 1: 🟢 The Chronicle Keeper (🕐 20 minutes)

**Objective:** Build a personal project repository with a clean, professional commit history.

**Acceptance Criteria:**
- [ ] Repository initialized with `git init`
- [ ] Contains a `README.md` with project title, description, and usage section
- [ ] Contains a `.gitignore` with at least 5 ignore rules
- [ ] Has **exactly 5 commits** following conventional commit format (`feat:`, `docs:`, `chore:`, etc.)
- [ ] Repository pushed to GitHub, with all 5 commits listed in its history there

**Verification Command:**
```bash
# Should show exactly 5 commits
git log --oneline | wc -l

# All commits should follow conventional format
git log --oneline | grep -E '^[a-f0-9]+ (feat|fix|docs|chore|refactor|test):'
```

The first prints `5`; the second lists all five commits, and any missing from it lacks a valid prefix.

---

### Challenge 2: 🟡 The Branch Weaver (🕐 30 minutes)

**Objective:** Simulate a feature-branch workflow with parallel development and a merge conflict.

**Acceptance Criteria:**
- [ ] Start from a `main` branch with at least 2 files
- [ ] Create `feature/header` and `feature/footer` branches from `main`
- [ ] Both branches modify the **same line** in `index.html` (to force a conflict)
- [ ] Merge `feature/header` into `main` (should fast-forward or clean merge)
- [ ] Merge `feature/footer` into `main` — **resolve the conflict**
- [ ] Final `git log --oneline --graph --all` shows the merge topology

**Expected Branch Topology:** the header merge is a fast-forward, so its commit lands on `main` with no merge commit of its own.

```mermaid
gitGraph
    commit id: "initial commit"
    commit id: "add index.html"
    branch feature/footer
    checkout feature/footer
    commit id: "add footer"
    checkout main
    commit id: "add header (fast-forward)"
    merge feature/footer id: "merge footer (conflict resolved)"
```

**Verification Command:**
```bash
# Should show merge commits
git log --oneline --graph --all

# Verify no conflict markers remain
grep -rn '<<<<<<' . && echo 'FAIL: unresolved conflicts' || echo 'PASS: no conflicts'
```

---

### Challenge 3: 🔴 The Remote Ranger (🕐 25 minutes)

**Objective:** Practice the full local-to-remote workflow including forking and pull requests.

**Acceptance Criteria:**
- [ ] Fork a public repository on GitHub (your `Spoon-Knife` fork from Chapter 5 counts)
- [ ] Clone your fork locally
- [ ] Create a `feature/my-improvement` branch
- [ ] Make at least 2 commits with meaningful changes
- [ ] Push the branch to your fork
- [ ] Open a Pull Request (PR) comparing your branch to your fork's `main`
- [ ] Add a PR description explaining what changed and why

**Hint:** a pull request from a fork targets the original repository unless you say otherwise. On the website, set **base repository** to `yourusername/Spoon-Knife`; with the CLI, run `gh pr create --repo yourusername/Spoon-Knife` from your branch.

**Verification Command:**
```bash
# Verify remote points to YOUR fork
git remote -v | grep 'yourusername'

# Verify feature branch exists on remote
git branch -r | grep 'feature/my-improvement'
```

---

### Challenge 4: ⚔️ Boss Battle — The Git Gauntlet (🕐 45 minutes)

*You've trained with individual spells. Now face the ultimate trial — a multi-phase challenge that tests every skill from this quest in a single, connected scenario.*

**Objective:** Build a **"Quest Log" web page** — a simple HTML file that tracks your IT-Journey progress — using every Git skill from this quest.

**Phase 1: Foundation.** Create the project and its first commit:

```bash
cd ~
mkdir quest-log && cd quest-log
git init

cat > index.html << 'EOF'
<!DOCTYPE html>
<html>
<head><title>Quest Log</title></head>
<body>
  <h1>My Quest Log</h1>
  <ul>
    <li>Terminal Fundamentals — ✅ Complete</li>
  </ul>
</body>
</html>
EOF

echo -e ".DS_Store\n*.log\n.env" > .gitignore

git add .
git commit -m "feat: initialize quest log project"
```

**Phase 2: Feature development.** On a `feature/styling` branch, create `style.css` with the rules below, add `<link rel="stylesheet" href="style.css">` inside `<head>`, change the heading to `<h1 class="title">My Quest Log</h1>`, and commit. Back on `main`, make a `feature/more-quests` branch, add `<li>Git Basics — ✅ Complete</li>` to the list, change the heading to `<h1>My Quest Log: 2 Quests</h1>`, and commit.

```css
body { font-family: sans-serif; max-width: 600px; margin: 2rem auto; }
h1 { color: #2d3748; }
li { padding: 0.5rem 0; }
```

**Phase 3: Integration.** On `main`, merge `feature/styling` (a fast-forward), then `feature/more-quests`, which stops with a conflict on the `<h1>` line both branches changed. Keep both changes as `<h1 class="title">My Quest Log: 2 Quests</h1>`, remove the markers, then `git add index.html` and `git commit -m "fix: resolve merge conflict in quest list"`.

**Phase 4: Time travel.** Make a deliberate mistake and revert it:

```bash
echo "BROKEN CONTENT" >> index.html
git add . && git commit -m "feat: this is a mistake"
git revert HEAD --no-edit
cat index.html
```

**Phase 5: Deployment.** Create an empty `quest-log` repository on GitHub, as in Chapter 3, then:

```bash
git remote add origin https://github.com/yourusername/quest-log.git
git push -u origin main
```

**🏆 Victory Conditions:**
- [ ] Repository has **at least 6 commits** (init, style, quests, merge, mistake, revert)
- [ ] `git log --oneline --graph` shows branching and merging
- [ ] No unresolved conflict markers in any file
- [ ] A revert commit is visible in the history
- [ ] Repository is live on GitHub with all commits visible
- [ ] `.gitignore` is present and working

**Full Verification Script:** save it in your editor as `verify-gauntlet.sh` in your home folder (not inside `quest-log`), then run it from inside `quest-log` with `bash ~/verify-gauntlet.sh`.

```bash
#!/bin/bash
echo "=== 🏰 Git Gauntlet Verification ==="

# Check commit count
COMMITS=$(git log --oneline | wc -l | tr -d ' ')
[[ $COMMITS -ge 6 ]] && echo "✅ Commits: $COMMITS (≥6)" || echo "❌ Commits: $COMMITS (need ≥6)"

# Check for merge commits
MERGES=$(git log --merges --oneline | wc -l | tr -d ' ')
[[ $MERGES -ge 1 ]] && echo "✅ Merge commits found: $MERGES" || echo "❌ No merge commits"

# Check for revert commits
REVERTS=$(git log --oneline | grep -c 'Revert\|revert')
[[ $REVERTS -ge 1 ]] && echo "✅ Revert commits found: $REVERTS" || echo "❌ No revert commits"

# Check for conflict markers
grep -rn '<<<<<<' . --include='*.html' --include='*.css' 2>/dev/null
[[ $? -ne 0 ]] && echo "✅ No unresolved conflicts" || echo "❌ Unresolved conflicts found!"

# Check .gitignore
[[ -f .gitignore ]] && echo "✅ .gitignore exists" || echo "❌ Missing .gitignore"

# Check remote
git remote -v | grep -q 'origin' && echo "✅ Remote configured" || echo "❌ No remote configured"

echo "=== Verification Complete ==="
```

A finished gauntlet prints ✅ on all six checks, starting with `✅ Commits: 6 (≥6)`.

---

## 🗺️ Next Steps in Your Journey

```mermaid
graph TB
    subgraph "Prerequisites"
        Terminal["🌱 Terminal Fundamentals"]
    end
    
    subgraph "Current Quest"
        Main["🏰 Git Basics: Version Control"]
    end
    
    subgraph "Next Adventures"
        GitAdv["🏰 Git Workflow Mastery"]
        GitHub["🏰 GitHub Pages Basics"]
        CICD["⚔️ CI/CD Fundamentals"]
    end
    
    Terminal --> Main
    Main --> GitAdv
    Main --> GitHub
    GitHub --> CICD
    
    style Main fill:#ffd700,stroke:#333,stroke-width:2px
    style Terminal fill:#87ceeb
    style GitAdv fill:#98fb98
    style GitHub fill:#98fb98
    style CICD fill:#98fb98
```

### 🎯 Recommended Follow-Up Quests
- **[Git Workflow Mastery](/quests/0001/git-workflow-mastery/)** — Feature branches, pull requests, merge vs. rebase, and resolving conflicts as a team
- **[GitHub Pages Basics](/quests/0001/github-pages-basics/)** — Publish a website straight from a GitHub repository
- **[CI/CD Fundamentals](/quests/0101/cicd-fundamentals/)** — Automated building, testing and deployment, followed by [GitHub Actions Basics](/quests/0101/github-actions-basics/)

### 🌐 Skill Web Connections
- **DevOps**: Git is the foundation for all CI/CD and infrastructure-as-code workflows
- **Team Collaboration**: Understanding Git enables effective code review and pair programming
- **Open Source**: Contributing to open source projects requires Git fluency

---

## 📚 Resources

### 📖 Essential Documentation
- [Git Official Documentation](https://git-scm.com/doc) — Primary reference guide
- [Pro Git Book (free)](https://git-scm.com/book/en/v2) — The full book, basics through internals
- [GitHub Docs](https://docs.github.com/) — Remote collaboration reference
- [GitHub CLI Manual](https://cli.github.com/manual/) — Every `gh` command, including `gh auth login` and `gh repo fork`

### 🎮 Interactive Learning
- [Learn Git Branching — Visual Interactive](https://learngitbranching.js.org/) — Practice branching in your browser
- [GitHub Skills — Interactive Tutorials](https://skills.github.com/) — Guided GitHub exercises
- [Oh My Git! — Game-Based Learning](https://ohmygit.org/) — Learn Git through a game

### 📋 Quick References
- [Atlassian Git Tutorials](https://www.atlassian.com/git/tutorials) — Beginner to advanced guides
- [Git Cheat Sheet (GitHub)](https://education.github.com/git-cheat-sheet-education.pdf) — Printable command reference
- [Conventional Commits](https://www.conventionalcommits.org/) — Commit message standard

## 🤝 Quest Completion Checklist

Run the final check in your first repository:

```bash
cd ~/my-first-repo
git status
git log --oneline --graph
```

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
* f3f0140 (HEAD -> main, origin/main) chore: add Hello-World as a submodule
* 023b742 Revert "feat: this is a mistake"
* e35c1b0 feat: this is a mistake
* b5db6e7 chore: add gitignore for common files
*   16aa569 fix: resolve merge conflict in greeting
|\  
| * 7f189df (feature/shout) feat: shout the greeting
* | b3ac248 feat: greet the adventurer
|/  
* 16da2d7 feat: add greeting message
* 97ea383 docs: add initial README
```

Your hashes differ, but the shape should match: a merge, a revert, and `origin/main` on the top commit, which means GitHub has everything.

### Portfolio Artifacts Created
- [ ] **Git Repository** — Local repo with multiple commits, branches, and merges
- [ ] **GitHub Repository** — Remote repo with complete history pushed
- [ ] **`.gitignore`** — Properly configured ignore rules
- [ ] **Merge History** — At least one successful branch merge with conflict resolution
- [ ] **Revert History** — At least one `git revert` demonstrating safe undo
- [ ] **Quest Log Project** — The Boss Battle artifact on GitHub

### 🧠 Final Knowledge Assessment

Before claiming your reward, you should be able to answer:

1. **Explain** the three areas (working directory, staging area, repository) in your own words.
2. **Describe** when you would use `git revert` vs. `git reset`.
3. **Draw** (mentally or on paper) the branch topology for a feature-branch workflow.
4. **Troubleshoot** a scenario where `git push` is rejected because the remote has new commits.

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 0000 - Foundation & Init World]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Prerequisites:** [[Terminal Fundamentals: Command Line Navigation Quest]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]

