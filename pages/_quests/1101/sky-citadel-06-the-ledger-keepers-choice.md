---
title: "The Ledger Keeper's Choice: Azure Data Architecture"
description: "Choose where an ERP's records live: score Azure SQL, SQL Managed Instance, PostgreSQL and Cosmos DB against a ledger's real requirements, deploy PostgreSQL Flexible Server, and prove it keeps double-entry books balanced."
excerpt: "Chapter VI of The Sky Citadel: data platform selection driven by the integrity of the general ledger."
date: '2026-12-13T00:00:00.000Z'
lastmod: '2026-12-13T00:00:00.000Z'
level: '1101'
difficulty: 🔴 Hard
estimated_time: 10-12 hours
primary_technology: azure
quest_type: main_quest
quest_series: The Sky Citadel
quest_line: The Sky Citadel
quest_arc: The Architect's Ascent
skill_focus: cloud
learning_style: project-based
author: IT-Journey Team
permalink: /quests/1101/sky-citadel-06-the-ledger-keepers-choice/
fmContentType: quest
layout: quest
draft: false
comments: true
mermaid: true
categories:
- Quests
- Cloud
- Azure
- Databases
- Architecture
tags:
- '1101'
- azure
- az-305
- postgresql
- data-architecture
- erp
- main_quest
- project-based
- gamified-learning
keywords:
  primary:
  - '1101'
  - azure-data-architecture
  - azure-database-for-postgresql
  - az-305
  secondary:
  - azure-sql-database
  - cosmos-db
  - consistency-levels
  - double-entry-accounting
  - decision-matrix
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Has completed Chapter V of The Sky Citadel
  - Knows what a transaction, a foreign key and a check constraint are
  system_requirements:
  - An Azure subscription where you can create a PostgreSQL flexible server
  - The Azure CLI, Python 3 and the psql client, or Azure Cloud Shell
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/1100/sky-citadel-05-the-landing-ground/
  - /quests/1100/data-warehousing/
  unlocks_quests:
  - /quests/1110/sky-citadel-07-the-unbroken-realm/
rewards:
  badges:
  - 📚 Ledger Keeper — chose a data platform from the ledger's requirements and proved the books stay balanced
  skills_unlocked:
  - 🗃️ Choosing between Azure's relational and NoSQL platforms
  - ⚖️ Consistency models and their trade-offs
  - 🐘 Azure Database for PostgreSQL Flexible Server
  - 🔗 Integration and analytics services around an ERP
  progression_points: 150
validation_criteria:
  completion_requirements:
  - decide.py run with your own scores, and its result in a decision record
  - A PostgreSQL flexible server refusing an unbalanced journal entry
  - The server kept (stopped) for Chapter VII's restore drill
  skill_demonstrations:
  - Can choose a data platform from integrity, latency, scale and cost requirements
  - Can enforce a business invariant in the database, not only in the application
  knowledge_checks:
  - Explains why more scaling power is not a reason to choose a database for a ledger
  - Names Cosmos DB's five consistency levels
environment:
  os:
  - macos
  - windows
  - linux
  - cloud
  shell:
  - bash
  - zsh
  pkg:
  - brew
  - winget
  - apt
---
*Every kingdom's power is counted in its ledger. Lose a castle and you rebuild it. Corrupt the ledger and nobody knows what the kingdom owns, owes, or earned. The Librarians (database administrators) of the realm guard the Archives (databases) for this reason, and the wisest of them know a quiet truth: the fastest, most globally scalable archive is not the right home for a ledger. The right home is the one that refuses to record a lie.*

*This is Chapter VI of [The Sky Citadel](/quests/codex/sky-citadel/), covering the AZ-305 domain *Design data storage solutions* (20–25%). The exam cares less about writing SQL than about choosing the right platform for integrity, consistency, scale, latency, security, integration and cost. Chapter VI sits at Level 1101; the campaign uses the level for progression, so the topic differs from that level hub's machine-learning theme.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Map the Archives** — which Azure data service fits which requirement, relational and not
- [ ] **Read consistency** — strong to eventual, and what each costs in latency and availability
- [ ] **Score the candidates** — a weighted decision matrix with must-haves, for an ERP ledger
- [ ] **Raise PostgreSQL** — a flexible server, sized and secured for a lab
- [ ] **Make the database refuse a lie** — a ledger that cannot commit an unbalanced entry
- [ ] **Place the satellites** — files, integration, events and analytics around the ledger

