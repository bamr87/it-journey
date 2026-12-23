---
title: 'Markdown Mastery: Content Formatting Fundamentals'
author: IT-Journey Team
description: Master Markdown syntax for creating rich documentation, blog posts, and technical content with proper formatting, links, images, and code blocks.
excerpt: Learn essential Markdown syntax to create beautifully formatted documentation and technical content.
preview: /images/previews/markdown-mastery-content-formatting-fundamentals-d.webp
date: '2025-11-29T22:51:57.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '0000'
difficulty: 🟢 Easy
estimated_time: 30-45 minutes
primary_technology: markdown
quest_type: main_quest
quest_series: Content Creation Basics
quest_line: Init World
quest_arc: Documentation Mastery Arc
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/0000/terminal-fundamentals/
  unlocks_quests: []
skill_focus: fullstack
learning_style: hands-on
prerequisites:
  knowledge_requirements:
  - Basic text editing skills
  - Ability to open and save files
  system_requirements:
  - Modern OS (macOS, Windows 10+, Linux)
  - Text editor with Markdown preview (VS Code recommended)
  skill_level_indicators:
  - Beginner-friendly, no prior Markdown experience required
validation_criteria:
  completion_requirements:
  - All primary objectives completed
  - Markdown document with all formatting types created
  skill_demonstrations:
  - Can write formatted documentation in Markdown
  - Can create tables, code blocks, and links
  knowledge_checks:
  - Understands Markdown syntax vs rendered output
  - Can structure a README with proper headings
permalink: /quests/0000/markdown-mastery/
redirect_from:
- /quickstart/content-creation/
categories:
- Quests
- Documentation
- Beginner
tags:
- '0000'
- markdown
- main_quest
- documentation
- hands-on
- gamified-learning
keywords:
  primary:
  - '0000'
  - markdown
  - main_quest
  secondary:
  - documentation
  - hands-on
  - gamified-learning
fmContentType: quest
draft: false
comments: true
sub_title: 'Level 0000 (0) Quest: Main Quest - Markdown'
rewards:
  badges:
  - 🏆 Documentation Scribe
  skills_unlocked:
  - 🛠️ Markdown Formatting
  - 🛠️ Technical Writing Basics
  progression_points: 50
  unlocks_features:
  - README creation for projects
  - Blog post and quest authoring
