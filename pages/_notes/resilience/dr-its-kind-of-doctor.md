---
title: "DR: IT’s Kind of Doctor"
description: "Agentic disaster recovery fails when systems regenerate their own past; recovery must stay deterministic, versioned, and provable without tokens."
date: 2026-12-22T00:00:00.000Z
lastmod: 2026-12-22T00:00:00.000Z
author: bamr87
categories:
  - notes
  - resilience
tags:
  - disaster-recovery
  - resilience
  - agentic-ai
  - backups
  - evals
keywords:
  - disaster recovery
  - agentic resiliency
  - RPO and RTO
  - deterministic recovery
  - eval suite
  - dataset durability
excerpt: "In the age of agents, recovery has to prove the mind that wakes up is still ours, without asking it to hallucinate its own past."
permalink: /notes/resilience/dr-its-kind-of-doctor/
draft: false
---
In infrastructure, disaster recovery is an objective discipline. You measure it in two cold numbers—how much data you can afford to lose, and how long you can afford to be dark. If a region burns, you pull the state file, replay the write-ahead log, rehydrate the volumes, and run Terraform. A well-practiced DR drill is boring on purpose. Bit for bit, hash for hash, the patient wakes up as the exact same person who went under.

Agentic systems break that contract.

When prompts, skills, memory stores, and harnesses become the provisioning and deployment stack, recovery stops being purely mechanical and becomes *contextual*. You can back up every YAML file, every tool schema, every guardrail, and still fail to recover what actually ran your operation. Because what ran your operation wasn’t just the code—it was the trajectory. It was the quiet accumulation of corrections, the edge cases a harness learned to route around, the subtle interplay between a prompt’s phrasing and a specific model checkpoint’s temperament.

How do you rebuild something that was built on tokens and guardrails?

With traditional infrastructure, the blueprint *is* the territory. Run the same Ansible playbook twice and you get the same machine. Run the same prompt twice—especially after a model deprecation, a silent weight update, or a wiped context store—and you get a plausible cousin. It speaks with the same cadence, cites the same rules, and subtly fails in brand-new places. You didn’t restore the system; you cast an understudy who read the summary of the script.

The fracture gets deeper when the data underneath disappears. If a curated training set, a fine-tuning corpus, or a year of human-labeled evaluations vanishes, you cannot simply ask an agent to regenerate it from first principles. Synthetic reconstruction of lost ground truth is just a photocopy of a photocopy—every missing nuance gets smoothed over by the model’s priors until the recovered system is only a polished caricature of what it used to know.

Which leads to the uncomfortable truth: recovery should not be generative, and it should not be imperfect.

Generation is for discovery, synthesis, and adaptation. Recovery is for *reconciliation*. In financial systems, nobody asks an accountant to "vibe" a missing ledger back into existence; you keep an immutable audit trail precisely so you never have to guess what was true yesterday. Agentic resiliency has to borrow that same discipline.

In the age of agents, surviving anything means drawing a hard line between what is allowed to be probabilistic and what must remain deterministic:

- **Prompts and harnesses are compilers, not sources of truth.** What they *produce*—schemas, migrations, verified configs, pinned artifacts, signed outputs—must be committed, versioned, and restorable without invoking a single token.
- **Guardrails are only real if their tests survive.** You don’t recover an agent’s behavior by keeping its system prompt; you recover it by keeping the golden dataset, the failure transcripts, and the eval suite that prove a rebuilt agent still refuses the same mistakes.
- **Context needs a write-ahead log.** Memory, decisions, and overrides can’t live only in opaque embeddings or ephemeral chat history. If a decision changed how the system operates, it belongs in a plain, human-readable record with provenance.
- **Datasets are crown jewels, not caches.** If you can’t deterministically re-derive a dataset from raw, durable sources, then it isn’t regenerable—it needs cold, immutable, offline backups like any other ledger.

The old DR asked: *can we bring the servers back?* Agentic DR asks: *can we prove the mind that wakes up is still ours—without asking it to hallucinate its own past?*

Let agents improvise the future. Never let them improvise the recovery.
