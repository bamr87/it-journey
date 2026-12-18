# Quest Figures and Screenshots

> The rules for images in quests: what a figure is for, how each kind is captured, where the files go, how to write alt text and captions, and the checks that enforce it.

This is the full specification behind §5 of the [quest instructions](../../.github/instructions/quest.instructions.md). The decisions are recorded in [ADR 0003](../adr/0003-quest-overhaul-skeleton-figures-and-verification.md). The limits are constants in `scripts/quest/quest_registry.py` (`FIGURE_*`), and `scripts/quest/quest_figures.py` enforces them.

## What a figure is for

1. **A figure is proof of state.** It shows what the learner should be looking at after a step. A figure with no step and no check attached is decoration and does not belong in a quest.
2. **Terminal text stays text.** Commands and their output go in fenced blocks, with the output pasted from a real run. Text in an image cannot be copied, searched or read aloud, and nothing flags it when the output changes. Use a terminal image only when layout or colour is the point: a prompt theme, `tmux` panes, a TUI.
3. **Diagrams stay Mermaid.** A diagram is never a screenshot. A page with one needs `mermaid: true`.
4. **Automate what the quest builds. Author, or borrow, what a third party owns.** A page the learner builds can be captured again on every run. A GitHub or cloud console screen cannot, so it carries a date and is checked again later.

## The four kinds of quest

| Kind | What the learner looks at | How the figure is made |
| --- | --- | --- |
| A | A page the quest builds | Captured automatically (`stack_capture.mjs`, then `quest_figures.py emit`) |
| B | A terminal session | Expected output as text. At most one terminal figure, where layout or colour matters |
| C | A third-party screen: GitHub, VS Code, a cloud console, an OS installer | Authored with a demo identity, or taken from openly licensed vendor documentation |
| D | Program output, configuration or a concept | Output as text; plots and dashboards saved from the run; Mermaid for concepts |

## Where figures go in a quest

- **A chapter checkpoint**, when the chapter's result is something to look at.
- **The completion checklist**: the finish-line figure, showing the whole result.
- **Inside a platform block** only when the figure is specific to that operating system. The environment switcher hides the other platforms' blocks, so a figure every reader needs goes outside them.
- **Never** in the opening hook, the rewards section or the resources section.

## Files

- **Folder:** `assets/images/quests/<level>/<slug>/`, where `<level>` and `<slug>` are the quest's. An epic hub in `codex/` uses its `level` too.
- **Name:** `NN-kebab-description.webp`, numbered in reading order.
- **Format:** WebP. SVG for a vector drawing that cannot be Mermaid.
- **Size:** at most 150 KB per image and 1.5 MB per quest, which is ten images at the cap. Capture at device scale factor 2, crop to the part that matters, and keep the long edge at 1,600 pixels or less. If the text in an image cannot be read at 390 pixels wide, crop tighter; the page lets a reader open any figure at full size.
- **Theme:** capture in a dark theme where the tool has one, because the site is always dark.
- **Every file in the folder is embedded in the quest.** An image nobody links is an error.

Vendor images are the exception to format and name: see below.

## Markup

Plain Markdown, so the quest still reads correctly on GitHub and in Obsidian:

```markdown
![Browser showing three blue cards in one row under a dark header that reads "Hello, CSS"](/assets/images/quests/0001/css-styling-basics/03-layout-desktop.webp)

*Figure 3. Chapter 3 checkpoint: at desktop width the cards sit three to a row.*
```

- **Alt text** says what is visible, for someone who cannot see it. Look at the image before you write it. It does not start with "Screenshot of", is not the file name, and never contains `{{` or `{%`.
- **The caption** is one italic line directly under the image. It names the step and says what to check, and it numbers the figure within the quest.
- **Inside a list item**, indent the image and its caption to the item's text so the list numbering survives.

The quest layout styles an image that stands alone in its paragraph as a figure, centres the italic line under it as a caption, and opens the image at full size on click or on Enter. That behaviour lives in `assets/css/quest-system.css` and `assets/js/quest-figures.js`.

