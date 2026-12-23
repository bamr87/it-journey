---
title: 'Epic Quest: The Sky Citadel — Azure Solutions Architect Expert'
description: 'Earn the Azure Solutions Architect Expert credential in eight chapters: govern, network, run, store and watch an Azure estate for AZ-104, then design landing zones, data, resilience and an ERP capstone for AZ-305.'
excerpt: 'Eight chapters from Level 1000 to 1111: build an Azure estate for AZ-104, design one for AZ-305, and defend every choice in writing.'
date: '2026-12-13T00:00:00.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '1111'
difficulty: ⚔️ Epic
estimated_time: 100-130 hours
primary_technology: azure
quest_type: epic_quest
quest_series: The Sky Citadel
quest_line: The Sky Citadel
quest_arc: From Administrator to Architect
skill_focus: cloud
learning_style: project-based
author: IT-Journey Team
permalink: /quests/codex/sky-citadel/
fmContentType: quest
layout: quest
draft: false
comments: true
mermaid: true
categories:
- Quests
- Cloud
- Azure
- Architecture
- Certification
tags:
- '1111'
- azure
- az-104
- az-305
- epic_quest
- cloud-architecture
- certification
- project-based
- gamified-learning
keywords:
  primary:
  - epic_quest
  - azure-solutions-architect-expert
  - az-104
  - az-305
  secondary:
  - landing-zone
  - well-architected-framework
  - cloud-adoption-framework
  - bicep
  - disaster-recovery
  - erp-architecture
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Comfortable in a terminal and with Git
  - Understands IaaS, PaaS and SaaS at a basic level
  - Can read a short Bash or Python script and a YAML or JSON file
  system_requirements:
  - An Azure subscription you are allowed to create and delete resources in
  - The Azure CLI 2.60 or newer, or Azure Cloud Shell in a browser
  - About USD 30 a month of lab spend, watched by a budget alert
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/1000/cloud-computing-fundamentals/
  - /quests/1000/infrastructure-as-code/
  - /quests/1000/azure-ascension-jekyll-deployment/
  unlocks_quests:
  - /quests/1000/sky-citadel-01-the-charter-of-the-realm/
  - /quests/1001/sky-citadel-02-the-walled-roads/
  - /quests/1010/sky-citadel-03-the-forge-and-the-vault/
  - /quests/1011/sky-citadel-04-the-watchtower-trial/
  - /quests/1100/sky-citadel-05-the-landing-ground/
  - /quests/1101/sky-citadel-06-the-ledger-keepers-choice/
  - /quests/1110/sky-citadel-07-the-unbroken-realm/
  - /quests/1111/sky-citadel-08-the-architects-crown/
rewards:
  badges:
  - 🏰 Sky Citadel Architect — finished all eight chapters and defended the capstone design
  - 🐍 Hydra Slayer — cleared the AZ-104 break-fix gauntlet
  - 🗿 Colossus Breaker — cut a gilded design down to what the requirements force
  skills_unlocked:
  - 📜 Governance as code with Azure Policy, RBAC and budgets
  - 🏹 Hub-and-spoke networking with private endpoints and private DNS
  - 📚 Data platform selection driven by integrity, latency and cost
  - 🌅 Business continuity design measured in RPO and RTO
  - 🏛️ Architecture decision records and cost models
  progression_points: 300
  unlocks_features:
  - A public azure-enterprise-architecture repository with designs, Bicep, decision records and a cost model
validation_criteria:
  completion_requirements:
  - All eight chapters completed and both boss gates cleared
  - A capstone repository holding designs, infrastructure code, decision records and drill evidence
  skill_demonstrations:
  - Can build and troubleshoot an Azure environment from the command line
  - Can choose between services and defend the choice against stated requirements
  - Can quantify availability, recovery and cost trade-offs
  knowledge_checks:
  - Explains the difference between what AZ-104 tests and what AZ-305 tests
  - Explains why a budget alert does not stop spending
environment:
  os:
  - macos
  - windows
  - linux
  - cloud
  shell:
  - bash
  - zsh
  - powershell
  pkg:
  - brew
  - winget
  - apt
