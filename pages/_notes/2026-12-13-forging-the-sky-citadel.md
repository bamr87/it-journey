---
title: Forging a certification epic with an AI pair
description: "How a long Azure Solutions Architect study plan became an eight-chapter quest, and how every command, template and fact in it was checked against tools."
date: '2026-12-13T00:00:00.000Z'
lastmod: '2026-12-13T03:00:00.000Z'
author: bamr87
categories:
- notes
tags:
- azure
- certification
- ai
- bicep
- quest-design
- verification
keywords:
- azure solutions architect expert
- az-104 and az-305
- ai pair programming
- verifying generated code
- bicep linting
- quest design
excerpt: A study plan became The Sky Citadel, and the AI pair checked its own work against real tools instead of its memory.
permalink: /notes/ai-pair/forging-the-sky-citadel/
draft: true
published: false
---
The request was one sentence and a long document: turn a deep dive on the Microsoft Certified Azure Solutions Architect Expert credential into an epic quest. The document covered the two exams (AZ-104 and AZ-305), their domain weights, a 12-week study plan, a capstone idea built on an open source ERP, sample questions, a budget and a career roadmap. This note records how it became [The Sky Citadel](/quests/codex/sky-citadel/), what was checked and how, and what worked when building it with an AI pair.

## Shape before prose

The first decision was structural, and it came from the repository, not from the source document. IT-Journey's epic quests are a hub page in `pages/_quests/codex/` plus one `main_quest` chapter per binary level, so a campaign runs *through* the level hubs instead of sitting in one bucket. The study plan had eight phases, and Levels 1000 to 1111 are exactly eight levels. That gave the campaign its spine:

| Act | Exam | Chapters | Levels |
|---|---|---|---|
| The Administrator's Oath | AZ-104 | Identity and governance, networking, compute and storage, monitoring and recovery | 1000–1011 |
| The Architect's Ascent | AZ-305 | Landing zones, data, business continuity, the capstone | 1100–1111 |

Two smaller rules from the repository shaped the writing. Fantasy terms come from the [Codex Glossary](/quests/codex/glossary/), and a new coinage lands there first, so five terms (the Landing Ground, the Charter, Citadel-raising, the Misconfig Hydra and the Gilded Colossus) were added to the glossary before any chapter used them. And each chapter's level hub has its own theme, so chapters whose topic differs say so in one line instead of pretending to fit.