## 🗺️ Quest Prerequisites

- **[Chapter V: The Landing Ground](/quests/1100/sky-citadel-05-the-landing-ground/)** — identity and governance designs this data will live under
- **[Data Warehousing](/quests/1100/data-warehousing/)** — useful background for the analytics half of this chapter
- **Transactions and constraints** — you know what `BEGIN`, `COMMIT`, a foreign key and a `CHECK` do
- **The Azure CLI, signed in to your lab subscription** — as in Act One (`az account show` names the right one)
- **About USD 2–5 of lab spend** — a Burstable server for a few hours. **Keep it (stopped) for Chapter VII.**

## 🌍 Choose Your Adventure Platform

*You need the `psql` client to talk to PostgreSQL.*

### 🍎 macOS

```bash
brew install libpq
echo 'export PATH="$(brew --prefix libpq)/bin:$PATH"' >> ~/.zshrc && source ~/.zshrc
psql --version
```

### 🪟 Windows

```powershell
# Simplest: run the Bash lab steps in WSL, then install the client there
wsl
# (inside WSL) sudo apt update && sudo apt install -y postgresql-client
```

Prefer native Windows? The installer from postgresql.org includes `psql`.

### 🐧 Linux

```bash
sudo apt update && sudo apt install -y postgresql-client
psql --version
```

### ☁️ Cloud

