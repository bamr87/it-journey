---
title: Bridge two learning sites with a catalogue, not copies
description: "How Bashcrawl's lessons became resources on IT-Journey quests: a generated catalogue with stable ids, a synced data file, one include and a CI check."
date: '2026-12-18T18:00:00.000Z'
lastmod: '2026-12-18T18:00:00.000Z'
author: bamr87
categories:
- notes
tags:
- bashcrawl
- jekyll
- data-contracts
- documentation
- ai
keywords:
- learning resources
- generated catalogue
- stable ids
- jekyll data files
- liquid include
- documentation drift
- claude code
excerpt: Linking two learning sites by copying text rots within months. Publishing a small catalogue with stable ids, and checking it in CI, keeps the link honest.
permalink: /notes/bashcrawl/bridge-with-a-catalogue/
draft: true
published: false  # session draft: remove this line and set draft to false to publish
---
The request was short: bridge Bashcrawl's documentation and tutorials to IT-Journey as a resource for the relevant topics. Bashcrawl teaches the terminal through a dungeon crawl and a browser trainer; IT-Journey teaches IT through quests. Both cover `pwd`, pipes, permissions and Bash scripting, and IT-Journey already linked to Bashcrawl in a dozen places. This session, run with Claude Code across both repositories, replaced those hand-written links with a published catalogue and a checked include.

| Piece | Where | What it does |
| --- | --- | --- |
| The catalogue | bashcrawl `docs/generated/learning-resources.json` | Every course, arcade game, web door and guide, with a stable id and absolute URLs |
| The registry | bashcrawl `src/help/data/resources.yaml` | Names the doors and guides to publish; everything else is read from where it already lives |
| The contract | bashcrawl `docs/schemas/learning-resources.v1.md` | What a consumer may rely on: stable ids, additive changes within v1 |
| The copy | it-journey `_data/bashcrawl/resources.json` | Synced with `make bashcrawl-resources`, never edited by hand |
| The panel | it-journey `_includes/bashcrawl-resources.html` | Renders the ids a page names, on 16 quests and cheatsheets |
| The check | `make content-audit` | Fails when a page names an id the catalogue lacks |

## Copied text was already wrong

Before building anything, the session searched IT-Journey for every mention of Bashcrawl. The links were there, but much of what surrounded them described a Bashcrawl that no longer exists: a `./main.sh` launcher with `--interactive`, `--classic` and `--agent` modes, a Python TUI, and `lib/quests.sh` and `lib/state.sh` files. Bashcrawl had since moved to `./setup.sh`, `cd entrance && cat scroll` and a `bin/bashcrawl` launcher. The "Install & Play Locally" panel, shown on eleven chamber pages, told every reader to run a command that fails.

That is the normal fate of copied documentation. The copy is correct on the day it is written, the source keeps moving, and nothing connects the two. The fix is not a better copy. It is a link that a machine can check.

## Publish facts where they already live

The catalogue is a projection, like the other files in Bashcrawl's `docs/generated/`. Its generator reads each course's frontmatter for the title, level, summary and lessons, the arcade's game definitions for titles and concepts, and each guide's own H1 and `>` summary line. The only new hand-written data is the registry: which guides are worth publishing, and the site's URL.

```yaml
guides:
  - id: getting-started
    path: docs/getting-started.md
    audience: learn
```

A guide's words are edited in the guide, never in the registry. If someone rewrites the summary of `getting-started.md`, the catalogue picks it up on the next `make generate-contract-docs`, and `make validate-contracts` fails until they commit the regenerated file. That `--check` mode, which compares a fresh build against the committed file, is what keeps a projection from going stale.

## Ids are the contract, URLs are the payload

A consumer needs something that survives a rename. Titles change, files move, and the site will move to its own domain. So every entry carries a stable `id` (`navigator`, `pipelines`, `getting-started`) and absolute URLs that the producer owns. IT-Journey stores only ids in its pages:

