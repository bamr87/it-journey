---
title: 'CSS Styling Basics: Selectors, the Box Model & Layout'
author: IT-Journey Team
description: 'Master CSS fundamentals: selectors, the box model, flexbox and grid, responsive media queries, and custom properties through hands-on examples.'
excerpt: Style and lay out web pages with CSS selectors, the box model, flexbox, grid, and variables.
preview: /images/previews/css-styling-basics-visual-design-fundamentals-desc.webp
date: '2025-11-29T22:51:57.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '0001'
difficulty: 🟢 Easy
estimated_time: 60-75 minutes
primary_technology: css
quest_type: main_quest
quest_series: Web Development Fundamentals
quest_line: The Web Fundamentals Codex
quest_arc: Forging Your First Website
quest_dependencies:
  required_quests: []
  recommended_quests: []
  unlocks_quests:
  - /quests/0001/javascript-fundamentals/
  - /quests/0001/bootstrap-framework/
skill_focus: frontend
learning_style: hands-on
prerequisites:
  knowledge_requirements:
  - Basic command line navigation
  - Comfort creating and editing HTML files
  system_requirements:
  - Modern OS (macOS, Windows 10+, Linux)
  - A modern web browser with developer tools
  skill_level_indicators:
  - No prior CSS experience required
validation_criteria:
  completion_requirements:
  - All primary objectives completed
  - A responsive page laid out with flexbox or grid
  skill_demonstrations:
  - Can target elements with class, id, and descendant selectors
  - Can build a responsive layout with a media query
  knowledge_checks:
  - Understands the box model (content, padding, border, margin)
  - Can define and reuse a CSS custom property
permalink: /quests/0001/css-styling-basics/
categories:
- Quests
- Frontend
- CSS
- Beginner
tags:
- '0001'
- css
- flexbox
- css-grid
- responsive-design
- frontend
- main_quest
- hands-on
- beginner
keywords:
  primary:
  - '0001'
  - css
  - flexbox
  - css-grid
  secondary:
  - responsive-design
  - frontend
  - main_quest
  - hands-on
  - beginner
fmContentType: quest
draft: false
comments: true
sub_title: 'Level 0001 (1) Quest: Main Quest - CSS'
rewards:
  badges:
  - 🏆 Style Smith - Gave a raw page color, space, and structure
  - 🌱 Sprout of Layout - Internalized the box model and flexbox
  skills_unlocked:
  - 🛠️ Responsive Layout Design
  - 🧠 The CSS Box Model
  progression_points: 50
  unlocks_features:
  - Access to the framework and scripting quests of Level 0001
layout: quest
verified:
  date: '2026-12-18'
  by: scripts/quest/stack_capture.mjs (Claude Code session)
  environment: linux, headless Chromium
  versions:
    chromium: 158.0.8127.88
    playwright: 1.63.0
redirect_from:
- /quests/0010/css-styling-basics/
- /quickstart/styling-navigation/
environment:
  os:
  - macos
  - windows
  - linux
  - cloud
  shell:
  - zsh
  - bash
  - powershell
  variables:
    project_dir: css-quest
---
*Greetings, brave adventurer! Welcome to **CSS Styling Basics** - the quest where a plain, gray wall of text transforms into something people actually want to look at. HTML is the skeleton of a web page; **CSS** (Cascading Style Sheets) is the robe, the colors, and the architecture. With it you control every pixel: spacing, typography, layout, and how the whole thing reshapes itself on a phone versus a wide monitor.*

*Whether you have never centered a `<div>` in your life or you want to finally understand why your layouts break, this adventure will teach you the rules of the cascade and the modern tools - flexbox and grid - that make layout sane.*

## 📖 The Legend Behind This Quest

*In the web's earliest days, styling was tangled directly into HTML with `<font>` tags and table layouts - a brittle, repetitive mess. Then a separation of concerns was decreed: HTML for structure, CSS for presentation. Suddenly one stylesheet could restyle a thousand pages. The word "Cascading" is the heart of it: many rules can apply to one element, and CSS has clear laws deciding which one wins. Master those laws and the box model beneath them, and you command the entire look of the web.*

*This quest teaches selectors, the box model, flexbox and grid layout, responsive design, and custom properties - the foundation every visual change you ever make rests upon.*

## 🎯 Quest Objectives

By the time you complete this journey, you will have mastered:

### Primary Objectives (Required for Quest Completion)
- [ ] **Selectors** - Target exactly the elements you mean with class, id, and combinators
- [ ] **The Box Model** - Control content, padding, border, and margin with confidence
- [ ] **Flexbox & Grid** - Lay out rows and full two-dimensional layouts
- [ ] **Responsive Design** - Make one page look right on phone, tablet, and desktop

### Secondary Objectives (Bonus Achievements)
- [ ] **Custom Properties** - Define reusable CSS variables for color and spacing
- [ ] **Specificity** - Predict which rule wins when several apply
- [ ] **Transitions** - Add smooth hover and state changes

### Mastery Indicators
You'll know you've truly mastered this quest when you can:
- [ ] Explain the four layers of the box model from the inside out
- [ ] Center an element horizontally and vertically without searching for the trick
- [ ] Add a media query that changes the layout below a chosen width

## 🗺️ Quest Prerequisites

You need a text editor and a browser with developer tools. There is nothing to install: CSS runs in the browser. The sidebar lists what this quest assumes you already know. No CSS experience is expected, only that you can create and edit an HTML file.

## 🌍 Choose Your Adventure Platform

*Like HTML and JavaScript, CSS needs nothing but a browser. Pick how you want to edit and preview.*

### 🍎 macOS Kingdom Path

<details markdown="1">
<summary>Click to expand macOS instructions</summary>

```bash
# Make a project folder with an HTML and a CSS file
mkdir -p ~/css-quest && cd ~/css-quest
touch index.html styles.css
open index.html
```

**macOS-Specific Notes:**
- Open DevTools with `Cmd + Option + I` and use the **Elements** tab to inspect styles live.
- The **Styles** pane lets you edit CSS in the browser to experiment quickly.

</details>

### 🪟 Windows Empire Path

<details markdown="1">
<summary>Click to expand Windows instructions</summary>

```powershell
# Make a project folder with an HTML and a CSS file
mkdir $HOME\css-quest; cd $HOME\css-quest
New-Item index.html, styles.css
Start-Process index.html
```

**Windows-Specific Notes:**
- Open DevTools with `F12`, then the **Elements** tab to inspect the box model.
- Hover an element in the inspector to see its margin and padding highlighted.

</details>

### 🐧 Linux Territory Path

<details markdown="1">
<summary>Click to expand Linux instructions</summary>

```bash
# Make a project folder with an HTML and a CSS file
mkdir -p ~/css-quest && cd ~/css-quest
touch index.html styles.css
xdg-open index.html
```

**Linux-Specific Notes:**
- Open DevTools with `Ctrl + Shift + I` and use the box-model diagram in the inspector.
- Toggle device mode to preview how your responsive rules behave on small screens.

</details>

### ☁️ Cloud Realms Path

<details markdown="1">
<summary>Click to expand Cloud/Container instructions</summary>

No setup is needed. Open [CodePen](https://codepen.io) and use its HTML panel wherever this quest says `index.html` and its CSS panel wherever it says `styles.css`. The preview updates as you type.

**Cloud-Specific Notes:**
- Online editors render instantly, so you see each property's effect immediately.
- CodePen and JSFiddle both keep your HTML and CSS in separate, labeled panes.

</details>

## 🧙‍♂️ Chapter 1: Selectors & the Box Model - Targeting and Spacing

*CSS works by matching **selectors** to elements and applying rules. Once you have matched an element, the **box model** governs its size and spacing.*

### ⚔️ Skills You'll Forge in This Chapter
- The common selector types and how to combine them
- The four layers of the box model
- Why `box-sizing: border-box` saves you pain

### 🏗️ Wiring HTML to CSS

In `index.html`, link your stylesheet and add some structure:

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <link rel="stylesheet" href="styles.css" />
    <title>CSS Quest</title>
  </head>
  <body>
    <header class="site-header">
      <h1 id="hero">Hello, CSS</h1>
    </header>
    <main>
      <p class="lead">A paragraph styled by a class.</p>
    </main>
  </body>
</html>
```

Now in `styles.css`, target those elements three different ways:

```css
/* Type selector: every <p> on the page */
p {
  line-height: 1.6;
}

/* Class selector: any element with class="lead" */
.lead {
  font-weight: bold;
  color: #334155;
}

/* ID selector: the single element with id="hero" */
#hero {
  font-size: 2.5rem;
}

