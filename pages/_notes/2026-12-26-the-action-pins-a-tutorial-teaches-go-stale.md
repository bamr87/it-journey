---
title: The action pins a tutorial teaches go stale
description: "Notes from moving 137 GitHub Actions pins in IT-Journey quests to their Node 24 majors: find each major, diff its inputs, read its breaking changes."
date: '2026-12-26T12:00:00.000Z'
lastmod: '2026-12-26T13:00:00.000Z'
author: bamr87
categories:
- notes
tags:
- github-actions
- ci-cd
- quests
- maintenance
- ai
keywords:
- github actions versions
- node 24 runtime
- action.yml
- git ls-remote
- breaking changes
- tutorial maintenance
- claude code
excerpt: Old action pins still run, but learners copy them into new repositories. Here is how the quest examples moved to the current majors without guessing a single version.
permalink: /notes/github-actions/the-action-pins-a-tutorial-teaches-go-stale/
draft: true
published: false  # session draft: remove this line and set draft to false to publish
---
A workflow in a tutorial is not just an example. A learner copies it into a new repository and keeps it for years. So when the action versions in IT-Journey's quests fell behind, the cost was not a broken build today. It was 40 quests teaching old pins to every new reader. This session, run with Claude Code, moved them all to the current majors. This note covers the method, the breaking changes that mattered, and the dead ends.

## 🧭 Why the pins mattered now

GitHub's changelog of 2026-09-23, [Node 20 is no longer available in GitHub Actions](https://github.blog/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions/), says runners now run every JavaScript action on Node 24. It asks authors to update to the action versions built for it. An `actions/checkout@v4` step still works, because the runner forces it onto Node 24. But it is a version GitHub no longer tests that way, and it is what the quest taught.

Keep two Node versions apart:

- The **action runtime** is the `runs.using` line in the action's own `action.yml`, such as `node20` or `node24`. The changelog is about this one.
- The **project's Node** is the `node-version:` input you pass to `actions/setup-node`. That is your app's choice, and a pin bump does not change it.

The quests had both. Only the first was in scope.

## 1. Take an inventory before you change anything

Count every pin, grouped by action and version:

```bash
grep -rhoE "uses:\s*[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+@[A-Za-z0-9_.-]+" pages/_quests \
  | sed -E 's/uses:\s*//' | sort | uniq -c
```

That found 145 pins. A second pass, without the `uses:` prefix, found three more in prose, a bullet list that named `actions/checkout@v4` and `actions/setup-python@v5`: 148 in 46 files. Prose that names a version has to change with the code, or the page contradicts itself.

Two filters came next. Vendored quests (frontmatter with `source_repo` or `source_url`) are synced from upstream and must not be rewritten; none held a pin. The generated `pages/_quest-reports/` tree was skipped.

## 2. Ask the action's own repository, not your memory

The newest major is a fact you can look up anonymously. Tags give the version, and `action.yml` gives the runtime:

```bash
for a in checkout cache setup-node setup-python upload-artifact download-artifact github-script; do
  major=$(git ls-remote --tags --refs "https://github.com/actions/$a" \
    | sed 's#.*refs/tags/##' | grep -E '^v[0-9]+$' | sort -V | tail -1)
  runtime=$(curl -sfL "https://raw.githubusercontent.com/actions/$a/$major/action.yml" \
    | grep -E '^\s*using:' | head -1)
  echo "$a@$major ->$runtime"
done
```

Every old JavaScript pin turned out to be `node20` (or `node16` for `checkout@v3`), and every newest major `node24`. Composite actions show `using: composite`. For those, read which JavaScript action they wrap: `upload-pages-artifact@v5` wraps `upload-artifact` v7.

| Action | Old pin | New pin |
| --- | --- | --- |
| `actions/checkout` | v3, v4 | v7 |
| `actions/cache` | v4 | v6 |
| `actions/setup-node` | v4 | v7 |
| `actions/setup-python` | v5 | v7 |
| `actions/upload-artifact` | v4 | v7 |
| `actions/download-artifact` | v4 | v8 |
| `actions/github-script` | v7 | v9 |
| `actions/configure-pages` | v5 | v6 |
| `actions/deploy-pages` | v4 | v5 |
| `actions/upload-pages-artifact` | v3 | v5 |
| `actions/attest-build-provenance` | v1 | `actions/attest` v4 |

## 3. Diff the inputs between majors

A major bump is safe for an example when no input it uses was removed or changed its default. That is a mechanical check. Load both `action.yml` files and compare:

```python
import sys, yaml

old, new = (yaml.safe_load(open(p)) for p in sys.argv[1:3])
oi, ni = old.get("inputs") or {}, new.get("inputs") or {}
print("removed:", sorted(set(oi) - set(ni)))
print("added:", sorted(set(ni) - set(oi)))
for key in oi.keys() & ni.keys():
    if str(oi[key].get("default")) != str(ni[key].get("default")):
        print("default changed:", key, oi[key].get("default"), "->", ni[key].get("default"))
```