```liquid
{% raw %}{% include bashcrawl-resources.html courses="navigator,reading" arcade="pathnav" guides="getting-started" %}{% endraw %}
```

When the Bashcrawl site moves, one line changes in its registry, the catalogue regenerates, IT-Journey syncs, and every link follows. No page is edited.

## Check the consumer offline

The sync needs the network; the check must not. `make bashcrawl-resources-check` reads the local copy, scans every page for the include, and fails on an id the catalogue lacks or a misspelt parameter such as `guide=` for `guides=`. It runs inside `make content-audit`, so a typo fails CI instead of quietly rendering an empty panel.

In Liquid, looking entries up by id keeps the page's order and skips unknown ids:

```liquid
{% raw %}{%- assign ids = include.courses | split: "," -%}
{%- assign list = "" | split: "" -%}
{%- for raw_id in ids -%}
  {%- assign id = raw_id | strip -%}
  {%- assign hit = site.data.bashcrawl.resources.courses | where: "id", id | first -%}
  {%- if hit -%}{%- assign list = list | push: hit -%}{%- endif -%}
{%- endfor -%}{% endraw %}
```

`"" | split: ""` is the idiom for an empty array, and Jekyll's `push` filter appends to it.

## Match resources to topics by what they teach

The mapping is editorial, so it lives with the consumer. Beginner quests got the courses that match their chapters: *Terminal Fundamentals* got navigation, file operations, reading and pipes, in chapter order. Bash scripting got the advanced shell course plus Bashcrawl's guide to its encounter scripts, which are real Bash to study. DevOps quests got something different: Bashcrawl's own runbooks as worked examples. The deployment-pipelines quest links its three-environment Azure Static Web Apps pipeline, the analytics quest its consent-first analytics guide, and the MCP quest its playtest server. A panel's `title` and `intro` say which kind it is: "Practice in Bashcrawl" or "Real-world example".

## What went wrong along the way

- **Bundler read the wrong config.** The repository tracks `.bundle/config` with a CI runner's path, and local `BUNDLE_PATH` loses to it. `bundle config set --local` silently rewrote the tracked file. The fix was `BUNDLE_APP_CONFIG` pointing at a scratch directory, and restoring the file.
- **The theme could not be downloaded.** `jekyll-remote-theme` fetches a zip from `codeload.github.com`, which the sandbox's proxy refused. A git clone of the theme worked, so the preview build overlaid the theme's `_layouts`, `_includes`, `_sass` and `assets` on a scratch copy of the site with `remote_theme` removed. Setting `remote_theme: null` in an extra config file does not work: Jekyll's config merge ignores nil values.
- **Two repos, one change.** The IT-Journey half depends on a file that only exists once the Bashcrawl half merges, so the first sync ran from the local checkout (`SOURCE=../bashcrawl/...`), and the pull requests say to merge Bashcrawl first.

## Working with an AI agent across repositories

- **Search the consumer before designing the producer.** The stale `main.sh` references turned a linking task into a drift problem, and that changed the design from "add links" to "publish a contract".
- **Let the governance tools write governed files.** Both repos generate their PRD's feature table from `features/features.yml`. The agent attached the fleet hub read-only to run `governance_lint.py prd-sync` rather than imitating the table by hand.
- **Make every claim checkable.** Each new intro sentence about Bashcrawl was checked against its features file or docs before it went on a page, and the launcher table was compared with `bin/bashcrawl help` output.
- **Keep scope honest.** Two pages, the agent-mode side quest and *bashrun and Beyond*, are built around the old launcher. Rewriting them is its own task; this change adds the current guides beside them and files the rewrite as a follow-up.

## Verify

```bash
# bashcrawl
make generate-contract-docs && make validate-contracts && make test
# it-journey
make bashcrawl-resources SOURCE=../bashcrawl/docs/generated/learning-resources.json
make content-audit && make quest-audit && make docs-check
python3 -m pytest scripts/content/test_bashcrawl_resources.py -q
```
