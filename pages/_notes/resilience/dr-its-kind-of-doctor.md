---
title: "DR: IT’s Kind of Doctor"
description: "A learning anchor for disaster recovery: classical RPO, RTO, and restore drills first, then the agentic rules that keep recovery deterministic."
date: 2026-12-22T00:00:00.000Z
lastmod: 2026-12-23T00:00:00.000Z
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
excerpt: "Classical DR restores the same machine. Agentic DR has to prove the recovered system still refuses the same mistakes."
permalink: /notes/resilience/dr-its-kind-of-doctor/
draft: false
mermaid: true
---
*Disaster recovery is the doctor’s work of IT: when the patient goes dark, you bring them back as the same person who went under. On this path you learn that craft in two stages. First you master classical recovery — two numbers, tested backups, and rebuilds you can replay. Then you meet the newer patient: an agentic system whose “self” lives in prompts, harnesses, evals, and datasets, not only in disks and state files.*

This note is the conceptual anchor for the Disaster Recovery learning series. Hands-on practice starts in [Backup and Recovery](/quests/0110/backup-recovery/). The later quest tiers are tracked in [the series epic](https://github.com/bamr87/it-journey/issues/1004).

## 🎯 What you will be able to explain

By the end of this note you should be able to:

- [ ] Define **RPO** and **RTO** and say why a restore drill is the proof
- [ ] Describe the **3-2-1** backup rule and an infrastructure-as-code rebuild
- [ ] Explain why replaying a prompt is not the same as restoring a machine
- [ ] Separate what may stay probabilistic from what must remain deterministic
- [ ] Name the next hands-on step on the DR path

## 🗺️ The path, from zer0 recovery sense to agentic resiliency

You do not skip the restore drill to jump to agents. Classical DR is the foundation. Agentic DR adds new artifacts; it does not retire the old ones.

```mermaid
flowchart LR
  A[Classical IT DR<br/>RPO RTO 3-2-1 IaC drills] --> B[Data and state durability<br/>WAL snapshots cold storage]
  B --> C[Agentic DR<br/>evals context logs datasets]
  C --> D[Prove the recovered system<br/>is still yours]
```

| Stage | Question you can answer | Where you practice |
| --- | --- | --- |
| Classical IT DR | Can we bring the servers back, and how much data did we lose? | [Backup and Recovery](/quests/0110/backup-recovery/) |
| Data and state durability | Can we replay history without guessing? | Upcoming Tier 2 quests |
| Agentic DR | Can we prove the mind that wakes up is still ours? | Upcoming Tier 3 quests |

## 🧙‍♂️ Checkpoint 1: Classical IT DR is boring on purpose

In infrastructure, disaster recovery is an objective discipline. You measure it with two cold numbers:

- **RPO (Recovery Point Objective):** how much data you can afford to lose
- **RTO (Recovery Time Objective):** how long you can afford to be dark

If a region burns, you pull the state file, replay the write-ahead log, rehydrate the volumes, and run Terraform. A well-practiced DR drill is supposed to feel dull. Bit for bit, hash for hash, the patient wakes up as the exact same person who went under.

The habits that make that possible are old and still required:

- Keep **3** copies of the data, on **2** kinds of media, with **1** copy offsite
- Treat infrastructure as code so a rebuild is a replay, not a memory test
- Restore on a schedule. A backup you have never restored is a hope, not a backup

> **Callout:** [Backup and Recovery](/quests/0110/backup-recovery/) is the first hands-on quest on this path. You take a backup, restore it, set RPO and RTO, and time the drill. Do that before you argue about agents.

### 🔍 Knowledge check: classical DR

- [ ] What is the difference between RPO and RTO?
- [ ] What does the “1” in 3-2-1 protect against?
- [ ] Why does an untested backup fail the definition of a backup?

## 🧙‍♂️ Checkpoint 2: Agentic systems break the “same person” contract

When prompts, skills, memory stores, and harnesses become the provisioning and deployment stack, recovery stops being purely mechanical and becomes *contextual*. You can back up every YAML file, every tool schema, and every guardrail, and still fail to recover what actually ran the operation. What ran the operation was not only the code. It was the trajectory: the quiet accumulation of corrections, the edge cases a harness learned to route around, and the interplay between a prompt’s phrasing and a specific model checkpoint’s temperament.

With traditional infrastructure, the blueprint *is* the territory. Run the same Ansible playbook twice and you get the same machine. Run the same prompt twice — especially after a model deprecation, a silent weight update, or a wiped context store — and you get a plausible cousin. It speaks with the same cadence, cites the same rules, and fails in brand-new places. You did not restore the system. You cast an understudy who read the summary of the script.

The fracture gets deeper when the data underneath disappears. If a curated training set, a fine-tuning corpus, or a year of human-labeled evaluations vanishes, you cannot ask an agent to regenerate it from first principles. Synthetic reconstruction of lost ground truth is a photocopy of a photocopy. Missing nuance gets smoothed over by the model’s priors until the recovered system is a polished caricature of what it used to know.

> **Honest limit:** generation is useful for discovery, synthesis, and adaptation. It is the wrong tool for recovery. Recovery is *reconciliation*. Nobody asks an accountant to vibe a missing ledger back into existence. You keep an immutable audit trail so you never have to guess what was true yesterday.

### Classical DR vs agentic DR

| | Classical IT DR | Agentic DR |
| --- | --- | --- |
| Patient | Servers, volumes, databases, state files | Prompts, harnesses, memory, evals, datasets, plus the classical stack |
| Success test | Same bits, same hashes, same machine | Same refusals, same golden results, same durable artifacts |
| Replay unit | Playbook, image, WAL, snapshot | Committed outputs, eval suite, context log, offline dataset |
| Failure mode | Restore did not run, or data is stale | System *looks* restored and behaves like a cousin |
| What you never do | Trust an untested backup | Ask the model to invent its own past |

## 🧙‍♂️ Checkpoint 3: Draw the line between probabilistic and deterministic

In the age of agents, surviving anything means drawing a hard line between what is allowed to be probabilistic and what must remain deterministic.

- **Prompts and harnesses are compilers, not sources of truth.** What they *produce* — schemas, migrations, verified configs, pinned artifacts, signed outputs — must be committed, versioned, and restorable without invoking a single token.
- **Guardrails are only real if their tests survive.** You do not recover an agent’s behavior by keeping its system prompt. You recover it by keeping the golden dataset, the failure transcripts, and the eval suite that prove a rebuilt agent still refuses the same mistakes.
- **Context needs a write-ahead log.** Memory, decisions, and overrides cannot live only in opaque embeddings or ephemeral chat history. If a decision changed how the system operates, it belongs in a plain, human-readable record with provenance.
- **Datasets are crown jewels, not caches.** If you cannot deterministically re-derive a dataset from raw, durable sources, then it is not regenerable. It needs cold, immutable, offline backups like any other ledger.

The old DR asked: *can we bring the servers back?* Agentic DR asks: *can we prove the mind that wakes up is still ours — without asking it to hallucinate its own past?*

### 🔍 Knowledge check: agentic DR

- [ ] Why can two identical prompts fail to restore the same agent?
- [ ] What must survive if a guardrail is going to survive?
- [ ] Why is a generated reconstruction of a lost dataset not a recovery?

## ⚡ Self-test before you touch a lab

Answer these without looking back. If you miss one, reread the matching checkpoint.

1. You can restore last night’s database dump in 12 minutes, and you can afford to lose at most 5 minutes of writes. Which target is already in trouble: RPO or RTO?
2. A teammate proposes regenerating a missing eval set by asking the production model to “recreate the cases we used to care about.” What DR rule does that break?
3. After a model upgrade, the agent still has the same system prompt and the same tool list. Which artifact tells you whether the recovered behavior is still yours?

## 🛠️ Bridge into hands-on learning

Read this note as the map. Then walk the ground.

1. Complete [Backup and Recovery](/quests/0110/backup-recovery/) on Level `0110`. Prove a restore. Write down your measured RTO.
2. Watch [the Disaster Recovery series epic](https://github.com/bamr87/it-journey/issues/1004) for the quest hub and the three tiers:
   - **Tier 1 — Foundational IT DR:** RPO/RTO design, 3-2-1-1-0 backup verification, bare-metal and IaC rebuild drills, game-day chaos testing
   - **Tier 2 — Data and state durability:** write-ahead logs, deterministic state snapshots, schema migrations, immutable cold storage
   - **Tier 3 — Contextual and agentic DR:** probabilistic generation versus deterministic artifacts, model and checkpoint drift, golden eval-suite recovery labs, dataset provenance
3. Keep the closing rule in your pocket while you practice: let agents improvise the future. Never let them improvise the recovery.

## 🏆 You’ve leveled the mental model when

- [ ] You can teach RPO, RTO, and 3-2-1 without slides
- [ ] You refuse to call an untested backup a recovery plan
- [ ] You can point at the artifacts that make agentic recovery deterministic
- [ ] You know the next quest to open, not only the next essay to read

From zer0 to her0, recovery is a skill you drill. The doctor’s job is to wake the same patient. On this path, that includes the mind that now helps run the ward.