The only removal was `always-auth` in `setup-node`, and no quest used it. Then list the inputs the examples actually pass (`fetch-depth`, `ref`, `token`, `path`, `key`, `restore-keys`, `name`, `pattern`, `retention-days`, `include-hidden-files`, `subject-name`, `subject-digest`) and check each against the diff.

## 4. Read the release notes for what an input diff cannot see

Behavior changes do not show up in `action.yml`. These are the ones each example was checked against:

| Major | Change | Effect on the quests |
| --- | --- | --- |
| `checkout` v7 | Refuses to check out fork PR code under `pull_request_target` and `workflow_run` unless `allow-unsafe-pr-checkout: true` | The two `workflow_run` examples check out the default branch, not the fork's head, so they are unaffected |
| `download-artifact` v5 | A single artifact downloaded **by ID** now lands in `path/`, not `path/<name>/` | The examples download by name or pattern |
| `download-artifact` v8 | A digest mismatch now fails the step (`digest-mismatch: error`); files that are not zips are no longer unzipped | Artifacts come from `upload-artifact`, which zips by default |
| `upload-artifact` v7 | New `archive` input, default `true` | Existing usage is unchanged |
| `upload-pages-artifact` v4 | Dotfiles are left out unless `include-hidden-files: true` (added in v5) | A Jekyll `_site` has none by default |
| `github-script` v9 | `require('@actions/github')` fails, and `const getOctokit` is a syntax error | The scripts only `require('fs')` and `require('path')`, which still work |
| `attest-build-provenance` v4 | Now only a wrapper; its README says new workflows should use `actions/attest` | The example moved to `actions/attest@v4`, same inputs, provenance is its default mode |

The last row is the only example that changed beyond a version number. The action's own README sends new workflows elsewhere, and a learner's workflow is always a new one.

## 💥 What did not go to plan

- **The GitHub API was scoped to one repository.** The session could not call `repos/actions/*/releases`, and `curl` of the release pages returned 403. `git ls-remote` and `raw.githubusercontent.com` still worked for tags and files. A web-fetch agent read the 14 release pages.
- **A typo turned up during the bump, and the brand gate failed when it was fixed.** Two steps read `actions/GitHub-script@v7`. After they were lowercased, the repo's brand linter flagged them as spelling drift (`github` → `GitHub`), though they sit inside a YAML code block. The cause was the linter's fence parser. The YAML sample holds a Python heredoc with an indented `` ```json `` line, and the linter took that line as the end of the code block, then read the rest of the workflow as prose. Under CommonMark and kramdown, a closing fence has no info string and may be indented at most three columns, so the page itself rendered fine. The capital G was most likely someone satisfying a false positive. The fix went into the linter, not the quest. Run on the whole site, the corrected parser also surfaced two real findings in another quest's prose that the old one had hidden.
- **One example has a bug the version bump did not cause.** The attestation step reads `steps.push.outputs.digest`, but the `push` step never writes that output. That was left for its own change, so the pin bump stays easy to review.
- **Third-party actions were left alone.** `peaceiris/actions-gh-pages@v3` still declares `node16`, and `stefanzweifel/git-auto-commit-action@v5`, `release-drafter/release-drafter@v6` and `aws-actions/configure-aws-credentials@v4` declare `node20`. Each has a newer Node 24 major. They need the same input-and-release-notes check before they move.

## ✅ Verify

Re-run the inventory and confirm that no old first-party major is left:

```bash
grep -rhoE "uses:\s*actions/[a-z-]+@v[0-9]+" pages/_quests | sed -E 's/uses:\s*//' | sort | uniq -c
make quest-audit && make content-audit && make prose-oneline
```

The scan listed only the new majors, from `actions/checkout@v7` (78 steps) down to `actions/attest@v4` (one). All three gates passed, with the same warnings as `main` before the change.

## 🤖 Working with an AI agent on a version sweep

- **Make it cite a command for every version.** A model's memory of "the latest major" is stale by design. The agent read tags with `git ls-remote` and runtimes from `action.yml`, and the PR lists them.
- **Split the mechanical part from the judgment.** One `sed` pass did the 137 rewrites. The input diffs and release notes decided whether that pass was safe. Keep those as separate steps so a reviewer can check each.
- **Delegate the reading, keep the decision.** The release-page reader returned short findings per release. Each finding was then checked against the inputs the examples really use.
- **Ask for the table in the PR.** Old pin, new pin, and any example changed beyond the version. A reviewer can check that list in minutes.
- **When a gate fails on a correct change, debug the gate.** The quick way to get the brand check green was to put the capital G back. Reproducing the failure locally and diffing the linter's whole-site output before and after its fix showed that the linter was wrong, and what else its bug had been hiding.
