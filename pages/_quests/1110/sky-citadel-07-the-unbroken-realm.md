---
title: 'The Unbroken Realm: Business Continuity and Trade-offs'
description: 'Design for failure with numbers: RPO and RTO, availability arithmetic, zones and regions, DR patterns priced against the cost of downtime, the Well-Architected trade-offs, and a timed point-in-time restore of a live ledger.'
excerpt: 'Chapter VII of The Sky Citadel: business continuity measured, priced and rehearsed.'
date: '2026-12-13T00:00:00.000Z'
lastmod: '2026-12-13T00:00:00.000Z'
level: '1110'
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
permalink: /quests/1110/sky-citadel-07-the-unbroken-realm/
fmContentType: quest
layout: quest
draft: false
comments: true
mermaid: true
categories:
- Quests
- Cloud
- Azure
- Reliability
- Architecture
tags:
- '1110'
- azure
- az-305
- disaster-recovery
- reliability
- well-architected
- main_quest
- project-based
- gamified-learning
keywords:
  primary:
  - '1110'
  - business-continuity
  - disaster-recovery
  - az-305
  secondary:
  - rpo
  - rto
  - composite-sla
  - availability-zones
  - well-architected-framework
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Has completed Chapter VI of The Sky Citadel
  - Comfortable with percentages and a little probability
  system_requirements:
  - The stopped PostgreSQL server from Chapter VI
  - The Azure CLI, Python 3 and psql, or Azure Cloud Shell
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/1101/sky-citadel-06-the-ledger-keepers-choice/
  - /quests/1110/scaling-strategies/
  unlocks_quests:
  - /quests/1111/sky-citadel-08-the-architects-crown/
rewards:
  badges:
  - 🌅 Unbroken Warden — priced resilience against downtime and timed a real recovery
  skills_unlocked:
  - ⏱️ RPO, RTO, SLA and composite availability
  - 🗺️ Availability zones, region pairs and DR patterns
  - 💹 Pricing resilience against the cost of downtime
  - ⚖️ Well-Architected trade-offs
  progression_points: 150
validation_criteria:
  completion_requirements:
  - sla.py and dr_econ.py run with your own inputs
  - A point-in-time restore of the Chapter VI server, timed from start to first query
  - A disaster recovery runbook with promised and measured RPO and RTO side by side
  skill_demonstrations:
  - Can compute the composite availability of a design
  - Can justify a DR pattern by its cost and the targets it meets
  knowledge_checks:
  - Distinguishes RPO from RTO, and SLA from SLO
  - Explains why the five Well-Architected pillars compete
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
*Every realm falls sometimes. Datacenters lose power, regions lose networks, and somebody, someday, runs the wrong script against the ledger. The Unbroken Realm is not one that never falls. It is one whose keepers decided in advance how much they could afford to lose, how long they could afford to be dark, and what that protection was worth. Then they rehearsed the rites (restore drills) until the numbers were measured instead of hoped.*

*This is Chapter VII of [The Sky Citadel](/quests/codex/sky-citadel/), covering the AZ-305 domain *Design business continuity solutions* (15–20%) and the Well-Architected Framework that runs through every design question. It sits at Level 1110, the realm's quality level. Resilience is quality measured under failure.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Speak in two numbers** — RPO and RTO, and how they differ from an SLA
- [ ] **Do the availability arithmetic** — nines to minutes, and services in series and in parallel
- [ ] **Know Azure's failure domains** — zones, regions, pairs, and which services are zone-redundant
- [ ] **Price a DR pattern** — backup and restore, pilot light, warm standby, active-active, against the cost of downtime
- [ ] **Weigh the five pillars** — and write down which one you traded for which
- [ ] **Rehearse the rite** — restore the Chapter VI ledger to a point in time, and time it

## 🗺️ Quest Prerequisites