/* Descendant combinator: <h1> inside .site-header only */
.site-header h1 {
  margin: 0;
}
```

The **box model** is the rectangle every element occupies, in four layers from the inside out: **content → padding → border → margin**.

```css
.lead {
  /* Make padding and border count INSIDE the declared width.
     Without this, width:300px + padding spills past 300px. */
  box-sizing: border-box;

  width: 300px;
  padding: 16px;       /* space inside the border */
  border: 2px solid #94a3b8;
  margin: 24px auto;   /* space outside the border; auto centers it */
}
```

### ✅ Checkpoint

Save both files and reload `index.html`. You should see the heading, and under it one bold line of text inside a gray border, centered on the page.

![Browser page with the heading "Hello, CSS" in black on white and, centered below it, a box with a thin gray border holding the bold text "A paragraph styled by a class."](/assets/images/quests/0001/css-styling-basics/01-selectors-the-box-model-desktop.webp)

*Figure 1. Chapter 1 checkpoint: the paragraph is bold, bordered and centered, with space between its text and its border.*

Open DevTools and select the paragraph. The box model diagram shows the four layers with the values you wrote: a content box 264 pixels wide, 16 pixels of padding, a 2-pixel border and a 24-pixel margin above and below. The content is 264 and not 300 because `border-box` makes the padding and border count inside the declared width: 300 − (2 × 16) − (2 × 2) = 264.

### 🔍 Knowledge Check: Selectors & Box Model
- [ ] Name the four layers of the box model from inside out.
- [ ] What does `box-sizing: border-box` change about how width is calculated?
- [ ] Which selector is more specific: `.lead` or `#hero`?

### ⚡ Quick Wins and Checkpoints
- [ ] **Linked a stylesheet**: Your CSS file affects the page
- [ ] **Read the box model**: You inspected padding and margin in DevTools

## 🧙‍♂️ Chapter 2: Flexbox & Grid - Modern Layout

*For years, centering and aligning were dark arts. **Flexbox** (one dimension - a row or a column) and **Grid** (two dimensions - rows and columns at once) ended that era.*

### ⚔️ Skills You'll Forge in This Chapter
- Aligning items in a row with flexbox
- Centering content on both axes at once
- Building a responsive card grid

### 🏗️ Flexbox: A Navigation Bar

```css
/* The PARENT becomes a flex container; children become flex items */
.site-header {
  display: flex;
  justify-content: space-between; /* spread items along the main axis */
  align-items: center;            /* center them on the cross axis */
  gap: 1rem;                      /* even spacing between items */
  padding: 1rem;
  background: #0f172a;
  color: white;
}
```

Centering anything - the move people search for endlessly - is two lines:

```css
.center-box {
  display: flex;
  justify-content: center; /* horizontal */
  align-items: center;     /* vertical */
  min-height: 200px;
}
```

### 🏗️ Grid: A Responsive Card Layout

Grid shines for full layouts. This single rule makes cards that wrap automatically:

```css
.card-grid {
  display: grid;
  /* As many columns as fit, each at least 200px, sharing leftover space */
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
}
```

Add this HTML inside `<main>` and watch the cards reflow as you resize the window:

```html
<section class="card-grid">
  <article class="card">Card 1</article>
  <article class="card">Card 2</article>
  <article class="card">Card 3</article>
  <article class="card">Card 4</article>
</section>
```

### ✅ Checkpoint

Reload the page. You should see the heading in a dark bar across the top, and the four cards as plain text laid out in a row. They get their color in the next chapter.

![The same page with the heading now white on a dark navy bar across the top, the bordered paragraph below it, and the plain text "Card 1" to "Card 4" spaced evenly in one row](/assets/images/quests/0001/css-styling-basics/02-flexbox-grid-desktop.webp)

*Figure 2. Chapter 2 checkpoint: the header is a dark bar and the four cards share one row.*

### 🔍 Knowledge Check: Flexbox & Grid
- [ ] When would you reach for flexbox versus grid?
- [ ] Which property centers items along the cross axis in flexbox?
- [ ] What does `minmax(200px, 1fr)` do in a grid template?

### ⚡ Quick Wins and Checkpoints
- [ ] **Built a flex row**: You aligned a header with flexbox
- [ ] **Built a responsive grid**: Cards reflow as the window resizes

## 🧙‍♂️ Chapter 3: Responsive Design & Custom Properties - One Page, Every Screen

*A responsive page adapts to its container. **Media queries** apply rules only at certain sizes, and **custom properties** (CSS variables) let you define a value once and reuse it everywhere.*

### ⚔️ Skills You'll Forge in This Chapter
- Writing a mobile-first media query
- Defining and using CSS variables
- Adding a smooth transition

