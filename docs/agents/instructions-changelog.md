# Agent Instruction Changelog

> Every change to agent instructions and policy, with the observation that motivated it and the measured outcome.

Every change to agent behavior — `AGENTS.md`, `.claude/agents/*.md`, `.claude/skills/`, `.github/copilot-instructions.md`, or the policy data under `_data/agents/` — gets an entry: **what changed, why (the observation that motivated it), and the measured outcome**. One variable at a time. This is the GH-600 Domain 4 discipline of treating instructions like code; the format is taught in [Chapter IV — The Oracle Rubric](https://it-journey.dev/quests/1010/agentic-codex-04-evaluation-and-tuning/).

## 2026-12-18

### Quest instructions, prompt and forge skill (`.github/instructions/quest.instructions.md`, `.github/prompts/write-quest.prompt.md`, `.claude/skills/quest-forge/SKILL.md`, `.github/copilot-instructions.md`)

- **Changed:** §1 of the quest instructions now mirrors `REQUIRED_FIELDS` in `quest_registry.py` (twelve fields) and lists the retired fields as retired; §2 has four tiers and no "Legend" tier or 5-bit levels; §4 is the canonical body skeleton from `SKELETON_PROFILES`; a new §5 covers figures and diagrams; the `epic_quest` permalink row says where each form applies; the validation commands say that `make quest-audit` is read-only and `make quest-data` regenerates. The write-quest prompt and the quest-forge skill use the same headings. The copilot instructions no longer cite `learning_objectives`, `target_audience` and `quest_id` as required quest fields.
  - **Reason:** the 2026-12-18 review ([Quest System Overhaul Plan](../quests/QUEST_OVERHAUL_PLAN.md) §2.6) found these files disagreeing with the registry and the validator on required fields, tiers, permalinks and section names. The instructions taught one heading vocabulary ("Resource Codex", "Next Adventures") while the template taught another, which is how 231 quests came to use 238 distinct section headings.
  - **Outcome:** TBD. Measure with `make quest-baseline`: quests on the canonical skeleton was 93 of 240 before the heading rename and should rise with every quest authored after this change; new quests should arrive with zero `Skeleton:` advisories.

### Platform headings (`.github/instructions/quest.instructions.md` §4 rule 6)

- **Added:** how to write a heading so the page's environment control treats it as a per-OS path: it starts with the platform's name, or is an h3 or h4 that ends `on macOS` or `(macOS)`. A heading that only mentions a platform stays visible to every reader.
  - **Reason:** the first rewrite wave (level `0000`) found the page script, the frontmatter migration and the step planner each matching any heading that mentioned an OS or "cloud", with three different keyword lists. Readers with an operating system selected lost whole chapters (`container-fundamentals` Chapters 1 and 2 for every desktop visitor), and the planner skipped the same sections in the sandbox. The rule is now `platform_for_heading()` in `quest_registry.py`, and during the wave one rewrite had renamed two chapters to dodge the old behavior while another had removed a quest's `environment:` block for the same reason.
  - **Outcome:** TBD. `scripts/quest/test_platform_headings.py` holds the page script to the registry rule; no quest should need a chapter title chosen to avoid a keyword.

### AGENTS.md

- **Fixed:** removed the pointer to `scripts/quest/migrate-permalinks.py`, which is not in the repo, and added where the body skeleton is defined.
- **Added:** `make quest-knowledge-graph` and `make quest-assets-check` to the commands; the Knowledge Graph footer to "Generated vs curated"; and the quest-figure convention to "Frontmatter and prose", pointing at `docs/quests/SCREENSHOTS.md`.
  - **Reason:** agents read this file first, so a dead reference here reached more readers than the same one in the quest instructions (raised in review of PR #996).
  - **Outcome:** TBD. The next weekly `agent-audit.yml` run should find no AGENTS.md reference to a missing file.

## 2026-10-22

### AGENTS.md

- **Changed:** restructured into the fleet docs framework's six headings (UPS-DOC-09, UPS-AGENT-07) and folded the "Claude Code notes — moved verbatim" block into them, keeping one copy of each rule (2,961 → ~1,910 words). The workflow-by-workflow fleet narrative is replaced by links to `scripts/ai/README.md` and the generated `docs/reference/workflows.md`.
  - **Reason:** every rule lived twice and the two copies had drifted (Ruby 3.2 vs the `ruby:3.4` Dockerfile; "all AI goes through one runner" vs the lanes that call `claude -p` or `claude-code-action`).
  - **Outcome:** TBD — the next weekly `agent-audit.yml` run should find no AGENTS.md/reality drift.

### Quest permalink rule (`.github/instructions/quest.instructions.md`, `.github/copilot-instructions.md`, prompts)

- **Fixed:** `quest.instructions.md` §3, copilot pitfall #11, `ai-content-review.instructions.md` and the `write-quest`, `generate-frontmatter`, `validate-content`, `publish-prep` and `quest-permalink-audit` prompts said side quests live at `/quests/XXXX/side-quests/slug/`. The validator and `quest_registry.canonical_permalink` flatten them to `/quests/XXXX/slug/`; every copy now says so.
  - **Reason:** AGENTS.md had to warn that §3 was stale, and the permalink-audit prompt would have "repaired" valid permalinks into invalid ones.
  - **Outcome:** TBD — `make quest-audit` permalink errors on newly authored side quests should stay at zero.

## 2026-07-01

### AGENTS.md

- **Added:** the "🚫 Forbidden Actions (the Warden Pact)" section — an explicit
list of actions no agent may take regardless of instructions, with the decline-comment-label-stop protocol.
  - **Reason:** the fleet's boundaries lived implicitly across nine workflow header comments and agent definitions; nothing stated them in the one file every agent reads first. GH-600 Domain 6 implementation surfaced the gap.
  - **Outcome:** TBD — first measure at the next weekly `agent-audit.yml` fleet audit (does the auditor find zero pact/reality drift?).

### _data/agents/ (new policy surface)

- **Added:** `registry.yml` (fleet roster: lane, kill switch, status,
review date per agent) and `autonomy-matrix.yml` (recurring action → L0–L4 autonomy level + the guardrails that justify it).
  - **Reason:** lifecycle management (D5) and risk-based autonomy (D6) need a machine-readable source of truth, not folklore; the weekly audit now has a contract to check the fleet against.
  - **Outcome:** TBD — measured by audit findings over the next quarter (`review_date: 2026-10-01` on every roster row).