- **[Chapter VI: The Ledger Keeper's Choice](/quests/1101/sky-citadel-06-the-ledger-keepers-choice/)** — its PostgreSQL server, stopped and waiting
- **[Scaling Strategies](/quests/1110/scaling-strategies/)** — horizontal growth and the CAP theorem, as background
- **Your realm ledger** — `~/citadel.env`, where Chapter VI saved the server name (`PG`) and its resource group

## 🌍 Choose Your Adventure Platform

*The same tools as Chapter VI: the Azure CLI, Python 3 and `psql`.*

### 🍎 macOS

```bash
python3 --version && psql --version && az version --query '"azure-cli"'
```

### 🪟 Windows

```powershell
wsl   # then run the lab in Bash, as in Chapter VI
```

### 🐧 Linux

```bash
python3 --version && psql --version && az version --query '"azure-cli"'
```

### ☁️ Cloud

[Azure Cloud Shell](https://shell.azure.com) has all three. Remember to re-allow its IP on the server's firewall.

## 🧙‍♂️ Chapter 1: Two Numbers Before Any Design

### ⚔️ Skills You'll Forge

- Turning business pain into RPO and RTO
- Separating promises (SLAs) from targets (SLOs)

**RPO, Recovery Point Objective:** the maximum acceptable data loss, measured in time. *"We can lose at most 15 minutes of transactions."*

**RTO, Recovery Time Objective:** the maximum time to restore service. *"The ERP must be back within four hours."*

Both come from the business, not from IT. Ask the controller what re-keying an hour of invoices costs, and ask the plant manager what an hour without the ERP does to shipping. Then write the answers down as numbers.

| Term | Means | Who sets it |
|---|---|---|
| **SLA** | A provider's contractual promise, with service credits if broken | Microsoft, per service and SKU |
| **SLO** | Your own target for your system | You and the business |
| **SLI** | The measurement you compare against the SLO | Your monitoring |
| **MTTR** | Mean time to recover from a failure | Measured from incidents |

An SLA is not a design. Microsoft's credit for a missed SLA is a fraction of a monthly bill; your cost of downtime is your business.

### 🔍 Knowledge Check

- [ ] A financial system can tolerate no more than five minutes of lost transactions. RPO or RTO?
- [ ] Why should IT never invent the RPO and RTO alone?
- [ ] If Microsoft misses a service's SLA, who pays for your lost sales?

## 🧙‍♂️ Chapter 2: The Arithmetic of Nines

### ⚔️ Skills You'll Forge

- Converting availability targets into downtime budgets
- Computing composite availability for serial and redundant designs

Save this as `sla.py`:

```python
#!/usr/bin/env python3
"""sla.py: availability arithmetic for architects.

1. What each "nine" allows in downtime.
2. Composite availability: services in series multiply; redundant copies in
   parallel fail only together.
The service figures below are illustrative inputs. Look up the current SLA for
each service and SKU you actually use before you trust the result.
"""
from math import prod

HOURS_PER_YEAR = 365 * 24
MINUTES_PER_YEAR = HOURS_PER_YEAR * 60


def downtime(availability: float) -> tuple[float, float]:
    """Allowed downtime in minutes per year and per average month."""
    per_year = (1 - availability) * MINUTES_PER_YEAR
    return per_year, per_year / 12


def human(minutes: float) -> str:
    if minutes >= 24 * 60:
        return f"{minutes / (24 * 60):.2f} days"
    if minutes >= 60:
        return f"{minutes / 60:.2f} hours"
    return f"{minutes:.2f} min"


def serial(*parts: float) -> float:
    """Every part must be up: availability multiplies."""
    return prod(parts)


def parallel(*copies: float) -> float:
    """Any one copy is enough: the system fails only if all copies fail."""
    return 1 - prod(1 - a for a in copies)


def main() -> None:
    print(f"{'Target':>9}  {'Down per year':>14}  {'Down per month':>15}")
    for target in (0.99, 0.999, 0.9995, 0.9999, 0.99999):
        year, month = downtime(target)
        print(f"{target:>9.3%}  {human(year):>14}  {human(month):>15}")

    # One region: every request crosses all four services in series.
    region = {
        "Front Door": 0.9999,
        "Container Apps": 0.9995,
        "PostgreSQL (zone-redundant HA)": 0.9999,
        "Key Vault": 0.9999,
    }
    one_region = serial(*region.values())
    print("\nOne region, services in series:")
    for name, a in region.items():
        print(f"  {name:32} {a:.4%}")
    print(f"  {'composite':32} {one_region:.4%}  (down {human(downtime(one_region)[0])} a year)")

    # Two regions behind the same global front door, either one can serve.
    regional_stack = serial(region["Container Apps"], region["PostgreSQL (zone-redundant HA)"], region["Key Vault"])
    two_regions = serial(region["Front Door"], parallel(regional_stack, regional_stack))
    print(f"\nTwo regions, active-passive behind Front Door: {two_regions:.5%}"
          f"  (down {human(downtime(two_regions)[0])} a year, before failover time)")


if __name__ == "__main__":
    main()
```

```bash
python3 sla.py
```

Read the output carefully, because it holds three lessons the exam keeps asking about:

- **Each extra nine cuts the downtime budget tenfold.** 99.9% allows 8.76 hours a year; 99.99% allows 52.56 minutes; 99.999% allows about five minutes, and almost no single-region design reaches it.
- **Serial services multiply.** Four services at 99.95–99.99% give about 99.92%, worse than any one of them. Every dependency in the request path lowers your ceiling.
- **Redundancy multiplies the other way.** Two independent regional stacks behind one global entry point reach far higher. The model assumes the copies fail independently and the failover is instant. Real failovers take minutes, and real failures are often correlated.

The figures in the script are illustrative. Microsoft's SLAs vary by service, SKU and configuration (zone-redundant HA, for example, earns a higher SLA than a single server). Look up the current terms for exactly what you deploy.

### 🔍 Knowledge Check

- [ ] Your design chains six services at 99.95% each. What is the composite, and is it above 99.9%?
- [ ] Why does adding a cache *in series* lower availability, but adding a second region *in parallel* raise it?
- [ ] What assumption in `parallel()` would a skeptical reviewer attack first?

## 🧙‍♂️ Chapter 3: Failure Domains and Recovery Patterns

### ⚔️ Skills You'll Forge

- Placing redundancy at the right failure domain
- Matching DR patterns to targets and budgets

```mermaid
flowchart LR
    subgraph R1[Region A]
        Z1[Zone 1] --- Z2[Zone 2] --- Z3[Zone 3]
    end
    subgraph R2[Region B]
        Y1[Zone 1] --- Y2[Zone 2] --- Y3[Zone 3]
    end
    R1 -- replication or backups --> R2
```

| Failure domain | Protected by | Azure examples |
|---|---|---|
| A host or rack | Availability sets, platform redundancy | VM availability sets, LRS |
| A datacenter (zone) | Zone-redundant services and deployments | ZRS storage, zone-redundant PostgreSQL HA, zone-redundant Container Apps environments |
| A whole region | A second region and a failover plan | GZRS, geo-replicas, geo-redundant backups, Site Recovery, Front Door |
| A human mistake or ransomware | Backups that are separate, versioned and protected | Point-in-time restore, Azure Backup, immutable storage |

Many regions have a **paired region** for staggered platform updates and geo-redundant storage, but some newer regions have no pair. Check before you assume one. And note the last row: zones and regions do nothing against a bad `DELETE`, which replicates faithfully everywhere. Only backups help there.

The four classic DR patterns trade money for recovery speed:

| Pattern | In the second region | Typical RTO | Typical RPO | Cost |
|---|---|---|---|---|
| **Backup and restore** | Only backups | Hours | Up to the backup interval | Lowest |
| **Pilot light** | Replicated data; compute deployed on failover from code | Tens of minutes to hours | Minutes | Low |
| **Warm standby** | Replicated data and a small running copy of the app | Minutes | Minutes | Medium |
| **Active-active** | A full copy serving traffic | Near zero | Near zero, if the data tier supports multi-region writes | Highest |

One trap: some capabilities must be chosen **on day one**. PostgreSQL flexible server's geo-redundant backup, for example, can only be enabled when the server is created. A design review that comes after deployment may be too late to change it.

### 🔍 Knowledge Check

- [ ] Which pattern protects against an engineer dropping a table, and which does not?
- [ ] A design claims active-active on a single-writer PostgreSQL server. What is wrong with the claim?
- [ ] Why is "region pair" not something to assume for every region?

## 🧙‍♂️ Chapter 4: Price the Resilience

### ⚔️ Skills You'll Forge

- Comparing DR options by total yearly cost, not infrastructure cost alone
- Finding where a decision flips

The architect's question is never *"Can we make it more available?"* The answer is always yes. The question is *"Is the next nine worth its price to this business?"* Save this as `dr_econ.py`:

```python
#!/usr/bin/env python3
"""dr_econ.py: is more resilience worth its price?

For each disaster-recovery option: does it meet the business's RTO and RPO
targets (the must-haves), and what is its yearly cost plus expected loss?
Every number here is an input to argue about. The probability is the
shakiest, so the script also prints where the decision would flip.
"""

# The business's targets for a regional disaster (from the ERP's owners, not from IT).
TARGET_RTO_HOURS = 4.0
TARGET_RPO_MINUTES = 15.0

# What an outage costs: idle lines and missed shipments, plus re-keying lost transactions.
DOWNTIME_COST_PER_HOUR = 8_000
LOST_DATA_COST_PER_HOUR = 5_000

# Chance per year of losing the whole primary region (illustrative).
P_REGIONAL_DISASTER = 0.02

OPTIONS = [
    # name, extra yearly infrastructure cost, RTO hours, RPO minutes
    ("Backup and restore (geo-redundant backups)", 600, 8.0, 60.0),
    ("Pilot light (replica DB, app deployed on demand)", 4_800, 2.0, 5.0),
    ("Warm standby (replica DB, small app running)", 9_600, 0.5, 5.0),
    ("Active-active (two live regions, multi-write data)", 30_000, 0.05, 0.0),
]


def expected_loss(rto_h: float, rpo_min: float) -> float:
    return P_REGIONAL_DISASTER * (rto_h * DOWNTIME_COST_PER_HOUR + rpo_min / 60 * LOST_DATA_COST_PER_HOUR)


def main() -> None:
    print(f"Targets: RTO <= {TARGET_RTO_HOURS} h, RPO <= {TARGET_RPO_MINUTES} min, "
          f"P(regional disaster) = {P_REGIONAL_DISASTER}/year\n")
    print(f"{'Option':52} {'Infra/yr':>9} {'Exp. loss/yr':>12} {'Total/yr':>9}  Meets targets?")
    rows = []
    for name, infra, rto, rpo in OPTIONS:
        loss = expected_loss(rto, rpo)
        meets = rto <= TARGET_RTO_HOURS and rpo <= TARGET_RPO_MINUTES
        rows.append((name, infra, rto, rpo, loss, meets))
        print(f"{name:52} {infra:>9,.0f} {loss:>12,.0f} {infra + loss:>9,.0f}  {'yes' if meets else 'NO'}")

    eligible = sorted((r for r in rows if r[5]), key=lambda r: r[1] + r[4])
    best = eligible[0]
    print(f"\nCheapest option that meets the targets: {best[0]}")

    # Where would the next, more resilient option become worth it?
    richer = [r for r in eligible if r[1] > best[1]]
    if richer:
        nxt = min(richer, key=lambda r: r[1])
        avoided_per_event = (best[2] - nxt[2]) * DOWNTIME_COST_PER_HOUR + (best[3] - nxt[3]) / 60 * LOST_DATA_COST_PER_HOUR
        breakeven = (nxt[1] - best[1]) / avoided_per_event
        print(f"{nxt[0]} pays for itself only if P(regional disaster) > {breakeven:.2f} per year.")

    cheapest = min(rows, key=lambda r: r[1] + r[4])
    if not cheapest[5]:
        print(f"Note: '{cheapest[0]}' is cheapest overall but misses the targets. Cheap is not the same as fit.")


if __name__ == "__main__":
    main()
```

```bash
python3 dr_econ.py
```

The output makes three points that belong in any DR proposal. The cheapest option overall can fail the business's targets, so targets filter before cost ranks. The most resilient option can cost six times more to remove a few hundred dollars of expected loss: that is the Gilded Colossus wearing a reliability badge. And the probability of a regional disaster is the least certain input, so the script tells you how wrong it would have to be before the decision flips. A finance background is a real advantage here. This is an expected-value calculation that a CFO will recognize.

### 🔍 Knowledge Check

- [ ] Change `DOWNTIME_COST_PER_HOUR` to 50,000. Which option wins now, and why? (Check yourself: pilot light still wins, but warm standby now pays for itself above a 0.06 yearly chance instead of 0.40. Then try `P_REGIONAL_DISASTER = 0.1`.)
- [ ] Why do targets filter before cost ranks?
- [ ] Which input would you ask the business to sign off on, and which would you ask Microsoft's documentation for?

## 🧙‍♂️ Chapter 5: The Five Pillars Compete

### ⚔️ Skills You'll Forge

- Naming the pillar you are trading, and for what

The **Azure Well-Architected Framework** judges a workload on five pillars:

| Pillar | The question |
|---|---|
| **Reliability** | Can the system recover from failure and keep its promises? |
| **Security** | Are the data and infrastructure protected, and is access least-privilege? |
| **Cost Optimization** | Are we getting the most value for every unit spent? |
| **Operational Excellence** | Can we deploy, observe and change the system safely and often? |
| **Performance Efficiency** | Can it meet changing demand without waste? |

The most important principle is that **the pillars compete**. A second region raises reliability and cost. Private endpoints raise security and operational complexity. A cache raises performance and adds a dependency in series, lowering availability. Good designs do not maximize every pillar; they record each trade so the next architect can see it. Microsoft's free **Well-Architected Review** assessment and **Azure Advisor** score your workload against the pillars and suggest improvements.

Here is what recording the trades looks like for the ERP:

| Decision | Pillar gained | Pillar taxed | Why we accept the trade |
|---|---|---|---|
| Zone-redundant HA for PostgreSQL | Reliability | Cost Optimization: the standby roughly doubles database compute | A datacenter loss must not stop month-end posting |
| Private endpoint for the database | Security | Operational Excellence: private DNS to run and debug | No database may have a public endpoint |
| Burstable database in dev, General Purpose in production | Cost Optimization | Performance Efficiency: dev is slower than production | Dev load is tiny, and performance tests run in staging |

### 🔍 Knowledge Check

- [ ] Name one decision in your capstone that trades Cost Optimization for Reliability.
- [ ] Add three rows of your own to a trade-off table like the one above, in `architecture/solution-design.md`.
- [ ] Which pillar does a private endpoint serve, and which does it tax?

## 🧙‍♂️ Chapter 6: Rehearse the Rite — Restore the Ledger

### ⚔️ Skills You'll Forge

- Point-in-time restore of PostgreSQL flexible server
- Measuring a real RTO and RPO

Wake the Chapter VI server and reset its password, since the old one lived only in a shell that is gone:

```bash
source ~/citadel.env      # Chapter VI saved PG and LEDGER_RG here
RG="$LEDGER_RG"
: "${PG:?run Chapter VI first}" "${LEDGER_RG:?run Chapter VI first}"
# Run the rest of this lab in this one shell: the password and your IP live only in its variables.
az postgres flexible-server start --name "$PG" --resource-group "$RG"

PG_PASS="Pg1-$(python3 -c 'import secrets; print(secrets.token_urlsafe(24))')"
az postgres flexible-server update --name "$PG" --resource-group "$RG" --admin-password "$PG_PASS" --output none
MYIP=$(curl -s https://api.ipify.org)
az postgres flexible-server firewall-rule create --resource-group "$RG" --server-name "$PG" \
  --name my-ip --start-ip-address "$MYIP" --end-ip-address "$MYIP" --output none

export PGURL="host=$PG.postgres.database.azure.com port=5432 dbname=erp user=erpadmin sslmode=require"
export PGPASSWORD="$PG_PASS"
```

Record a good state, wait, then commit the realm's favorite disaster: a script run against the wrong database.

```bash
psql "$PGURL" -c "BEGIN;
  INSERT INTO journal_entry (memo) VALUES ('Before the storm');
  INSERT INTO journal_line (entry_id, account, debit) VALUES (currval('journal_entry_id_seq'), '1200', 950.00);
  INSERT INTO journal_line (entry_id, account, credit) VALUES (currval('journal_entry_id_seq'), '2000', 950.00);
  COMMIT;"
sleep 60
GOOD_MOMENT=$(date -u +%Y-%m-%dT%H:%M:%S+00:00)
echo "Last good moment: $GOOD_MOMENT"
sleep 60

psql "$PGURL" -c "TRUNCATE journal_line, journal_entry;"     # 💀 the ledger is gone
DISASTER_AT=$(date -u +%Y-%m-%dT%H:%M:%S+00:00)
psql "$PGURL" -c "SELECT count(*) AS lines_left FROM journal_line;"

# Point-in-time restore reaches only moments whose logs are already archived, which trails
# real time by a few minutes. Wait before restoring; this is your "noticing" time anyway.
sleep 300
```

If Azure answers that the restore time is later than the latest restore point, wait a few more minutes and run the restore again. A brand-new server also needs its first backup to finish before it can be restored; Chapter VI's server is old enough.

Restore to a **new** server at the last good moment, and time it. Point-in-time restore never overwrites the source, which is a safety feature with a cost: the application must be repointed to the new server, and that time counts toward your RTO.

```bash
START=$(date +%s)
az postgres flexible-server restore --resource-group "$RG" --name "$PG-restored" \
  --source-server "$PG" --restore-time "$GOOD_MOMENT"
echo "Restore took $(( ($(date +%s) - START) / 60 )) minutes"

# If the restored server refuses you, allow your IP on it too
az postgres flexible-server firewall-rule create --resource-group "$RG" --server-name "$PG-restored" \
  --name my-ip --start-ip-address "$MYIP" --end-ip-address "$MYIP" --output none
psql "host=$PG-restored.postgres.database.azure.com port=5432 dbname=erp user=erpadmin sslmode=require" \
  -c "SELECT id, memo FROM journal_entry ORDER BY id;"
```

"Before the storm" is back. Now fill in the numbers that matter:

- **Measured RPO:** anything written between `GOOD_MOMENT` and `DISASTER_AT` is lost. Here that window held nothing, but in production it would hold real invoices. For logical damage like this, point-in-time restore can return to any second in its retention window, so the restore point is a choice you make, and the closer to the disaster the better.
- **Measured RTO:** noticing the damage, deciding to restore, the restore itself, and repointing the ERP. The restore alone is rarely the longest part.
- **The regional case:** had the whole region failed, this restore would not help. You would need geo-redundant backup (chosen at creation) or a cross-region read replica to promote, with an RPO of up to about an hour or a few seconds respectively.

### 🔍 Knowledge Check

- [ ] Which part of your measured RTO took longest, and what would shorten it?
- [ ] Why would a zone-redundant HA standby not have saved you from `TRUNCATE`?
- [ ] What must be true at server creation for a geo-restore to be possible later?

## 🎮 Implementation Challenge: The Unbroken Runbook

**Objective:** Leave behind a DR strategy with numbers, and a runbook proven by one real rehearsal.

Add `architecture/disaster-recovery.md` to your capstone repository:

```markdown
# Disaster recovery: DjangoERP

## Targets (signed off by the business)
- RPO: 15 minutes   - RTO: 4 hours

## Composite availability
<paste sla.py output for YOUR design, with your sources for each SLA>

## Chosen pattern and its price
<paste dr_econ.py output with YOUR inputs; one paragraph on why this pattern>

## Runbook: logical corruption of the ledger
1. Detect: <which alert or report reveals it>
2. Decide: <who may authorize a restore>
3. Restore: az postgres flexible-server restore ... --restore-time <last good moment>
4. Verify: `SELECT sum(debit) = sum(credit) FROM journal_line;` returns true, and the newest entry is the last one before the damage
5. Repoint: <how the ERP's DATABASE_URL changes, and who does it>

## Rehearsal log
| Date | Scenario | Promised RTO | Measured RTO | Promised RPO | Measured RPO | Lessons |
|---|---|---|---|---|---|---|
| 2026-12-13 | TRUNCATE in production | 4 h | <yours> | 15 min | <yours> | <yours> |
```

**Success Criteria:**

- [ ] Both scripts run with your own inputs, and their outputs are in the document
- [ ] The rehearsal log row holds real measured numbers
- [ ] The document names one thing the chosen pattern does *not* protect against
- [ ] The cleanup below has run

### 🧹 Cleanup

```bash
az resource list --resource-group "$RG" --output table   # look first: only the two lab servers belong here
az group delete --name "$RG" --yes --no-wait              # both servers go with it
```

## ⚔️ Exam Corner: AZ-305 Business Continuity

<details markdown="1">
<summary>1. An app runs on VMs in one region. It must survive a datacenter failure with no data loss and minimal cost increase. What do you recommend?</summary>

Spread the VMs across **availability zones** behind a zone-redundant load balancer, and use zone-redundant storage and databases. A second region would also work, but costs more than this requirement demands.
</details>

<details markdown="1">
<summary>2. A SQL database needs automatic failover to another region with a single connection string that does not change. What do you recommend?</summary>

An **auto-failover group** (failover group) in Azure SQL, whose listener endpoint follows the primary.
</details>

<details markdown="1">
<summary>3. Backups must be impossible to delete, even by an administrator, for 30 days, because of ransomware. What do you configure?</summary>

**Immutable** backups or storage (for example, an immutable Backup vault with soft delete, or immutability policies on blob storage), combined with multi-user authorization for destructive operations.
</details>

<details markdown="1">
<summary>4. A PostgreSQL flexible server must survive a regional outage with an RPO of minutes, and its geo-redundant backup was never enabled. What do you recommend?</summary>

A **cross-region read replica**, promoted during the outage. Geo-redundant backup can only be enabled when a server is created, and geo-restore's RPO is up to about an hour anyway.
</details>

## 🔍 Quest Network

```mermaid
graph LR
    C6[📚 VI · Ledger Keeper's Choice] --> C7[🌅 VII · Unbroken Realm]
    SS[Scaling Strategies] -.-> C7
    C7 --> C8[🏰 VIII · Architect's Crown]
```

## 🏆 Quest Rewards & Achievements

- 🌅 **Unbroken Warden** — priced resilience against downtime and timed a real recovery
- ⚡ **Skills unlocked:** RPO and RTO, SLA, SLO and SLI, composite availability, failure domains, DR patterns, DR economics, Well-Architected trade-offs, point-in-time restore
- 🧾 **Portfolio:** `disaster-recovery.md`, `sla.py`, `dr_econ.py` and a real rehearsal log

## 🗺️ Next Steps in Your Journey

- 🏰 **Final chapter:** [The Architect's Crown: ERP Capstone and the AZ-305 Trial](/quests/1111/sky-citadel-08-the-architects-crown/)
- 🏰 **Campaign hub:** [The Sky Citadel](/quests/codex/sky-citadel/)
- 🐉 **Related:** [The Silent Network](/quests/codex/silent-network/), an epic about recovering a service that is running but not listening

## 📚 Resources

- [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/) — the five pillars and their trade-offs
- [Reliability: recovery targets](https://learn.microsoft.com/azure/well-architected/reliability/metrics) — defining RPO and RTO
- [Azure availability zones](https://learn.microsoft.com/azure/reliability/availability-zones-overview) — zone-redundant and zonal services
- [Azure region pairs and nonpaired regions](https://learn.microsoft.com/azure/reliability/cross-region-replication-azure) — which regions pair, and what that gives you
- [Backup and restore in PostgreSQL flexible server](https://learn.microsoft.com/azure/postgresql/flexible-server/concepts-backup-restore) — point-in-time and geo-restore
- [Service Level Agreements](https://www.microsoft.com/licensing/docs/view/Service-Level-Agreements-SLA-for-Online-Services) — the current SLA terms for every service

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Sky Citadel — Azure Solutions Architect Expert]] **Level hub:** [[Level 1110 - Quality Assurance]] **Previous:** [[The Ledger Keeper's Choice: Azure Data Architecture]] **Next:** [[The Architect's Crown: ERP Capstone and the AZ-305 Trial]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Ledger Keeper's Choice: Azure Data Architecture]] · [[Scaling Strategies: Horizontal Growth, Caching, and CAP]] **Unlocks:** [[The Architect's Crown: ERP Capstone and the AZ-305 Trial]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