[Azure Cloud Shell](https://shell.azure.com) already has `psql`. Its outbound IP changes between sessions, so re-add your firewall rule if a new session cannot connect.

## 🧙‍♂️ Chapter 1: The Map of the Archives

### ⚔️ Skills You'll Forge

- Matching a data requirement to an Azure service
- Knowing what the relational options differ on

| Requirement | Azure service | The deciding detail |
|---|---|---|
| Relational, fully managed, SQL Server engine | **Azure SQL Database** | Serverless and Hyperscale options; elastic pools for many small databases |
| Near-full SQL Server compatibility (SQL Agent, cross-database queries, CLR) | **Azure SQL Managed Instance** | Instance-level features, lives inside your VNet |
| Full control of the database server and its OS | **SQL Server on Azure VMs** | You patch it; you can run anything |
| Open source relational | **Azure Database for PostgreSQL** (or MySQL) Flexible Server | Burstable to memory-optimized tiers, zone-redundant HA, read replicas |
| Globally distributed NoSQL with tunable consistency | **Azure Cosmos DB** | Single-digit millisecond reads, multi-region writes, partition key is everything |
| Documents and attachments | **Blob Storage** | Tiers and lifecycle (Chapter III) |
| Shared network files | **Azure Files** | SMB or NFS for relics that expect a drive |
| Enterprise data lake | **Data Lake Storage** | Blob Storage with a hierarchical namespace |
| ETL and orchestration | **Azure Data Factory** | Copy and transform between 90+ sources |
| Analytics and reporting | **Microsoft Fabric**, **Power BI** | Lakehouse, warehouse and reports in one platform |
| Real-time event ingestion | **Azure Event Hubs** | Millions of events per second, Kafka-compatible |

Cosmos DB lets you choose how fresh a read must be, and the exam expects you to know the five levels in order:

| Consistency | A read sees | Cost |
|---|---|---|
| **Strong** | The latest committed write, always | Highest latency; multi-region writes not allowed |
| **Bounded staleness** | Writes at most K versions or T seconds behind | High |
| **Session** (the default) | Your own writes, in order | Moderate |
| **Consistent prefix** | Writes in order, possibly behind | Low |
| **Eventual** | Writes eventually, in any order | Lowest |

### 🔍 Knowledge Check

- [ ] A legacy finance app uses SQL Agent jobs and cross-database queries. Which relational option, and why not Azure SQL Database?
- [ ] A shopping cart must show each user their own latest changes, worldwide, at low latency. Which Cosmos DB consistency level?
- [ ] Which service would hold the ERP's scanned invoices, and which would hold its journal lines?

## 🧙‍♂️ Chapter 2: Score the Candidates

### ⚔️ Skills You'll Forge

- Separating must-haves from weighted preferences
- Making a decision's reasoning explicit and reviewable

Here is the trap the Gilded Colossus sets: Cosmos DB scales further, replicates to more regions and answers faster than any relational option. None of that matters if the ledger needs something Cosmos DB does not give it. **The integrity requirements of the general ledger drive the architecture, not the most impressive feature list.**

An entry and its lines must commit together or not at all, and the database itself should refuse an orphan line or an unknown account. Cosmos DB offers transactions only within a single logical partition, and no foreign keys. It is a superb store for a product catalog or telemetry, and a poor home for double-entry books.

Save this as `decide.py`. Must-haves filter; weights rank what is left; the script tells you which requirement decided it:

```python
#!/usr/bin/env python3
"""decide.py: a weighted decision matrix for choosing a data platform.

Must-haves filter first; weights rank what is left. The scores are a
starting argument, not the truth: change them as you read the docs, and
record why in your decision record.
"""

# Requirements for an ERP general ledger. weight 0 + must=True = pass/fail gate.
REQUIREMENTS = {
    "multi_row_acid":     {"must": True,  "weight": 0, "why": "an entry and its lines commit together or not at all"},
    "constraints_fk":     {"must": False, "weight": 5, "why": "the database itself refuses an orphan line or a bad account"},
    "django_first_class": {"must": False, "weight": 4, "why": "DjangoERP's ORM and migrations run without a third-party backend"},
    "managed_ops":        {"must": False, "weight": 4, "why": "patching, backups and HA are the platform's job"},
    "zone_redundant_ha":  {"must": False, "weight": 3, "why": "survive a datacenter failure inside the region"},
    "small_scale_cost":   {"must": False, "weight": 3, "why": "a mid-sized company's ledger, not a hyperscale one"},
    "portability":        {"must": False, "weight": 3, "why": "the same engine runs on-premises or on another cloud"},
    "global_multi_write": {"must": False, "weight": 1, "why": "writes accepted in many regions at once (rarely needed by a ledger)"},
}

# Scores 0-5. For must-haves, 0 means "cannot", anything else means "can".
CANDIDATES = {
    "Azure SQL Database": {
        "multi_row_acid": 5, "constraints_fk": 5, "django_first_class": 3, "managed_ops": 5,
        "zone_redundant_ha": 5, "small_scale_cost": 4, "portability": 3, "global_multi_write": 1},
    "Azure SQL Managed Instance": {
        "multi_row_acid": 5, "constraints_fk": 5, "django_first_class": 3, "managed_ops": 4,
        "zone_redundant_ha": 4, "small_scale_cost": 1, "portability": 3, "global_multi_write": 1},
    "SQL Server on Azure VMs": {
        "multi_row_acid": 5, "constraints_fk": 5, "django_first_class": 3, "managed_ops": 1,
        "zone_redundant_ha": 3, "small_scale_cost": 2, "portability": 4, "global_multi_write": 1},
    "Azure Database for PostgreSQL": {
        "multi_row_acid": 5, "constraints_fk": 5, "django_first_class": 5, "managed_ops": 4,
        "zone_redundant_ha": 4, "small_scale_cost": 5, "portability": 5, "global_multi_write": 1},
    "Azure Cosmos DB (NoSQL)": {
        "multi_row_acid": 0, "constraints_fk": 0, "django_first_class": 1, "managed_ops": 5,
        "zone_redundant_ha": 5, "small_scale_cost": 3, "portability": 1, "global_multi_write": 5},
}


def main() -> None:
    weights = {k: r["weight"] for k, r in REQUIREMENTS.items() if not r["must"]}
    best_possible = 5 * sum(weights.values())
    rows = []
    for name, scores in CANDIDATES.items():
        failed = [k for k, r in REQUIREMENTS.items() if r["must"] and scores[k] == 0]
        total = sum(scores[k] * w for k, w in weights.items())
        rows.append((not failed, total, name, failed))

    rows.sort(key=lambda r: (r[0], r[1]), reverse=True)
    print(f"{'Candidate':32} {'Score':>7}  Verdict")
    for passed, total, name, failed in rows:
        verdict = "ok" if passed else "REJECTED: fails " + ", ".join(failed)
        print(f"{name:32} {100 * total / best_possible:6.1f}%  {verdict}")

    winner, runner_up = rows[0], rows[1]
    gaps = {k: (CANDIDATES[winner[2]][k] - CANDIDATES[runner_up[2]][k]) * w for k, w in weights.items()}
    decider = max(gaps, key=gaps.get)
    print(f"\n{winner[2]} beats {runner_up[2]} mostly on '{decider}': {REQUIREMENTS[decider]['why']}.")

    gilded = [n for _, _, n, f in rows if f and CANDIDATES[n]["global_multi_write"] == 5]
    for name in gilded:
        print(f"Gilded Colossus warning: {name} scores best on the requirement this ledger barely needs, and fails a must-have.")


if __name__ == "__main__":
    main()
```

```bash
python3 decide.py
```

The scores are a starting argument. Change them as you read Microsoft's documentation, change the weights to your own company's needs, and keep every change in Git with a reason. A matrix whose numbers nobody can defend is just decoration. One whose every number has a sentence behind it is a decision record.

### 🔍 Knowledge Check

- [ ] Which change to the weights would make Azure SQL Database win? Is there a real company for which that is right?
- [ ] Why is `multi_row_acid` a gate rather than a weight?
- [ ] What does "partition key is everything" mean for a Cosmos DB design?

## 🧙‍♂️ Chapter 3: Raise the Ledger's Archive

### ⚔️ Skills You'll Forge

- Creating a PostgreSQL flexible server with a narrow firewall
- Connecting with TLS
- Stopping a server to save compute cost

```bash
LOCATION=centralus
RG=rg-citadel-ledger
PG="pg-citadel-$RANDOM"
echo "LEDGER_RG=$RG" >> ~/citadel.env  # Chapter VII restores this server
echo "PG=$PG" >> ~/citadel.env
PG_PASS="Pg1-$(python3 -c 'import secrets; print(secrets.token_urlsafe(24))')"
MYIP=$(curl -s https://api.ipify.org)

az group create --name "$RG" --location "$LOCATION" --tags cost-center=learning env=lab
az postgres flexible-server create --name "$PG" --resource-group "$RG" --location "$LOCATION" \
  --tier Burstable --sku-name Standard_B1ms --storage-size 32 --version 17 \
  --admin-user erpadmin --admin-password "$PG_PASS" \
  --public-access "$MYIP" --backup-retention 7 --tags cost-center=learning
az postgres flexible-server db create --resource-group "$RG" --server-name "$PG" --database-name erp
```

The lab choices, and what production would choose instead:

| Lab | Production |
|---|---|
| Burstable B1ms | General Purpose or Memory Optimized, sized from load tests |
| Public access, one IP allowed | Private access: VNet integration or a private endpoint (Chapter II) |
| No high availability (Burstable cannot have it) | Zone-redundant HA: a standby in another zone, automatic failover |
| Password authentication | Microsoft Entra authentication, so apps connect with managed identities |
| 7-day backup retention | Up to 35 days, plus geo-redundant backup if the region itself is a risk |

The password lives only in your shell variable. Do not write it to a file or a chat. Connect with TLS required:

```bash
export PGURL="host=$PG.postgres.database.azure.com port=5432 dbname=erp user=erpadmin sslmode=require"
PGPASSWORD="$PG_PASS" psql "$PGURL" -c "select version();"
```

### 🔍 Knowledge Check

- [ ] Why can a Burstable server not have zone-redundant high availability, and what does that tell you about tier choice for production?
- [ ] What does `sslmode=require` protect against?
- [ ] Which authentication method removes the database password from the ERP's configuration?

## 🧙‍♂️ Chapter 4: The Ledger That Refuses to Lie

### ⚔️ Skills You'll Forge

- Enforcing invariants with constraints and a deferred constraint trigger
- Proving atomicity by watching a commit fail

DjangoERP checks that every journal entry balances in its services and serializers. A careful architect also makes the database refuse an unbalanced entry, so that a buggy script, a manual fix or a future integration cannot slip one past the application. Each line is checked on insert. The entry's balance is checked once, at `COMMIT`, after all its lines exist, and deleting or moving a line re-checks every entry it touched. Save this as `ledger.sql`:

```sql
-- ledger.sql: a double-entry ledger that refuses to go out of balance.
-- Run with: psql "$PGURL" -v ON_ERROR_STOP=0 -f ledger.sql

DROP TABLE IF EXISTS journal_line, journal_entry, account CASCADE;

CREATE TABLE account (
    code        text PRIMARY KEY,
    name        text NOT NULL,
    kind        text NOT NULL CHECK (kind IN ('asset', 'liability', 'equity', 'revenue', 'expense'))
);

CREATE TABLE journal_entry (
    id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    posted_on   date NOT NULL DEFAULT current_date,
    memo        text NOT NULL
);

CREATE TABLE journal_line (
    id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    entry_id    bigint NOT NULL REFERENCES journal_entry (id),
    account     text NOT NULL REFERENCES account (code),
    debit       numeric(20, 2) NOT NULL DEFAULT 0 CHECK (debit >= 0),
    credit      numeric(20, 2) NOT NULL DEFAULT 0 CHECK (credit >= 0),
    -- A line is a debit or a credit, never both, never neither.
    CHECK ((debit = 0) <> (credit = 0))
);

-- Balance is checked once per entry, at COMMIT, after all its lines exist.
-- Inserts, updates and deletes all re-check every entry they touched.
CREATE OR REPLACE FUNCTION assert_entry_balanced() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE
    touched bigint;
    d numeric;
    c numeric;
BEGIN
    FOR touched IN
        SELECT DISTINCT id FROM unnest(ARRAY[
            CASE WHEN TG_OP <> 'INSERT' THEN OLD.entry_id END,
            CASE WHEN TG_OP <> 'DELETE' THEN NEW.entry_id END]) AS id
        WHERE id IS NOT NULL
    LOOP
        SELECT coalesce(sum(debit), 0), coalesce(sum(credit), 0) INTO d, c
        FROM journal_line WHERE entry_id = touched;
        IF d <> c THEN
            RAISE EXCEPTION 'entry % is out of balance: debits % <> credits %', touched, d, c;
        END IF;
    END LOOP;
    RETURN NULL;
END;
$$;

CREATE CONSTRAINT TRIGGER entry_must_balance
    AFTER INSERT OR UPDATE OR DELETE ON journal_line
    DEFERRABLE INITIALLY DEFERRED
    FOR EACH ROW EXECUTE FUNCTION assert_entry_balanced();

INSERT INTO account VALUES
    ('1000', 'Cash', 'asset'),
    ('1200', 'Inventory', 'asset'),
    ('2000', 'Accounts payable', 'liability');

-- 1. A balanced purchase: commits.
BEGIN;
INSERT INTO journal_entry (memo) VALUES ('Steel coil received');
INSERT INTO journal_line (entry_id, account, debit) VALUES (currval('journal_entry_id_seq'), '1200', 4200.00);
INSERT INTO journal_line (entry_id, account, credit) VALUES (currval('journal_entry_id_seq'), '2000', 4200.00);
COMMIT;

-- 2. An unbalanced entry: every line is valid alone, but COMMIT refuses the whole entry.
BEGIN;
INSERT INTO journal_entry (memo) VALUES ('Fat-fingered payment');
INSERT INTO journal_line (entry_id, account, debit) VALUES (currval('journal_entry_id_seq'), '2000', 4200.00);
INSERT INTO journal_line (entry_id, account, credit) VALUES (currval('journal_entry_id_seq'), '1000', 420.00);
COMMIT;

-- 3. Deleting half of a balanced entry: refused at COMMIT as well.
BEGIN;
DELETE FROM journal_line WHERE entry_id = 1 AND credit > 0;
COMMIT;

-- 4. The proof: only the balanced entry survived, whole, and the trial balance foots.
SELECT e.id, e.memo, sum(l.debit) AS debits, sum(l.credit) AS credits
FROM journal_entry e JOIN journal_line l ON l.entry_id = e.id
GROUP BY e.id, e.memo ORDER BY e.id;

SELECT sum(debit) AS total_debits, sum(credit) AS total_credits,
       sum(debit) = sum(credit) AS trial_balance_foots
FROM journal_line;
```

```bash
PGPASSWORD="$PG_PASS" psql "$PGURL" -v ON_ERROR_STOP=0 -f ledger.sql
```

You will see the second entry fail at `COMMIT` with `entry 2 is out of balance: debits 4200.00 <> credits 420.00`. Its header and both lines vanish together, which is atomicity. The attempt to delete half of the first entry fails the same way, and the trial balance still foots. The script is safe to run again: it drops and recreates its tables each time. That refusal is the property the decision matrix's must-have protects, and the reason this chapter's answer is a relational database.

### 🏰 Deep Dungeon (optional): Run DjangoERP's Own Demo on It

DjangoERP ships a `demo_erp` command that runs plan, buy, make, ship, bill and collect through its real services and fails if the books do not balance. Point it at your Azure server (Python 3.12 or newer):

```bash
git clone https://github.com/bamr87/djangoerp && cd djangoerp
python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
export DATABASE_URL="postgres://erpadmin:$PG_PASS@$PG.postgres.database.azure.com:5432/erp?sslmode=require"
python manage.py migrate
python manage.py demo_erp
```

### 🔍 Knowledge Check

- [ ] Why check the balance at `COMMIT` instead of after each line?
- [ ] An integration bypasses the ERP and writes lines directly. Which layer still protects the books?
- [ ] What would it take to give Cosmos DB the same guarantee, and is it worth it?

## 🧙‍♂️ Chapter 5: The Satellites Around the Ledger

### ⚔️ Skills You'll Forge

- Designing the data services around a transactional core

The ledger is the core, but an ERP's data does not end there. An architect places each kind of data in the store that suits it:

```mermaid
flowchart LR
    MES[🏭 Plant MES<br/>on-premises] -- events --> EH[Event Hubs]
    EH --> ERP
    ERP[⚙️ DjangoERP<br/>Container Apps] -- transactions --> PG[(🐘 PostgreSQL<br/>the ledger)]
    ERP -- invoices and scans --> BLOB[(🗄️ Blob Storage<br/>lifecycle to Cold)]
    PG -- nightly extract --> ADF[Data Factory]
    ADF --> LAKE[(Data Lake / Fabric)]
    LAKE --> BI[📊 Power BI]
```

- **Transactions stay relational.** The ledger, orders and inventory moves need ACID.
- **Files leave the database.** Scans and PDFs go to Blob Storage, with only their URLs in the ledger.
- **High-volume telemetry stays out of the ledger.** Machine events land in Event Hubs; only their business consequences (a completed work order) become ledger entries.
- **Reporting does not run on the ledger.** Data Factory or Fabric copies data out on a schedule, so a heavy report never slows month-end posting.

Then keep the server for the next chapter, stopped so you pay only for storage:

```bash
az postgres flexible-server stop --name "$PG" --resource-group "$RG"
# A stopped server restarts by itself after 7 days. Start it with:
# az postgres flexible-server start --name "$PG" --resource-group "$RG"
```

### 🔍 Knowledge Check

- [ ] Why should month-end reports not run directly against the ledger?
- [ ] A plant sends 5,000 sensor readings a second. Where do they land, and what reaches the ledger?

## 🎮 Implementation Challenge: The Ledger Keeper's Record

**Objective:** Decide where your capstone ERP's data lives, and prove the decision protects the books.

Add to your `azure-enterprise-architecture` repository:

- `architecture/data-architecture.md` — the satellite diagram adapted to your ERP, one sentence per store explaining why it holds what it holds
- `architecture/decisions/0002-ledger-database.md` — the ADR template from Chapter V, with your `decide.py` output pasted in and every score you changed explained
- `tools/decide.py` and `database/ledger.sql`

**Success Criteria:**

- [ ] `decide.py` runs with your own weights and scores
- [ ] ADR-0002 names the rejected options and the requirement that rejected each
- [ ] `ledger.sql` refuses the unbalanced entry on your Azure server
- [ ] The server is **stopped, not deleted**, and `~/citadel.env` holds its `PG` and `LEDGER_RG` for Chapter VII

## ⚔️ Exam Corner: AZ-305 Data Storage

<details markdown="1">
<summary>1. A company is migrating 200 small SQL Server databases with unpredictable, mostly idle usage. They want the lowest cost on a managed service. What do you recommend?</summary>

**Azure SQL Database in an elastic pool**, so the databases share a pool of resources instead of each paying for its peak.
</details>

<details markdown="1">
<summary>2. An app needs a document store with writes in three regions and reads under 10 ms everywhere. What do you recommend, and which consistency level is not available?</summary>

**Azure Cosmos DB** with multi-region writes. **Strong** consistency is not available with multiple write regions.
</details>

<details markdown="1">
<summary>3. A ledger table must prove to auditors that no historical row was altered, even by a database administrator. What Azure SQL feature fits?</summary>

**Ledger tables** in Azure SQL Database, which keep a cryptographic history that can be verified against stored digests.
</details>

## 🔍 Quest Network

```mermaid
graph LR
    C5[🗺️ V · Landing Ground] --> C6[📚 VI · Ledger Keeper's Choice]
    DW[Data Warehousing] -.-> C6
    C6 --> C7[🌅 VII · Unbroken Realm]
```

## 🏆 Quest Rewards & Achievements

- 📚 **Ledger Keeper** — chose a data platform from the ledger's requirements and proved the books stay balanced
- ⚡ **Skills unlocked:** Azure data service selection, Cosmos DB consistency levels, weighted decision matrices, PostgreSQL Flexible Server, database-enforced invariants, data architecture around a transactional core
- 🧾 **Portfolio:** `data-architecture.md`, ADR-0002, `decide.py` and `ledger.sql`

## 🗺️ Next Steps in Your Journey

- 🌅 **Next chapter:** [The Unbroken Realm: Business Continuity and Trade-offs](/quests/1110/sky-citadel-07-the-unbroken-realm/)
- 🏰 **Campaign hub:** [The Sky Citadel](/quests/codex/sky-citadel/)
- 🔁 **Related:** [ETL Pipeline Design](/quests/1100/etl-pipeline-design/), for the nightly extract

## 📚 Resources

- [Choose a data store](https://learn.microsoft.com/azure/architecture/guide/technology-choices/data-store-overview) — Microsoft's data store decision guide
- [Azure Database for PostgreSQL flexible server](https://learn.microsoft.com/azure/postgresql/flexible-server/overview) — tiers, HA and backups
- [Consistency levels in Azure Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/consistency-levels) — the five levels in detail
- [Ledger overview for Azure SQL](https://learn.microsoft.com/sql/relational-databases/security/ledger/ledger-overview) — tamper-evident tables
- [PostgreSQL constraint triggers](https://www.postgresql.org/docs/current/sql-createtrigger.html) — `DEFERRABLE INITIALLY DEFERRED` explained
- [DjangoERP](https://github.com/bamr87/djangoerp) — double-entry rules enforced in services, serializers and the database

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Sky Citadel — Azure Solutions Architect Expert]] **Level hub:** [[Level 1101: Machine Learning & AI]] **Previous:** [[The Landing Ground: Design Azure Landing Zones and Identity]] **Next:** [[The Unbroken Realm: Business Continuity and Trade-offs]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Landing Ground: Design Azure Landing Zones and Identity]] · [[Data Warehousing: Build a Dimensional Star Schema in SQL]] **Unlocks:** [[The Unbroken Realm: Business Continuity and Trade-offs]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