layout: quest
verified:
  date: '2026-12-18'
  by: Claude Code session (commands run in a Linux sandbox)
  environment: linux; every example rendered with cmark-gfm (GitHub's engine) and with markdown-it set up as in VS Code 1.151's preview; VS Code and github.com themselves not opened
  versions:
    cmark-gfm: 0.29.0.gfm.13
    markdown-it: 14.3.4
    pyyaml: 6.0.3
    chromium: 158.0.8127.88
---
*Greetings, brave adventurer! Welcome to Markdown Mastery — the quest that teaches you the universal language of technical documentation. Markdown is used everywhere: README files, blog posts, wikis, chat messages, and even this very quest you're reading. Once you master it, you'll be able to create beautifully formatted content with nothing but plain text.*

## 🎯 Quest Objectives

### Primary Objectives (Required for Quest Completion)
- [ ] **Master Text Formatting** — Use headings, paragraphs, bold, italic, and lists
- [ ] **Create Links and Images** — Add hyperlinks, links to headings, and embedded images
- [ ] **Write Code Blocks** — Format inline code and fenced code blocks with syntax highlighting
- [ ] **Build Tables** — Structure data in Markdown tables

### Secondary Objectives (Bonus Achievements)
- [ ] **Use Blockquotes** — Set quotes and tips apart from the rest of your text
- [ ] **Create Task Lists** — Write checklists that GitHub draws as checkboxes
- [ ] **Use Extended Syntax** — Footnotes, escaped characters, and collapsible HTML sections
- [ ] **Write Frontmatter** — Add the metadata block that site engines read
- [ ] **Write a Complete README** — Create a project README from scratch

### Mastery Indicators
- [ ] Can write a well-structured document using only Markdown
- [ ] Can format code examples with proper language highlighting
- [ ] Can create tables and organize information visually
- [ ] Can write a professional README for any project

## 🗺️ Quest Prerequisites

You need a text editor with a Markdown preview. This quest uses VS Code, which has one built in; [VS Code Mastery](/quests/0000/vscode-mastery/) covers installing it. If you have never made a folder or saved a file, start with [Begin Your IT Journey](/quests/0000/begin-your-it-journey/). No Markdown experience is needed.

Markdown is plain text. A program called a *renderer* turns it into a formatted page. VS Code's preview uses one renderer (`markdown-it`) and GitHub uses another (`cmark-gfm`). They agree on almost everything in this quest, and where they differ, the quest says so.

---

## 🧙‍♂️ Chapter 1: Text Formatting — The Building Blocks

*Every great document starts with well-organized text. Headings, emphasis, and lists form the skeleton of all Markdown content.*

### 📜 Open Your Practice Scroll

1. Make a folder called `markdown-quest` and open it in VS Code with **File > Open Folder**.
2. In the Explorer side bar, select the **New File** icon next to the folder name, type `practice.md` and press Enter. The `.md` ending tells VS Code the file is Markdown.
3. Open the preview beside the file: press `Ctrl+K`, let go, then press `V` (on macOS, `Cmd+K` then `V`). `Ctrl+Shift+V` (`Cmd+Shift+V` on macOS) shows the preview in place of the text instead.
4. Type or paste each example in this quest into `practice.md`. The preview updates as you type; save often with `Ctrl+S` (`Cmd+S` on macOS).

To see GitHub's version as well, open a repository you own on GitHub, choose **Add file > Create new file**, name it `practice.md`, paste your text and select **Preview**. You do not have to commit it.

### 📝 Headings

```markdown
# Heading 1 (Page Title)
## Heading 2 (Major Section)
### Heading 3 (Subsection)
#### Heading 4 (Detail)
##### Heading 5 (Minor Detail)
###### Heading 6 (Smallest)
```

**Rule of thumb**: Use headings in order — never skip levels (e.g., don't jump from `#` to `###`).

### ✨ Paragraphs and Text Emphasis

Separate paragraphs with a blank line. Lines with no blank line between them join into one paragraph, so each example below has a blank line after it.

```markdown
**bold text**

*italic text*

***bold and italic***

~~strikethrough~~

`inline code`
```

**Renders as:**

**bold text**

*italic text*

***bold and italic***

~~strikethrough~~

`inline code`

### 📋 Lists

**Unordered (bullet) lists:**
```markdown
- Item one
- Item two
  - Nested item
  - Another nested item
- Item three
```

**Ordered (numbered) lists:**
```markdown
1. First step
2. Second step
3. Third step
   1. Sub-step a
   2. Sub-step b
```

**Task lists (checkboxes):**
```markdown
- [ ] Incomplete task
- [x] Completed task
- [ ] Another task
```

GitHub draws task list items as checkboxes. You can tick them in an issue or a comment; in a `.md` file they show the state you typed. VS Code's built-in preview has no task lists: it shows a bullet followed by the `[ ]` or `[x]` as typed.

### ✅ Checkpoint

With every example above pasted into `practice.md`, the preview shows six headings shrinking from `#` to `######`, the five styled lines, a bulleted list with two items indented under "Item two", a numbered list with two sub-steps under "Third step", and the task list. GitHub shows the same text like this:

![A dark page with six headings shrinking from "Heading 1 (Page Title)" to a gray "Heading 6 (Smallest)", the first two underlined by a thin rule; then bold, italic, bold and italic, struck-through and inline-code text on separate lines; a bulleted list with two items indented under "Item two"; a numbered list whose two sub-steps under "Third step" are numbered i and ii; and three checkboxes with only "Completed task" ticked](/assets/images/quests/0000/markdown-mastery/01-text-formatting-github.webp)

*Figure 1. Chapter 1 checkpoint, as GitHub shows it: the headings shrink, nested items are indented, sub-steps get roman numerals and the task list gets checkboxes.*

Now write a few lines of your own and check each one in the preview:

- [ ] Headings from H1 to H3 show in three shrinking sizes
- [ ] A paragraph with **bold** and *italic* words shows them heavy and slanted
- [ ] An unordered list shows its nested items indented under their parent
- [ ] A task list of three items shows checkboxes on GitHub, or `[ ]` text in VS Code

---

## 🧙‍♂️ Chapter 2: Links, Images, and Code — Connecting Content

*Now you'll learn to link to external resources, embed images, and format code — the elements that make documentation truly useful.*

### 🔗 Links

```markdown
<!-- Inline link -->
[GitHub](https://github.com)

<!-- Link with title (shows on hover) -->
[GitHub](https://github.com "Visit GitHub")

<!-- Reference-style link -->
[GitHub][gh-link]

[gh-link]: https://github.com

<!-- Auto-linked URL -->
<https://github.com>

<!-- Link to a heading in the same file -->
[Back to the top](#heading-1-page-title)
```

The `<!-- ... -->` lines are HTML comments: notes to yourself that neither renderer shows. Every heading gets an anchor you can link to: its text in lowercase, with punctuation removed and spaces turned into hyphens. So `# Heading 1 (Page Title)` becomes `#heading-1-page-title`, in VS Code and on GitHub alike.

### 🖼️ Images

```markdown
<!-- Inline image -->
![Alt text describing the image](path/to/image.png)

<!-- Image with title -->
![Logo](images/logo.png "Company Logo")

<!-- External image -->
![Octocat](https://myoctocat.com/assets/images/base-octocat.svg)
```

The first two point at files that are not in your folder, so the preview shows a broken-image icon and the alt text in their place. Copy a picture into `markdown-quest` and put its file name in the parentheses to see it appear. The third loads GitHub's Octocat from the web.

### 💻 Code Blocks

**Inline code** — wrap with single backticks:
```markdown
Use the `git commit` command to save changes.
```

**Fenced code blocks** — wrap with triple backticks and specify the language:

````markdown
```python
def hello():
    print("Hello, World!")
```

```bash
echo "Hello from the terminal"
```

```javascript
console.log("Hello, JavaScript!");
```
````

The language identifier enables syntax highlighting — always include it! Close each block with three backticks and nothing else on the line. With a word after them, the backticks do not close the block, and everything below turns into code.

### 💬 Blockquotes

```markdown
> This is a blockquote.
> It can span multiple lines.
>
> > Nested blockquotes work too.
```

> This is a blockquote.
> It can span multiple lines.

The first two lines join into one paragraph, because no blank line separates them. The line holding only `>` ends that paragraph, so the nested quote starts on its own.

### ✅ Checkpoint

The preview shows the five links as link text, two broken images and then the Octocat, the `git commit` sentence, three separate code blocks each colored for its language, and a quote with a second quote indented inside it. If everything after your first code block turned into code, one of your closing fences has something after its backticks.

- [ ] A link to your favorite website shows as link text, not as brackets and parentheses
- [ ] An image, from a URL or from a picture in your folder, shows in the preview
- [ ] A Python code block shows its keywords in color
- [ ] A blockquote with a meaningful quote has a bar down its left side

---

## 🧙‍♂️ Chapter 3: Tables, Separators, and Advanced Formatting

*With the basics mastered, you're ready for the advanced formatting that makes documentation professional and scannable.*

### 📊 Tables

```markdown
| Feature    | Markdown     | HTML         |
|------------|--------------|--------------|
| Bold       | `**text**`   | `<b>text</b>`|
| Italic     | `*text*`     | `<i>text</i>`|
| Code       | `` `code` `` | `<code>`     |
```

**Renders as:**

| Feature    | Markdown     | HTML         |
|------------|--------------|--------------|
| Bold       | `**text**`   | `<b>text</b>`|
| Italic     | `*text*`     | `<i>text</i>`|
| Code       | `` `code` `` | `<code>`     |

**Column alignment:**
```markdown
| Left-aligned | Center-aligned | Right-aligned |
|:-------------|:--------------:|--------------:|
| Left         |    Center      |         Right |
```

A colon on the left of the dashes aligns that column left, colons on both sides center it, and a colon on the right aligns it right.

### ➖ Horizontal Rules

```markdown
---
***
___
```

All three produce a horizontal line — use `---` for consistency. Leave a blank line above it: written directly under a line of text, `---` turns that text into a heading instead.

### 📝 Escaping Special Characters

To show Markdown symbols literally, use a backslash:

```markdown
\*not italic\*

\# not a heading

\[not a link\]
```

### 🔢 Footnotes (Extended Syntax)

```markdown
Here is a statement that needs a source[^1].

[^1]: This is the footnote with the reference.
```

GitHub turns `[^1]` into a small linked number and lists the note at the bottom of the page, with an arrow back to where you were. VS Code's built-in preview does not support footnotes and shows both lines as typed.

### 🖼️ HTML in Markdown

When Markdown isn't enough, you can use raw HTML:

```markdown
<details>
<summary>Click to expand</summary>

Hidden content goes here. Supports **Markdown** inside!

</details>
```

Keep the blank lines around the text inside: without them, the renderer treats that text as HTML and the `**Markdown**` stays as typed. Both renderers show the collapsible section. Neither runs scripts: GitHub disarms `<script>` tags and drops `style` attributes, and VS Code's preview blocks scripts by default.

### ✅ Checkpoint

The feature table has a bold header row over three columns, and each column of the alignment table lines up the way its colons say. Below them come three horizontal lines, the three escaped lines shown as typed without their backslashes, the footnote, and a "Click to expand" line that opens to show the hidden text. GitHub shows the two tables like this:

![Two bordered tables on a dark page. The first has bold headers Feature, Markdown and HTML over rows for Bold, Italic and Code, with the Markdown and HTML cells in code font. The second has bold headers Left-aligned, Center-aligned and Right-aligned over one row whose words Left, Center and Right sit at the left, middle and right of their cells](/assets/images/quests/0000/markdown-mastery/02-tables-github.webp)

*Figure 2. Chapter 3 checkpoint, as GitHub shows it: each table is a bordered grid, and Left, Center and Right sit where their colons put them.*

- [ ] A table of your own with at least 3 columns and 3 rows shows as a grid, not as lines of pipes
- [ ] A horizontal rule between two sections shows as a line across the page
- [ ] A `<details>` section opens when you click its summary and closes when you click again
- [ ] An escaped character shows as typed, with no backslash

---

## 🧙‍♂️ Chapter 4: Frontmatter — Metadata at the Top of the Scroll

*When your Markdown lives inside a real site — a blog, a wiki, a docs platform like Jekyll, Hugo, or this very IT-Journey codex — a hidden block of metadata at the very top tells the engine how to render, title, and categorize the page. That block is called **frontmatter**, and it's the bridge between plain Markdown and a published page.*

### 📜 The Frontmatter Block

Frontmatter is **YAML** enclosed between two `---` fences, and it must be the very first thing in the file:

```yaml
---
title: "Deploying Jekyll to Azure Cloud"
description: "Step-by-step guide to deploying a Jekyll site on Azure Static Web Apps, from creating the resource to watching your first build go live."
date: 2026-03-31T00:00:00.000Z
author: bamr87
categories:
  - devops
tags:
  - jekyll
  - azure
draft: false
---
```

Everything below the closing `---` is your normal Markdown body. The engine reads the metadata, then renders the rest.

### 🔑 Common Fields

| Field | Purpose |
|-------|---------|
| `title` | Page title — drives SEO and navigation |
| `description` | Short summary for search engines and previews |
| `date` / `lastmod` | When the page was first published and last changed |
| `categories` / `tags` | YAML lists that power filtering and discovery |
| `draft` / `published` | `draft: true` marks a work in progress, and Hugo leaves it out of the build. Jekyll ignores `draft` and leaves out a page with `published: false` |
| `layout` | Which template renders the page (e.g. `article`, `quest`, `default`) |

**Rule of thumb**: `categories` and `tags` are YAML **lists** — each item on its own line prefixed with `-`. At minimum, always include `title` and `description`.

Each site adds its own rules on top. This one, for example, wants dates with a time, as in the example above, and descriptions of 120 to 160 characters.

### 🛠️ Frontmatter Best Practices
- Always set a clear `title` and `description` — they drive SEO and link previews
- Keep a work in progress out of production with `draft: true` (Hugo) or `published: false` (Jekyll)
- Keep `categories` and `tags` consistent across pages so filtering works
- Update `lastmod` whenever you revise a page

### ✅ Checkpoint

Add a frontmatter block at the very top of `practice.md` with a `title`, a `description` and a `tags` list of at least two tags. VS Code's preview shows it as a small table above your first heading, with the tags as a bulleted list, and GitHub shows a table too. If the preview shows your fields as plain text between two horizontal lines instead, something sits above the first `---`: even one blank line stops VS Code from finding the block.

- [ ] The first line of `practice.md` is `---`, with nothing above it
- [ ] The preview shows your `title`, `description` and `tags` in a table

---

## 🎮 Mastery Challenges

### 🟢 Novice Challenge: Personal Profile Page
- [ ] Create a `profile.md` with your name as H1
- [ ] Add a short bio paragraph with bold and italic text
- [ ] Include a list of your skills
- [ ] Add links to your social profiles or projects

Here is one shape it can take. Write your own, then compare:

```markdown
# Ada Example

Hi, I'm Ada. I'm learning **IT from zer0** and I *love* tidy documentation.

## Skills

- Markdown
- Basic terminal commands
- Learning Git

## Find Me

- [My GitHub profile](https://github.com/your-username)
- [IT-Journey](https://it-journey.dev)
```

![A dark page with the name "Ada Example" as the largest heading over a thin rule, a one-line bio with "IT from zer0" in bold and "love" in italics, a "Skills" heading over three bullets, and a "Find Me" heading over two blue links](/assets/images/quests/0000/markdown-mastery/03-profile-page-github.webp)

*Figure 3. Novice challenge, as GitHub shows the example above: your name is the largest text, each section has its own heading, and your links are blue.*

### 🟡 Intermediate Challenge: Project README
- [ ] Create a complete `README.md` for a real or imaginary project
- [ ] Include: project title, description, installation steps, usage examples
- [ ] Add a table of features or commands
- [ ] Include at least one code block with the correct language spec
- [ ] Add a "Contributing" section with a task list

### 🔴 Advanced Challenge: Technical Tutorial
- [ ] Write a 500+ word tutorial in Markdown on any technical topic
- [ ] Use all elements learned: headings, lists, code blocks, tables, links, images
- [ ] Include a table of contents with anchor links
- [ ] Use blockquotes for tips and warnings
- [ ] Add footnotes for references, and check them on GitHub

## 🗺️ Next Steps in Your Journey

- ⚔️ [Advanced Markdown](/quests/0001/advanced-markdown/) — richer tables, footnotes, and kramdown, the renderer behind Jekyll sites like this one

## 📚 Resources

- [Markdown Guide — Syntax Reference with Basic and Extended Cheat Sheets](https://www.markdownguide.org/)
- [GitHub Docs — Basic Writing and Formatting Syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [GitHub Flavored Markdown Spec](https://github.github.com/gfm/)
- [CommonMark Specification](https://commonmark.org/)
- [Dillinger — Online Markdown Editor](https://dillinger.io/)
- [Markdown Tutorial — Interactive Practice](https://www.markdowntutorial.com/)
- [VS Code Markdown Features](https://code.visualstudio.com/docs/languages/markdown)

## 🤝 Quest Completion Checklist

Run the final check: open `practice.md` with the preview beside it and scroll from top to bottom. You should find the frontmatter table, the headings, the styled text, the lists, links, an image, colored code blocks, the quotes, both tables, the rules, the footnote (as typed, in VS Code) and the collapsible section. Compare the parts in Figures 1 and 2.

### Portfolio Artifacts Created
- [ ] **Practice File** — `practice.md` with all basic formatting
- [ ] **Project README** — Complete README.md for a project
- [ ] **Code Examples** — Properly formatted code blocks with language highlighting

### Skills Demonstrated
- [ ] **Text Formatting** — Headings, bold, italic, lists
- [ ] **Rich Content** — Links, images, blockquotes
- [ ] **Code Documentation** — Inline code and fenced blocks
- [ ] **Data Presentation** — Tables with alignment

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 0000 - Foundation & Init World]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[Terminal Fundamentals: Command Line Navigation Quest]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]