### 🏗️ Variables and a Media Query

Define variables on `:root` so the whole document can read them:

```css
:root {
  --brand: #2563eb;
  --space: 1rem;
  --radius: 8px;
}

.card {
  background: var(--brand);
  color: white;
  padding: var(--space);
  border-radius: var(--radius);
  transition: transform 0.2s ease; /* smooth hover */
}

.card:hover {
  transform: translateY(-4px); /* lift on hover */
}
```

A **media query** changes layout below a chosen width. Mobile-first means you write the small-screen styles first, then enhance for larger screens.

Add the next block to the end of `styles.css`. It sets `grid-template-columns` on `.card-grid` again, and that is deliberate. When two rules have the same selector and set the same property, the one that comes later in the file wins. This is the **cascade**. The rule from Chapter 2 still supplies `display: grid` and `gap`; this one takes over the columns. If you would rather have one rule per property, delete the `grid-template-columns` line from the Chapter 2 rule.

```css
/* Base (mobile): a single column */
.card-grid {
  grid-template-columns: 1fr;
}

/* Tablet and up: two columns */
@media (min-width: 600px) {
  .card-grid {
    grid-template-columns: 1fr 1fr;
  }
}

/* Desktop and up: three columns */
@media (min-width: 960px) {
  .card-grid {
    grid-template-columns: 1fr 1fr 1fr;
  }
}
```

Resize the browser across those breakpoints and the column count changes. That single technique is the backbone of every responsive site.

### ✅ Checkpoint

Reload the page. The cards are now blue with rounded corners, and they lift slightly when you hover over one. At desktop width you should see three cards in a row with the fourth below them. Narrow the window below 600 pixels and they stack in a single column.

![The page at desktop width: three blue cards with rounded corners in one row, labelled Card 1 to Card 3, and Card 4 alone in a second row](/assets/images/quests/0001/css-styling-basics/03-responsive-design-custom-properties-desktop.webp)

*Figure 3. Chapter 3 checkpoint, wide window: three columns, so the fourth card wraps to a new row.*

![The page at phone width: the dark header, the bordered paragraph, and the four blue cards stacked one above another in a single column](/assets/images/quests/0001/css-styling-basics/04-responsive-design-custom-properties-mobile.webp)

*Figure 4. Chapter 3 checkpoint, 390 pixels wide: one column.*

### 🔍 Knowledge Check: Responsive & Variables
- [ ] What does "mobile-first" mean for the order of your CSS?
- [ ] How do you read a custom property defined on `:root`?
- [ ] What does the `transition` property animate, and what triggers it here?

## 🧙‍♂️ Chapter 4: Theming with Custom Properties - One Switch, a New Look

*Once your colors and spacing live in custom properties, you can re-skin an entire interface by changing those variables in one place. This is exactly how site themes - including the one running IT-Journey - offer "skins" like light, dark, and high-contrast: a single set of variables drives the whole page.*

Define a base palette on `:root`, then override just the colors inside a media query or a theme class. Add this to the end of `styles.css`. It is a second `:root` block, and it works with the first one: it adds `--bg` and `--text`, and because it comes later it replaces the `--brand` value from Chapter 3. `--space` and `--radius` are untouched.

```css
:root {
  --bg: #f9f9f9;
  --text: #111111;
  --brand: #007bff;
}

/* A "dark skin": flip only the variables, not every rule */
[data-theme="dark"] {
  --bg: #111111;
  --text: #f9f9f9;
  --brand: #2563eb;
}

body {
  background: var(--bg);
  color: var(--text);
}

a {
  color: var(--brand);
}
```

Toggling `data-theme="dark"` on the `<html>` element re-themes the whole page without touching a single rule below `:root`. You can even respect the visitor's system preference automatically:

```css
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #111111;
    --text: #f9f9f9;
  }
}
```

The same idea scales: a `--space` scale, a `--radius`, and a handful of color tokens become the single source of truth for an entire design - change a token, change everything that references it.

### ✅ Checkpoint

Reload the page. The background is now a light gray and the cards are a brighter blue, because every rule that reads `--bg` or `--brand` picked up the new value. If your system is set to dark mode, the `prefers-color-scheme` block flips the background to near-black and the text to near-white.

![The page at desktop width after theming: the background is light gray instead of white and the four cards are a brighter blue](/assets/images/quests/0001/css-styling-basics/05-theming-with-custom-properties-desktop.webp)