The capstone needed a real workload. The source suggested an open source accounting system, and [DjangoERP](https://github.com/bamr87/djangoerp) fit: Django, PostgreSQL, Celery, a double-entry ledger and a `prod` Docker stage. Reading its settings before writing about it paid off at once. Its production settings redirect HTTP to HTTPS, and Azure Container Apps terminates TLS at its ingress, so Django sees plain HTTP from the proxy and redirects forever. The quest now sets `SECURE_SSL_REDIRECT=False` and explains why, which is a lesson about proxies that applies well beyond Azure.

## Check the tools, not the memory

Cloud CLIs change monthly, and a quest that invents a flag fails its reader on step one. So the AI pair installed the real tools in a scratch virtual environment and checked against them:

```bash
python3 -m venv venv && ./venv/bin/pip install azure-cli    # Azure CLI 2.94.1
./venv/bin/az bicep install                                  # Bicep 0.49.2
./venv/bin/az containerapp create --help | grep -E "^\s+--[a-z-]+"
./venv/bin/az bicep build --file hub-spoke.bicep --stdout > /dev/null
./venv/bin/az bicep lint --file hub-spoke.bicep
```

No Azure subscription was involved. `--help` needs no sign-in, and `az bicep build` and `lint` compile and type-check a template offline. That loop caught real errors before any reader could hit them:

- **A duplicate identifier.** A parameter and a resource were both named `allowedLocations`. Bicep refuses that; a reader would have met it at deployment time.
- **A value unknown at start time.** A loop built Key Vault URLs from the vault's runtime `properties.vaultUri`, and Bicep rejected it (`BCP182`). The fix builds the URL from the vault's name and `environment().suffixes.keyvaultDns`, which Bicep knows before deployment starts.
- **Flags that exist, and defaults that matter.** `az acr create --help` showed a newer `--role-assignment-mode` option; its default (`rbac`) is what keeps the `AcrPull` role working, so the quest relies on the default with confidence instead of hope.

The same habit applied to everything else that could be checked:

- **Built-in policy IDs** came from the `Azure/azure-policy` repository's JSON definitions, along with their parameter names (`listOfAllowedLocations`, `tagName`).
- **The ledger SQL** ran against a throwaway local PostgreSQL 16 cluster. The deferred constraint trigger refused the unbalanced entry at `COMMIT` exactly as the quest says it will.
- **The calculators** (`carve.py`, `decide.py`, `sla.py`, `dr_econ.py`) ran, and `carve.py` was also run against a deliberately broken plan to prove it fails.
- **Exam facts** were searched rather than recalled. That confirmed the skills outlines dated April 17, 2026, the domain weights, the AB-100 exam, practice assessments moving to AI Skills Navigator, and Microsoft Learn being available inside associate and expert exams. It also surfaced a change the source document did not mention: since March 31, 2026, new virtual networks create private subnets by default, so a VM with no public IP has no implicit internet route.

## The cost model taught two lessons

The capstone prices itself from Azure's public Retail Prices API, which needs no sign-in. The first runs failed with HTTP 429: the API rate-limits bursts. The script gained a short exponential backoff, a fix every reader will need too.

The second lesson was worse and more useful. The first PostgreSQL line matched every General Purpose vCore meter and took the highest price, which belonged to a 96-vCore server. The estimate came out at about $14,000 a month. Listing the matched meters showed the problem, and the filter now pins the product and `skuName eq '2 vCore'`. The finished script prints the meter it matched beside every line, so a reviewer checks the source instead of trusting a total. A cost model that hides its sources is not a cost model.

## Make the boss fight deterministic

Chapter IV ends with the Misconfig Hydra: the learner runs a "summoning scroll" that breaks their own estate in four layers, then repairs each one with evidence. The first draft broke registry access by deleting the app's `AcrPull` role. On review that head was unreliable. Role removals take time to apply, registry tokens are cached, and Container Apps keeps an old revision serving until a new one is healthy, so the head might never appear. A boss fight that sometimes does not happen teaches the wrong lesson.

The redesign uses breaks that always show: an image tag that does not exist, a Django secret that the production settings refuse, an ingress pointed at the wrong port, and a storage firewall set to deny. It restarts the old revision so the poisoned secret takes effect, and it tells the learner that the heads may appear in a different order than they were raised, and to record the order they met.

## Keep one source for every code block

Every script and template lived in a scratch folder where it was compiled, linted or run. The quest pages were written with placeholders such as `@@HUBSPOKE_BICEP@@`, and a small assemble step replaced each placeholder with the tested file. When a template changed, the page was rebuilt from it, so the code a reader copies is the code that passed the checks. The same idea is worth using in any documentation that ships code.

## What was not verified

Honesty about limits belongs in the record:

- **Nothing was deployed to Azure.** Commands were checked against `--help`, templates against the compiler and linter, and SQL against PostgreSQL, but no lab was run end to end in a subscription. The pull request says so, and the first walkthrough by the quest-walker lane, or by a reader, is the real test.
- **The CI-parity build could not fetch the theme.** The remote theme download from GitHub returned 403 in the session's sandbox, so the site was built by overlaying the content onto a local clone of the theme instead.
- **Prices and SLAs drift.** The quest teaches readers to fetch prices live and to look up SLAs, rather than quoting numbers that will be stale next quarter.

## Tips for building with an AI pair

- **Ask for verification, not just output.** "Check every flag against `--help` and compile every template" turns a plausible draft into a tested one, and the AI can do the checking itself.
- **Read the real system before writing about it.** Ten minutes in DjangoERP's settings found the redirect loop that would have stopped every reader.
- **Treat a blocked host or a rate limit as a finding.** The 429 became a backoff the readers need; the 403 became an honest note in the pull request.
- **Prefer deterministic labs.** If an exercise depends on timing or caching, a reader will meet a different exercise than the one you wrote.
- **Keep numbers as inputs with sources.** The decision matrix, SLA and DR scripts print their reasoning, so a reader argues with the inputs instead of trusting a verdict.
- **Let the repository's rules lead.** The validator, the glossary-first rule and the level structure produced a better campaign than the source document's outline alone would have.

## The durable lessons about Azure

A few facts from the campaign are worth keeping even without the quest:

- VNet peering is not transitive. Two spokes peered to one hub cannot talk to each other until you peer them, route them through a firewall, or let a managed service build the mesh.
- A private endpoint without its private DNS zone is a locked door with the old address still on the signpost.
- The Archive tier is not available on ZRS or GZRS storage accounts, so zone resilience and the cheapest tier cannot share one account.
- Point-in-time restore for blobs needs versioning, change feed and soft delete enabled first, with a restore window shorter than the delete retention.
- Budgets alert; they never stop spending.
- When a policy initiative is written in Bicep, its `[parameters(...)]` expressions are escaped as `[[...]` in the compiled template so that ARM passes them to the policy engine untouched.
- AZ-104 asks how to build Azure. AZ-305 asks what to build, why, and what it costs. The second exam rewards the habit of tracing every component back to the requirement that forces it.

## What the reviewers caught

Opening the pull request was not the end. The repository's own review agents read the campaign, and two of them found real problems that every offline check had missed:

- **A state-carrying gap.** Chapters asked learners to "write down" random resource names and retype them weeks later. One typo would leave later commands silently empty. The fix was a small state file, `~/citadel.env`: each lab appends the names it creates, and the next chapter reads them back behind a guard such as `${ACR:?run Chapter III first}`.
- **A policy that blocked its own lab.** Chapter V enforced a required-tag rule, then created a Container Apps environment whose automatically created log workspace carries no tags. Enforced, the rule would refuse it. The lab now stays in report-only mode until the end, which is also the right real-world lesson about platform-created resources.
- **Two timing and network traps.** A point-in-time restore run straight after the "disaster" can fail, because the restorable window trails real time by a few minutes. And allowing your IP on a storage firewall does nothing from Cloud Shell in the same region, because Azure never matches same-region traffic against IP rules.

None of these was a syntax error, so no compiler or linter could catch them. They are failures of the lab as a sequence of real events. A reviewer that reads the whole flow end to end, human or agent, is worth having, and its findings are worth verifying one by one rather than accepting or dismissing as a batch.

## The same knowledge, a different reader

The second request in the thread was a series of white papers for [bash-365.com](https://www.bash-365.com), the consulting site. The material overlapped with the quest, but the reader did not. A quest teaches a learner *how* to build. A white paper helps the owner or CFO who signs the order decide *what* to approve and *why*. The five papers became: a cloud charter before any workload, where the general ledger should live, pricing downtime, connecting the plant floor to a cloud ERP, and how to review any cloud proposal.

Three things about that repository shaped the work more than the topic did:

- **Its rules are files, and they bind.** The brand guide forbids invented statistics, client names and certifications. So the disaster-recovery example labels every number as an illustrative input, and the paper on reviewing proposals discusses the Azure Solutions Architect Expert credential generically, without implying anyone at the firm holds it. Each paper's closing sentence claims only what the linked service page already says.
- **A gate chose the placement.** Blog posts there must carry a generated banner image, and no image credential was available, so the series went into the toolkit's business track, which has no such gate, under a new *White papers* group.
- **An independent audit still found drift.** The repository's brand-audit agent found no claim problems but caught unexpanded acronyms, an unsourced "most", and a search keyword (the credential's name) that could have made the page look as if the firm held it. The keyword was the subtle one: the body was careful, the metadata was not.

## One more foot-gun: brackets in diagrams

Both sites resolve `[[Page Title]]` wiki links, and Mermaid uses `[[text]]` for one of its node shapes. A diagram node written as `Q[[Message queue]]` passed every check and would have been read as a link by the site's resolver. A quick script that compared every `[[...]]` against the real page titles found it. The node now uses a different shape. When two syntaxes share punctuation, check the collision deliberately.