---
*Most travelers reach the Digital Heavens the same way: they rent a castle, give it a name, and leave the gate open. A few go further and learn to keep a castle standing. This campaign asks for more. You will learn to lay the charter of a whole sky-realm: who may enter, which roads exist, where the records live, how the realm survives a fallen region, and what each tower costs every month. Then you will defend those choices in writing, because nobody will trust your castles until you can say why they stand where they stand.*

*The crown at the end is real. Microsoft's **Azure Solutions Architect Expert** certification asks for two exams: **AZ-104**, which proves you can build and run Azure, and **AZ-305**, which proves you can design it. This epic prepares you for both, and leaves you with a portfolio that is worth more than the badge.*

## 📜 Quest Metadata

| Field | Value |
|---|---|
| **Campaign** | The Sky Citadel |
| **Chapters** | 8, one per level from 1000 to 1111 |
| **Time** | 100-130 hours, about 12 weeks at 10 hours a week |
| **Credential** | Microsoft Certified: Azure Solutions Architect Expert |
| **Exams** | AZ-104 (Azure Administrator) and AZ-305 (Designing Microsoft Azure Infrastructure Solutions) |
| **Reference workload** | [DjangoERP](https://github.com/bamr87/djangoerp), an open source Django and PostgreSQL ERP with a double-entry ledger |
| **Portfolio artifact** | An `azure-enterprise-architecture` repository with designs, Bicep, decision records, a cost model and drill evidence |

## ⚖️ The Two Trials at a Glance

AZ-104 teaches you **how** to implement Azure. AZ-305 teaches you **what** to implement, **why**, and how to justify it. An architect who cannot build their own design draws castles that cannot stand, so the campaign starts with the administrator's exam.

| | AZ-104: Azure Administrator | AZ-305: Azure Solutions Architecture |
|---|---|---|
| **Level** | Associate | Expert |
| **Focus** | Implementation and troubleshooting | Architecture and design decisions |
| **Question style** | Technical scenarios | Design scenarios and case studies |
| **Typical US fee** | USD 165 | USD 165 |
| **Passing score** | 700 of 1000 (a scaled score, not a percentage) | 700 of 1000 |
| **Programming** | None required | None required |
| **Delivery** | Test center or online proctored | Test center or online proctored |

**What Microsoft weighs.** These are the skills outlines dated April 17, 2026, the version current when this quest was written in December 2026:

| AZ-104 domain | Weight | | AZ-305 domain | Weight |
|---|---|---|---|---|
| Manage identities and governance | 20–25% | | Design identity, governance and monitoring | 25–30% |
| Implement and manage storage | 15–20% | | Design data storage | 20–25% |
| Deploy and manage compute | 20–25% | | Design business continuity | 15–20% |
| Implement and manage virtual networking | 15–20% | | Design infrastructure | 30–35% |
| Monitor and maintain resources | 10–15% | | | |

You can sit the exams in either order, but you need both to earn the Expert credential. The credential is valid for 12 months, and you renew it each year for free with an online assessment on Microsoft Learn. Fees vary by country, and the outlines change, so read both [study guides](#-resource-codex) the week you book an exam.

## 🎯 Quest Objectives

By the end of this campaign you will have:

- [ ] **Written a charter** — management groups, role assignments, Azure Policy and a budget, deployed as code and proven by a refused deployment
- [ ] **Laid the walled roads** — a hub-and-spoke network with private endpoints, private DNS and proof that peering is not transitive
- [ ] **Forged and vaulted** — DjangoERP built in Azure Container Registry, running on Container Apps, with a locked-down storage account beside it
- [ ] **Raised the watchtowers** — logs in Log Analytics, alerts that reach you, and a restore you have actually performed
- [ ] **Slain the Misconfig Hydra** — a layered break-fix gauntlet, then the AZ-104 exam
- [ ] **Surveyed a landing ground** — a landing-zone design with a policy initiative and secrets served from Key Vault by managed identity
- [ ] **Chosen the ledger's home** — a scored data-platform decision, and PostgreSQL proving that a ledger stays balanced
- [ ] **Measured your resilience** — a real point-in-time restore, timed, with the RPO and RTO you achieved written next to the ones you promised
- [ ] **Earned the crown** — an ERP reference architecture defended in decision records, a cost model, and the AZ-305 exam

## 🗺️ Quest Prerequisites

- **Cloud vocabulary** — IaaS, PaaS, SaaS and shared responsibility. [Cloud Computing Fundamentals](/quests/1000/cloud-computing-fundamentals/) covers it.
- **Infrastructure as code** — you have seen a template describe resources. [Infrastructure as Code](/quests/1000/infrastructure-as-code/) teaches Terraform. This campaign uses Bicep, Azure's own language, because the exams do.
- **A first Azure deployment** — [Azure Ascension](/quests/1000/azure-ascension-jekyll-deployment/) is a gentle first landing in Azure.
- **Containers** — you can read a Dockerfile. Chapter III builds one in the cloud, so Docker on your machine is optional.
- **A dedicated lab subscription** — a free account, a pay-as-you-go subscription, or a sandbox your employer gives you, used for nothing else. You need the **Owner** role on it, because you will assign roles and policies, and Chapter V creates management groups and moves a subscription under them. Never run these labs in a subscription that holds production work or other people's resources.
- **A budget you can defend** — see [the War Chest](#-the-war-chest) below. Every lab ends by deleting what it built.

## 🌍 Choose Your Adventure Platform

*Every chapter is cast from the command line. Pick the forge you will cast from. Chapter I walks through each one in detail.*

### 🍎 macOS

```bash
brew update && brew install azure-cli
az login
az bicep install
```

### 🪟 Windows

```powershell
winget install --exact --id Microsoft.AzureCLI
# Open a new terminal so the PATH change applies, then:
az login
az bicep install
```

Most chapter scripts are Bash. On Windows, run them in WSL (`wsl --install`) or in Azure Cloud Shell.

### 🐧 Linux

```bash
# Debian and Ubuntu: Microsoft's packaged installer
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash
az login --use-device-code   # works without a local browser, including in WSL
az bicep install
```

That one-line installer runs a script from the internet as root. If you would rather read it first, or you use another distribution such as Fedora or RHEL, follow Microsoft's [manual install steps for Linux](https://learn.microsoft.com/cli/azure/install-azure-cli-linux) instead.

### ☁️ Cloud

Open [Azure Cloud Shell](https://shell.azure.com) and choose **Bash**. The Azure CLI, Bicep, Git and Python are already installed, and you are already signed in. Cloud Shell is the fastest way to start, and it works the same on any operating system.

Whichever forge you chose, prove it is ready, and that it points at your lab subscription, before Chapter I:

```bash
az version --query '"azure-cli"' --output tsv     # 2.60 or newer
az bicep version
az account show --query "{subscription:name, signedInAs:user.name}" --output table
```

## 🧭 The Shape of the Campaign

The campaign runs in two acts. Act One builds a working estate with your own hands. Act Two designs a better one on paper and in code, using everything Act One taught you about what breaks.

```mermaid
flowchart TB
    subgraph A1["⚔️ Act One — The Administrator's Oath (AZ-104)"]
        C1[📜 I · Charter of the Realm<br/>identity + governance] --> C2[🏹 II · Walled Roads<br/>virtual networking]
        C2 --> C3[⚒️ III · Forge and Vault<br/>compute + storage]
        C3 --> C4[🗼 IV · Watchtower Trial<br/>monitor + recover]
        C4 --> B1([🐍 Misconfig Hydra<br/>AZ-104])
    end
    subgraph A2["🏛️ Act Two — The Architect's Ascent (AZ-305)"]
        C5[🗺️ V · Landing Ground<br/>identity + governance design] --> C6[📚 VI · Ledger Keeper's Choice<br/>data design]
        C6 --> C7[🌅 VII · Unbroken Realm<br/>continuity design]
        C7 --> C8[🏰 VIII · Architect's Crown<br/>infrastructure design + capstone]
        C8 --> B2([🗿 Gilded Colossus<br/>AZ-305])
    end
    B1 --> C5
```

## 📖 The Chapters

Play them in order. Each chapter's lab builds on the one before it, and each ends by deleting what it built, so you never pay for an estate you are not using.

| # | Chapter | Level | Difficulty | XP | Exam domain | You finish with |
|---|---|---|---|---|---|---|
| I | [The Charter of the Realm](/quests/1000/sky-citadel-01-the-charter-of-the-realm/) | 1000 | 🟡 Medium | 100 | AZ-104 identity and governance | A governed sandbox and a refused deployment on record |
| II | [The Walled Roads](/quests/1001/sky-citadel-02-the-walled-roads/) | 1001 | 🔴 Hard | 120 | AZ-104 virtual networking | A hub and two spokes, and proof that peering is not transitive |
| III | [The Forge and the Vault](/quests/1010/sky-citadel-03-the-forge-and-the-vault/) | 1010 | 🔴 Hard | 120 | AZ-104 compute and storage | DjangoERP on Container Apps and a storage account with lifecycle rules |
| IV | [The Watchtower Trial](/quests/1011/sky-citadel-04-the-watchtower-trial/) | 1011 | ⚔️ Epic | 150 | AZ-104 monitoring, then the exam | Alerts, a restore drill, the Hydra slain |
| V | [The Landing Ground](/quests/1100/sky-citadel-05-the-landing-ground/) | 1100 | 🔴 Hard | 150 | AZ-305 identity, governance and monitoring | A landing-zone design, a policy initiative, Key Vault references |
| VI | [The Ledger Keeper's Choice](/quests/1101/sky-citadel-06-the-ledger-keepers-choice/) | 1101 | 🔴 Hard | 150 | AZ-305 data storage | A scored data decision and a ledger PostgreSQL keeps balanced |
| VII | [The Unbroken Realm](/quests/1110/sky-citadel-07-the-unbroken-realm/) | 1110 | 🔴 Hard | 150 | AZ-305 business continuity | A timed restore, measured RPO and RTO, a DR runbook |
| VIII | [The Architect's Crown](/quests/1111/sky-citadel-08-the-architects-crown/) | 1111 | ⚔️ Epic | 250 | AZ-305 infrastructure, then the exam | An ERP reference architecture repository and the crown |

*Screenshots and diagrams in the chapters come from Microsoft's public documentation for now, credited under each one, until IT-Journey's quest sandbox can capture the labs directly.*

*The chapters sit at different levels by design. The campaign uses the level number for progression, so a chapter's topic will not always match the theme of its level hub.*

## 🧮 Know Your Starting Strengths

Before you march, rate yourself honestly. The scale is a starting map, not a test score, and it tells you where to spend extra hours.

| Area | Strong if you already… | Chapters that lean on it |
|---|---|---|
| Business systems | Have designed or run an ERP, CRM or finance system | VI, VIII |
| Cost and finance | Can build a budget and reason about cost of downtime | I, VII, VIII |
| Relational data | Know transactions, constraints and backups | VI, VII |
| Application architecture | Have shipped a web app with a database and a queue | III, VIII |
| Containers and CI/CD | Build images and run pipelines | III, VIII |
| Azure administration | Have deployed and fixed Azure resources | I–IV |
| Azure identity and governance | Know Entra ID, RBAC and Azure Policy | I, V |
| Cloud networking | Can plan CIDR ranges and trace a packet through routes and firewalls | II, V, VIII |

People who come from application or business systems usually find the same thing: software architecture and business requirements are not the hard part. The hard part is the Azure-specific way identity, networking and governance are implemented. If that is you, budget extra time for Chapters I, II and V.

## 📅 The Twelve-Week March

At about 10 hours a week, the campaign fits in 12 weeks. Move faster where you are strong, and never skip the lab cleanup.

| Weeks | Chapter | Milestone |
|---|---|---|
| 1–2 | I · The Charter of the Realm | A governed Azure environment, deployed from code |
| 3 | II · The Walled Roads | A hub and two spokes you can trace hop by hop |
| 4 | III · The Forge and the Vault | A networked container application and a governed storage account |
| 5–6 | IV · The Watchtower Trial | A restored backup, the Hydra slain, **AZ-104 passed** |
| 7–8 | V · The Landing Ground | A landing-zone design with policy and identity as code |
| 9 | VI · The Ledger Keeper's Choice | A defended database choice |
| 10 | VII · The Unbroken Realm | A disaster recovery strategy with measured numbers |
| 11–12 | VIII · The Architect's Crown | Published architecture documentation and **AZ-305 passed** |

## 💰 The War Chest

| Item | Planning figure |
|---|---|
| AZ-104 exam | USD 165 |
| AZ-305 exam | USD 165 |
| Azure lab spend | About USD 30 a month for 3 months, if you delete each lab when you finish |
| Training | Microsoft Learn is free. Optional courses and practice exams run USD 50–150 |
| **Planning total** | **About USD 420–570**, before taxes and any retake |

Three rules keep the chest full:

- **A budget alerts; it does not stop spending.** Chapter I sets one at 50% and 80% of your monthly figure. When it fires, you act. Azure does not stop anything for you.
- **Delete at the end of every lab.** Each chapter ends with `az group delete`. A resource group you forgot is the most common surprise bill in the realm.
- **Study the expensive towers, deploy them briefly.** Azure Firewall, VPN and ExpressRoute gateways, Application Gateway and AKS cost real money by the hour. The campaign shows you their designs, and deploys them only when it must, for less than an hour.

## 🎒 The Realm Ledger: `~/citadel.env`

Some labs leave resources running for the next chapter: the forge from Chapter III is watched in Chapter IV, and the ledger server from Chapter VI is restored in Chapter VII. Rather than asking you to remember random names across weeks, each lab appends the names it creates to one file in your home folder, and the next chapter reads it back:

```bash
# ~/citadel.env: written by the labs, read by the next chapter. Names only, never secrets.
LOCATION=centralus
ALERT_EMAIL=you@example.com
FORGE_RG=rg-citadel-forge
ACR=acrcitadel12345
SA=stvault23456
LEDGER_RG=rg-citadel-ledger
PG=pg-citadel-34567
```

Chapters start with `source ~/citadel.env` and a one-line guard that tells you which chapter to run first if a name is missing. The file only grows; when a name appears twice, the last line wins. Cloud Shell keeps your home folder between sessions, so the ledger survives there too. Passwords never go in it: they stay in your shell for the length of a lab, or in Key Vault.

## 🐉 The Boss Gates

Two monsters guard the crown, one per exam.

**🐍 The Misconfig Hydra (Chapter IV).** Your application is down, and nothing tells you why. You point the app at an image that exists, and the container now crashes on a poisoned secret. You fix the secret, and the ingress still knocks on the wrong port. Meanwhile the storage firewall refuses your uploads, whatever your role says. Each head is a different layer. You win by tracing the request hop by hop and fixing each layer with evidence, which is exactly the skill AZ-104 rewards.

**🗿 The Gilded Colossus (Chapter VIII).** A design that answers every requirement with the biggest service on the shelf: AKS where Container Apps would do, Cosmos DB for a ledger that needs transactions, active-active across regions for a system the business can do without for four hours. It looks impressive, and it is wrong. You win by asking, of every part, *which requirement forces this?* Several answers on AZ-305 are technically possible. Only one fits the stated requirements at a sensible cost.

## 🤖 Familiars and Oracles: Study with AI, Verify Like an Architect

An AI familiar is a strong study partner for this campaign, if you keep it honest:

- **Ask it to quiz you, not to tell you.** "Give me five AZ-305 style scenarios about choosing between Azure SQL Database and SQL Managed Instance. Don't show answers until I reply." Then check its answers against Microsoft Learn. Oracles are confident even when Azure changed last month.
- **Make it your skeptical reviewer.** Paste a decision record and ask: "Argue against this choice as a cost-focused CFO, then as a security architect." Defending a design against objections is the AZ-305 skill.
- **Let it draft and lint the Bicep, then compile it yourself.** `az bicep build` and `az deployment group what-if` are the judges, not the familiar.
- **Never paste secrets or tenant IDs into a chat.** Redact before you ask.
- **Keep a grimoire.** Write each lesson in your own words in the capstone repository. That repository becomes your interview portfolio.

## 🔍 Quest Network

```mermaid
graph LR
    CCF[Cloud Computing Fundamentals] --> Hub[🏰 The Sky Citadel]
    IAC[Infrastructure as Code] --> Hub
    AA[Azure Ascension] --> Hub
    Hub --> C1[I Charter]
    C1 --> C2[II Walled Roads]
    C2 --> C3[III Forge and Vault]
    C3 --> C4[IV Watchtower Trial]
    C4 --> C5[V Landing Ground]
    C5 --> C6[VI Ledger Keeper]
    C6 --> C7[VII Unbroken Realm]
    C7 --> C8[VIII Architect's Crown]
```

## 🎁 Rewards & Progression

Finish every chapter and clear both gates to earn:

- 🏰 **Sky Citadel Architect** — finished all eight chapters and defended the capstone design
- 🐍 **Hydra Slayer** — cleared the AZ-104 break-fix gauntlet
- 🗿 **Colossus Breaker** — cut a gilded design down to what the requirements force
- ⚡ **Skills unlocked:** governance as code, hub-and-spoke networking, private endpoints, managed identities, container hosting, storage design, Azure Monitor and KQL, data platform selection, RPO and RTO design, cost modeling and decision records

The certificate is a door. The portfolio repository is what you walk through it with.

## 🔮 Next Adventures

- 📜 **Begin the campaign:** [Chapter I — The Charter of the Realm](/quests/1000/sky-citadel-01-the-charter-of-the-realm/)
- 🏚️ **Modernize a relic:** [The Relic Raisers](/quests/codex/relic-raisers/) pairs well with the capstone's migration story
- 🧭 **Learn to run a design review:** [Architecture Reviews](/quests/1111/architecture-reviews/)

## 📚 Resource Codex

- [Azure Solutions Architect Expert](https://learn.microsoft.com/certifications/azure-solutions-architect) — the credential page, with its requirements and renewal rules
- [AZ-104 study guide](https://learn.microsoft.com/certifications/resources/study-guides/az-104) — the official skills outline for the administrator exam
- [AZ-305 study guide](https://learn.microsoft.com/certifications/resources/study-guides/az-305) — the official skills outline for the architect exam
- [Practice assessments for Microsoft certifications](https://learn.microsoft.com/certifications/practice-assessments-for-microsoft-certifications) — free, written by the exam teams, now launched from AI Skills Navigator
- [Azure Architecture Center](https://learn.microsoft.com/azure/architecture/) — reference architectures and design patterns
- [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/) — the five pillars and their trade-offs
- [Cloud Adoption Framework](https://learn.microsoft.com/azure/cloud-adoption-framework/) — enterprise adoption and landing zones
- [AZ-104 lab exercises](https://github.com/MicrosoftLearning/AZ-104-MicrosoftAzureAdministrator) — Microsoft's own hands-on labs
- [John Savill's Technical Training](https://www.youtube.com/@NTFAQGuy) — free study cram videos for both exams
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/) — the tool for every cost model in this campaign

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**First chapter:** [[The Charter of the Realm: Azure Identity and Governance]] **Final chapter:** [[The Architect's Crown: ERP Capstone and the AZ-305 Trial]] **Codex:** [[Codex Glossary: Fantasy Terms to IT Reality]] **Level hub:** [[Level 1111: Leadership & Innovation]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[Cloud Computing Fundamentals: IaaS, PaaS, and SaaS Explained]] · [[Infrastructure as Code: Terraform Fundamentals and State]] · [[Azure Ascension: Deploying Jekyll to the Cloud Kingdom]] **Unlocks:** [[The Charter of the Realm: Azure Identity and Governance]] · [[The Walled Roads: Azure Virtual Networking]] · [[The Forge and the Vault: Azure Compute, Containers and Storage]] · [[The Watchtower Trial: Monitor, Recover and Pass AZ-104]] · [[The Landing Ground: Design Azure Landing Zones and Identity]] · [[The Ledger Keeper's Choice: Azure Data Architecture]] · [[The Unbroken Realm: Business Continuity and Trade-offs]] · [[The Architect's Crown: ERP Capstone and the AZ-305 Trial]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