## Third-party screens

A dedicated sandbox for testing, simulating and capturing quests is the goal. Until it exists there are two ways to illustrate a screen the project does not own.

**Vendor documentation images (the default for now).** Take the image from the vendor's openly licensed documentation, for example `MicrosoftDocs/azure-docs`, which is CC BY 4.0.

- Keep it unmodified: same pixels, same format. The WebP and file-name rules do not apply to it.
- Credit it in the caption with the source article and the licence.
- Treat it as a placeholder. It shows the vendor's example, not the learner's own screen, and a sandbox capture replaces it when one can be made.
- Give it `class: vendor` in the folder's `manifest.yml`, with `source` and `licence`.

**Authored captures.** When you capture the screen yourself:

- Use a dedicated demo identity. No real user name, email address, host name, IP address, token or billing detail may appear, including in browser tabs and window titles.
- Crop to the control the step is about.
- Record the date and the tool version in `manifest.yml` with `class: authored`. A third-party screen changes without notice, so an authored figure is checked again six months after its date.

## The manifest

Each figure folder may hold a `manifest.yml`. `quest_figures.py emit` writes it for captured figures; add entries for the others by hand.

```yaml
quest: /quests/0001/css-styling-basics/
figures:
  - file: 03-layout-desktop.webp
    class: captured            # captured | authored | vendor
    tool: scripts/quest/stack_capture.mjs
    step: 9
    chapter: 'Chapter 3: Layout - Flexbox and Grid'
    viewport: desktop
    captured: '2026-12-18'
    sha256: …
  - file: budget-alert.png
    class: vendor
    source: https://learn.microsoft.com/azure/cost-management-billing/…
    licence: CC BY 4.0
    captured: '2026-12-18'
```

A figure with no manifest entry is treated as `vendor` when its caption credits a source or a licence, and as `authored` otherwise.

## Capturing a page the quest builds

```bash
make quest-steps QUEST=pages/_quests/0001/css-styling-basics.md       # writes steps.json
node scripts/quest/stack_capture.mjs --steps steps.json --scale 2     # walks the quest in a sandbox, writes captures/
python3 scripts/quest/quest_figures.py emit --scale 2 --dry-run       # shows which captures become figures
python3 scripts/quest/quest_figures.py emit --scale 2                 # writes the WebP files and manifest.yml
```

`emit` takes the last desktop capture of each chapter. Name the captures yourself with `--pick 6:desktop,12:mobile` when a different step shows the result better. It trims the empty page below the content, converts to WebP and prints the Markdown to paste. The alt text and the caption are left for you, because they have to be written by someone who looked at the image.

`steps.json` and `captures/` are scratch output and are gitignored.

## Converting older images

```bash
python3 scripts/quest/quest_figures.py convert pages/_quests/1000/forge-your-own-dev-server.md
```

This re-encodes the quest's authored PNG and JPEG figures as WebP, removes the originals and repoints the quest. Vendor images are left alone.

## The check

```bash
make quest-assets-check                    # every quest
make quest-assets-check PATHS=pages/_quests/0001/css-styling-basics.md
```

| Finding | Level |
| --- | --- |
| An image whose file is not in the repo | Error |
| An image with no alt text, or with Liquid in its alt text | Error |
| A figure stored in another quest's folder | Error |
| A captured or authored figure over 150 KB, or a quest over 1.5 MB | Error |
| A file in the quest's folder that the quest does not embed | Error |
| A captured or authored figure that is not WebP or SVG | Warning |
| A file name that is not `NN-kebab-description.ext` | Warning |
| No italic caption line under the image | Warning |
| Alt text that is a file name, is very short, or starts "Screenshot of" | Warning |
| An image kept outside `assets/images/quests/<level>/<slug>/` | Warning |
| A vendor image over 150 KB, or with no credit in its caption | Warning |

The check is not part of `make content-audit` yet. It becomes blocking for changed quests once the existing warnings are cleared (overhaul plan, P5.1).
