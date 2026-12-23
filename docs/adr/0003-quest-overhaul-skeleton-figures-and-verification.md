# ADR 0003 — Quest overhaul: one skeleton, frontmatter as the source, figures and verification

- **Status**: accepted
- **Date**: 2026-12-18
- **Deciders**: bamr87 (maintainer), who asked for the overhaul to be implemented on 2026-12-18. Merging the pull request that adds this file is the acceptance.
- **Related**: [Quest System Overhaul Plan](../quests/QUEST_OVERHAUL_PLAN.md) §4 (decisions D1 to D8), PR #996, the proposed [editorial charter](../amendments/proposed/editorial-charter.md). Number 0002 is left for issue #978, which names it.

## Context

A review of the quest system on 2026-12-18 measured 231 playable quests in 95 different section layouts, with 238 distinct section headings. The tier-1 validator passed all of them at 94.8% while the execute-mode walkthroughs found no slice perfect. Five quests contained an image. The quest instructions, the template and the generator disagreed with the registry and the validator. The plan that came out of the review listed eight decisions that had to be made before quest content could change. This ADR records them.

## Decision

1. **Editorial charter (D1).** This ADR does not ratify the charter; that takes its own amendment. The overhaul follows the charter's quality standards and change tiers as working rules until the amendment is decided.
2. **One body skeleton, defined as data (D2).** `SKELETON_PROFILES` in `scripts/quest/quest_registry.py` is the only definition of a quest body's sections, their order, their headings and the legacy titles each replaces. The order is the one most quests already use: Legend, Objectives, Prerequisites, Platform, Chapters, Mastery Challenges, Rewards, Next Steps, Resources, Completion Checklist, Knowledge Graph. This corrects the plan's §6 table, which placed the checklist before the rewards. Four profiles exist: `quest`, `side`, `epic_hub` and `chamber`.
3. **Frontmatter is the source for prerequisites, rewards and next steps (D3).** The page layout renders those lists. A body section of the same name carries only what a list cannot, such as a pre-flight command.
4. **No dependency diagrams in the body (D4).** The layout draws the quest graph from the registry. A body diagram that only restates `quest_dependencies` is removed when its quest is rewritten. Hand-drawn campaign maps stay. The `Knowledge Graph` footer is generated from frontmatter by `scripts/quest/knowledge_graph.py`.
5. **Figures are proof of state (D5).** A figure shows what the learner should see after a step. Terminal text stays text, with real expected output. Diagrams stay Mermaid. Pages a quest builds are captured automatically; screens owned by a third party are captured with a demo identity or, until a dedicated sandbox exists, taken from openly licensed vendor documentation and credited. The full rules are in [`docs/quests/SCREENSHOTS.md`](../quests/SCREENSHOTS.md).
6. **Images live in the repository as WebP (D6)**, under `assets/images/quests/<level>/<slug>/`, at most 150 KB per image and 1.5 MB per quest, checked by `make quest-assets-check`. The plan proposed 1 MB per quest; 1.5 MB is ten images at the per-image cap, which is what the plan itself allows a quest about third-party screens. Vendor images are kept unmodified and are exempt from the format rule. Revisit a separate media repository if quest images pass 60 MB in total.
7. **A `verified:` frontmatter block (D7)** records the last time a quest was run as written: `date` and `by`, with optional `environment`, `versions` and `run_url`. It is recommended now and becomes required for a quest once that quest has been through the rewrite.
8. **Empty, duplicated or off-path quests are decided one at a time (D8).** A quest with no content is set to `draft: true` so it leaves the lists; merging or retiring a quest is the maintainer's decision at triage.

Three smaller choices follow from these. Quests in `pages/_quests/tools/` move into the folder of their level. Epic campaign hubs in `pages/_quests/codex/` are scored against the `epic_hub` profile and keep their `/quests/codex/<slug>/` permalinks. Which character paths walk level `1111` and the epic hubs is left to the maintainer, because it changes `_data/quests/paths.yml`.

The new checks start as advisories. The validator lists skeleton, expected-output and verification findings without changing a quest's score, so the gate at 70% behaves as before until the corpus is harmonized.

## Consequences

**Positive**

- The validator, the heading normalizer, the template, the scaffolder and the instructions read one definition, so they cannot drift apart again.
- Harmonizing headings becomes a scripted change that can be reviewed by its diff statistics.
- Every quest directory is scored. No quest can be empty and pass because of where it sits.
- A reader can tell when a quest was last run and on what.

**Negative**

- Renaming a heading changes its anchor. Links to `#old-heading` inside or outside the site stop landing on the section.
- Quests in the Self-Operating Website and Twin Rigs series were written to the other heading vocabulary and change the most.
- Screenshots add repository weight and go stale; the budgets and the manifest date limit this but do not remove it.
- Vendor documentation images are placeholders. They show the vendor's example, not the learner's own screen, until sandbox captures replace them.

## Alternatives considered

- **Keep the instructions' vocabulary ("Resource Codex", "Next Adventures") as canonical** — it is used by about 50 quests against about 85 for the template's vocabulary, so it would move more files.
- **Leave the skeleton in prose** — that is how the template, the instructions and the validator came to describe three different quests.
- **Make the new checks blocking at once** — 126 quests lack a required section today, so every unrelated quest pull request would fail.
- **Host images outside the repository** — GitHub Pages does not serve Git LFS, and a second repository adds a deploy step for an estimated 24 to 40 MB.
- **Screenshot terminal sessions** — images of text cannot be copied, searched or read aloud, and nothing flags them when the output changes.

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