*Figure 5. Chapter 4 checkpoint: one new `:root` block changed the background and the card color without touching the card rule.*

### 🔍 Knowledge Check: Theming
- [ ] Why does overriding variables on a theme selector re-skin the page without rewriting every rule?
- [ ] What does `prefers-color-scheme: dark` let you detect?

## 🎮 Mastery Challenges

### 🟢 Novice Challenge: Style a Card
**Objective**: Take a plain `<article>` and turn it into a styled card.

**Requirements**:
- [ ] Add padding, a border or shadow, and rounded corners
- [ ] Use a class selector, not inline styles
- [ ] Set `box-sizing: border-box`

**Validation**: The card has visible internal spacing and a defined width that includes its padding.

### 🟡 Intermediate Challenge: Responsive Grid
**Objective**: Build a card grid that is one column on mobile and three on desktop.

**Requirements**:
- [ ] Use CSS grid for the layout
- [ ] At least two media-query breakpoints
- [ ] Even `gap` spacing between cards

**Validation**: Resizing the window changes the number of columns at your breakpoints.

### 🔴 Advanced Challenge: Themed Component
**Objective**: Build a small component themed entirely through custom properties.

**Requirements**:
- [ ] Define at least three variables on `:root`
- [ ] Reference them throughout the component
- [ ] Add a `:hover` transition

**Validation**: Changing one variable on `:root` updates the component's color or spacing everywhere it is used.

## 🗺️ Next Steps in Your Journey

**Continue the Main Story**:
- 🎯 [JavaScript Fundamentals](/quests/0001/javascript-fundamentals/) - Make your styled page interactive

**Explore Side Adventures**:
- ⚔️ [Bootstrap Framework](/quests/0001/bootstrap-framework/) - Pre-built, responsive components
- ⚔️ [Advanced Markdown](/quests/0001/advanced-markdown/) - Rich content for the pages you style

### Character Class Recommendations

**💻 Software Developer**: Continue to [JavaScript Fundamentals](/quests/0001/javascript-fundamentals/)  
**🏗️ System Engineer**: Explore [Bootstrap Framework](/quests/0001/bootstrap-framework/)  
**🎨 Frontend Specialist**: Master [Bootstrap Framework](/quests/0001/bootstrap-framework/)  

## 📚 Resources

### Official Documentation
- [MDN CSS Reference](https://developer.mozilla.org/en-US/docs/Web/CSS) - Every property, documented
- [MDN: The Box Model](https://developer.mozilla.org/en-US/docs/Learn/CSS/Building_blocks/The_box_model) - Spacing fundamentals
- [MDN: CSS Grid Layout](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout) - Two-dimensional layout

### Community Resources
- [CSS-Tricks: A Complete Guide to Flexbox](https://css-tricks.com/snippets/css/a-guide-to-flexbox/) - The classic flexbox cheat sheet
- [CSS-Tricks: A Complete Guide to Grid](https://css-tricks.com/snippets/css/complete-guide-grid/) - The grid companion
- [Flexbox Froggy](https://flexboxfroggy.com/) - Learn flexbox by playing a game

### Learning Materials
- [Grid Garden](https://cssgridgarden.com/) - A game for learning CSS grid
- [web.dev: Learn CSS](https://web.dev/learn/css/) - A modern, structured course

## 🤝 Quest Completion Checklist

Run the final check. Open `index.html` in a wide browser window, then narrow it to phone width. The finished page should match Figure 5 when wide and this when narrow:

![The finished page at phone width: dark header, bordered paragraph and four bright blue cards in a single column on a light gray background](/assets/images/quests/0001/css-styling-basics/06-theming-with-custom-properties-mobile.webp)

*Figure 6. The finish line at 390 pixels wide. Figure 5 shows the same page in a wide window.*

- [ ] The header is a dark bar, and the lead paragraph sits in a centered, bordered box
- [ ] The cards are three to a row on a wide window and one to a row on a narrow one
- [ ] ✅ Completed all primary objectives
- [ ] ✅ Built a responsive layout with flexbox or grid
- [ ] ✅ Answered all knowledge check questions
- [ ] ✅ Completed at least one mastery challenge
- [ ] ✅ Explored the resource library
- [ ] ✅ Identified your next quest in the journey

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 001 - Journeyman Challenges]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Unlocks:** [[JavaScript Fundamentals: Variables, Functions & the DOM]] · [[Bootstrap Framework: Build Responsive Sites Fast]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
