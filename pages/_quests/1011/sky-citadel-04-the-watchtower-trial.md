---
title: 'The Watchtower Trial: Monitor, Recover and Pass AZ-104'
description: 'Watch over your Azure estate with KQL, routed logs and alerts, run a real point-in-time restore, slay the Misconfig Hydra and sit the AZ-104 exam'
excerpt: 'Chapter IV of The Sky Citadel: monitoring, a real restore, a break-fix boss, and the AZ-104 exam.'
date: '2026-12-13T00:00:00.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '1011'
difficulty: ⚔️ Epic
estimated_time: 12-16 hours
primary_technology: azure
quest_type: main_quest
quest_series: The Sky Citadel
quest_line: The Sky Citadel
quest_arc: The Administrator's Oath
skill_focus: cloud
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/1011/sky-citadel-04-the-watchtower-trial/
fmContentType: quest
layout: quest
draft: false
comments: true
mermaid: true
categories:
- Quests
- Cloud
- Azure
- Monitoring
- Certification
tags:
- '1011'
- azure
- az-104
- azure-monitor
- kql
- backup
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - '1011'
  - azure-monitor
  - az-104
  - troubleshooting
  secondary:
  - log-analytics
  - kql
  - action-groups
  - point-in-time-restore
  - azure-backup
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Has completed Chapter III of The Sky Citadel
  - Can read a table of log lines
  system_requirements:
  - The rg-citadel-forge resource group from Chapter III, still running
  - The Azure CLI, or Azure Cloud Shell
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/1010/sky-citadel-03-the-forge-and-the-vault/
  - /quests/1010/monitoring-fundamentals/
  unlocks_quests:
  - /quests/1100/sky-citadel-05-the-landing-ground/
rewards:
  badges:
  - 🐍 Hydra Slayer — cleared a four-layer break-fix gauntlet with evidence for every fix
  - 🛡️ Paladin of the Heavens — passed AZ-104, Microsoft Certified Azure Administrator Associate
  skills_unlocked:
  - 🔭 Azure Monitor metrics, logs and the activity log
  - 📜 KQL queries in Log Analytics
  - 📯 Alert rules and action groups
  - ⏪ Point-in-time restore and Azure Backup
  - 🩺 Layered troubleshooting across network, identity and configuration
  progression_points: 150
validation_criteria:
  completion_requirements:
  - A KQL query that returns the ERP's own log lines
  - An alert rule wired to an action group that reached your inbox
  - A blob restored to an earlier point in time, verified by content
  - All four Hydra heads fixed, each with the command that proved the cause
  skill_demonstrations:
  - Can find the deciding layer of a failure instead of guessing
  - Can restore data and state the RPO the restore achieved
  knowledge_checks:
  - Explains the difference between metrics, logs and the activity log
  - Explains when to use Azure Backup and when to use Site Recovery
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
*A citadel is not lost on the day its gate falls. It is lost on the night before, when no one was on the watchtower, and on the morning after, when no one remembered how to rebuild. This chapter puts you on both shifts. First you learn to scry (monitoring): to see what your estate is doing through its logs and metrics, and to sound the Sentinel's Horn (alerting) only when it matters. Then you practice Benign Necromancy (backup and recovery), raising lost records from an earlier moment in time. Finally the Misconfig Hydra rises from your own estate, and you slay it head by head.*

*This is Chapter IV of [The Sky Citadel](/quests/codex/sky-citadel/), the last chapter of Act One. It covers monitoring and maintenance (10–15% of AZ-104), then sends you into the exam. Chapter IV sits at Level 1011; the campaign uses the level for progression, so the topic differs from that level hub's feature-development theme.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Know the three streams** — metrics, resource logs and the activity log, and where each one lives
- [ ] **Scry with KQL** — query your ERP's container logs and your Vault's blob operations in Log Analytics
- [ ] **Sound the horn** — an alert rule and an action group that actually reach you
- [ ] **Raise the dead** — restore deleted invoices to an earlier point in time, and state the RPO you achieved
- [ ] **Know the recovery tools** — Azure Backup, Site Recovery and soft delete, and which one a scenario needs
- [ ] **Slay the Misconfig Hydra** — four broken layers, fixed one at a time, each with evidence
- [ ] **Sit the AZ-104 trial** — book it, prepare for it, and pass it

## 🗺️ Quest Prerequisites

- **[Chapter III: The Forge and the Vault](/quests/1010/sky-citadel-03-the-forge-and-the-vault/)** — its resource group must still exist: the ERP container app, the registry and the storage account
- **[Monitoring Fundamentals](/quests/1010/monitoring-fundamentals/)** — metrics, logs and traces in general, before you learn Azure's version
- **Your lab variables** — set them again in a new terminal:

```bash
source ~/citadel.env      # written by Chapters I and III
RG="$FORGE_RG"
: "${ACR:?run Chapter III first}" "${SA:?run Chapter III first}"
: "${LOCATION:?run Chapter I first}" "${ALERT_EMAIL:?run Chapter I first}"

SA_ID=$(az storage account show --name "$SA" --resource-group "$RG" --query id --output tsv)
APP_ID=$(az containerapp show --name erp --resource-group "$RG" --query id --output tsv)
ACR_ID=$(az acr show --name "$ACR" --query id --output tsv)
```

## 🌍 Choose Your Adventure Platform

*Same forge as Chapter III. Nothing new to install.*

### 🍎 macOS

```bash
az version && az extension show --name containerapp --query version
```

### 🪟 Windows

```powershell
# Run the Bash lab steps in WSL or Cloud Shell
wsl
```

### 🐧 Linux

```bash
az version && az extension show --name containerapp --query version
```

### ☁️ Cloud

[Azure Cloud Shell](https://shell.azure.com) in **Bash** has everything. Its sessions time out, so keep your lab variables in a file and `source` it.

## 🧙‍♂️ Chapter 1: The Three Streams of the Watchtower

### ⚔️ Skills You'll Forge

- Knowing which signal answers which question
- Finding the Log Analytics workspace behind your apps

Azure Monitor gathers three different streams, and exam questions often turn on which one holds the answer:

| Stream | What it records | Kept by default | Ask it |
|---|---|---|---|
| **Metrics** | Numbers over time (CPU, requests, latency) | 93 days for platform metrics | "Is it slow or busy right now?" |
| **Resource logs** | What happened inside a resource (each blob read, each container line) | Nowhere, until you add a diagnostic setting | "What exactly did it do?" |
| **Activity log** | Control-plane operations on resources (create, delete, role changes) | 90 days | "Who changed what, and when?" |

**Log Analytics workspaces** hold logs you can query with **KQL** (Kusto Query Language). **Application Insights** adds application telemetry such as requests, dependencies and traces, now built on OpenTelemetry. **VM insights** and the **Azure Monitor Agent**, configured by data collection rules, bring guest OS logs and performance counters from VMs.

Your Container Apps environment already sends its logs to a workspace. Find it:

```bash
WS_CUSTOMER_ID=$(az containerapp env show --name cae-citadel --resource-group "$RG" \
  --query properties.appLogsConfiguration.logAnalyticsConfiguration.customerId --output tsv)
WS_ID=$(az monitor log-analytics workspace list --resource-group "$RG" \
  --query "[?customerId=='$WS_CUSTOMER_ID'].id | [0]" --output tsv)
echo "$WS_ID"
```

### 🔍 Knowledge Check

- [ ] Someone deleted a storage account last Tuesday. Which stream names them?
- [ ] Why can you not query a storage account's blob reads until you add a diagnostic setting?
- [ ] What does the workspace's *customer ID* identify, compared with its resource ID?

## 🧙‍♂️ Chapter 2: Scry with KQL

### ⚔️ Skills You'll Forge

- Writing KQL queries with filters, projections and summaries
- Routing a resource's logs to a workspace with a diagnostic setting

Wake the ERP with a few requests, then read its own console lines:

```bash
FQDN=$(az containerapp show --name erp --resource-group "$RG" \
  --query properties.configuration.ingress.fqdn --output tsv)
for i in 1 2 3 4 5; do curl -s -o /dev/null -w "%{http_code}\n" "https://$FQDN/healthz"; done

# Logs take a few minutes to arrive in the workspace.
az monitor log-analytics query --workspace "$WS_CUSTOMER_ID" --output table --analytics-query "
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == 'erp'
| where TimeGenerated > ago(1h)
| project TimeGenerated, RevisionName_s, Log_s
| order by TimeGenerated desc
| take 20"
```

The platform's own story (scheduling, image pulls, probe failures) lives in a second table. You will need it against the Hydra:

```kusto
ContainerAppSystemLogs_CL
| where ContainerAppName_s == 'erp'
| where TimeGenerated > ago(1h)
| project TimeGenerated, Reason_s, Log_s
| order by TimeGenerated desc
```

Now route the Vault's resource logs into the same workspace. Diagnostic settings attach to the **blob service**, not the account:

```bash
az monitor diagnostic-settings create --name vault-to-law \
  --resource "$SA_ID/blobServices/default" --workspace "$WS_ID" \
  --logs '[{"category":"StorageRead","enabled":true},{"category":"StorageWrite","enabled":true},{"category":"StorageDelete","enabled":true}]'
```

After you touch some blobs in the restore drill below, this query shows every operation, who made it, and how it was authorized:

```kusto
StorageBlobLogs
| where TimeGenerated > ago(1h)
| project TimeGenerated, OperationName, StatusText, AuthenticationType, RequesterObjectId, Uri
| order by TimeGenerated desc
```

`AuthenticationType` should read `OAuth` every time. Your Vault refuses shared keys, so any other value would be a mystery worth chasing.

### 🔍 Knowledge Check

- [ ] Write a KQL query that counts the ERP's log lines per revision in the last day (`summarize count() by RevisionName_s`).
- [ ] Where do diagnostic settings for a storage account's blobs attach?
- [ ] Why route every resource's logs to one central workspace in a real estate?

## 🧙‍♂️ Chapter 3: Sound the Sentinel's Horn

### ⚔️ Skills You'll Forge

- Creating an action group
- Creating a metric alert and an activity log alert
- Choosing alerts that someone will actually act on

An **action group** says *who* hears an alarm and *how* (email, SMS, webhook, a Logic App, a runbook). An **alert rule** says *when*. Keep them apart, so ten rules can share one on-call list:

```bash
AG_ID=$(az monitor action-group create --name ag-citadel-ops --resource-group "$RG" \
  --group-short-name citadelops --action email keeper "$ALERT_EMAIL" \
  --query id --output tsv)
```

Never guess a metric name. Ask the resource what it emits:

```bash
az monitor metrics list-definitions --resource "$APP_ID" \
  --query "[].{name:name.value, unit:unit}" --output table
```

Alert when the ERP's containers restart, which usually means a crash loop:

```bash
az monitor metrics alert create --name alert-erp-restarts --resource-group "$RG" \
  --scopes "$APP_ID" --condition "total RestartCount > 0" \
  --window-size 5m --evaluation-frequency 1m --severity 2 \
  --action "$AG_ID" --description "ERP containers are restarting"
```

And alert on a control-plane event: anyone granting a role inside this resource group:

```bash
# Without --scope the rule watches the whole subscription; scope it to this resource group
az monitor activity-log alert create --name alert-role-grants --resource-group "$RG" \
  --scope "$(az group show --name "$RG" --query id --output tsv)" \
  --condition category=Administrative and operationName=Microsoft.Authorization/roleAssignments/write \
  --action-group "$AG_ID" --description "A role was granted in the forge"
```

Test the horn on purpose. Grant a harmless role to yourself, then check your inbox within about five minutes:

```bash
ME=$(az ad signed-in-user show --query id --output tsv)
az role assignment create --assignee-object-id "$ME" --assignee-principal-type User \
  --role Reader --scope "$ACR_ID"
```

A horn that sounds every night is soon ignored. Alert on symptoms a person can act on, set a severity, and send the noisy rest to a dashboard instead.

### 🔍 Knowledge Check

- [ ] Why separate action groups from alert rules?
- [ ] Which kind of alert fires on "someone deleted a resource"?
- [ ] Name one alert you would *not* send to a phone at 3 a.m., and where it should go instead.

## 🧙‍♂️ Chapter 4: Benign Necromancy — Raise Deleted Records

### ⚔️ Skills You'll Forge

- Restoring block blobs to a point in time
- Measuring the RPO a restore actually achieved
- Choosing between Azure Backup, Site Recovery and soft delete

In Chapter III you turned on versioning, soft delete, change feed and a 7-day restore window. Now you find out whether they work. Write down the moment the records were good, then destroy them:

```bash
# 1. Two more invoices, then mark the last good moment
for n in 0002 0003; do
  echo "INV-$n | 2026-12-13 | Bearings | 950.00" > "INV-$n.txt"
  az storage blob upload --account-name "$SA" --container-name attachments \
    --name "invoices/INV-$n.txt" --file "INV-$n.txt" --auth-mode login --only-show-errors
done
sleep 30                                   # let the writes settle
GOOD_MOMENT=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "Last good moment: $GOOD_MOMENT"
sleep 60                                   # a clear gap before the disaster

# 2. Disaster: one invoice is overwritten, another is deleted
echo "CORRUPTED" > bad.txt
az storage blob upload --account-name "$SA" --container-name attachments \
  --name invoices/INV-0002.txt --file bad.txt --overwrite --auth-mode login --only-show-errors
az storage blob delete --account-name "$SA" --container-name attachments \
  --name invoices/INV-0003.txt --auth-mode login
az storage blob list --account-name "$SA" --container-name attachments \
  --auth-mode login --query "[].name" --output tsv
```

![Diagram of point-in-time restore: a storage account's containers change through n days of writes and deletes, then some or all of them are restored to their earlier state](/assets/images/quests/1011/sky-citadel-04-the-watchtower-trial/blob-pitr.png)

*How the rite works: after days of writes and deletes, some or all containers return to the state they held at the moment you choose. Image: Microsoft, from [Point-in-time restore for block blobs](https://learn.microsoft.com/azure/storage/blobs/point-in-time-restore-overview), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

Now cast the restore and time it:

```bash
START=$(date +%s)
# With no --blob-range, this rolls back EVERY container in the account to that moment.
# Fine here, where the account holds only the lab's invoices; in production, name the range.
az storage blob restore --account-name "$SA" --resource-group "$RG" \
  --time-to-restore "$GOOD_MOMENT"
echo "Restore took $(( $(date +%s) - START )) seconds"

az storage blob download --account-name "$SA" --container-name attachments \
  --name invoices/INV-0002.txt --file restored.txt --auth-mode login --only-show-errors
cat restored.txt   # expect the original invoice line, not CORRUPTED
```

Write down what you just measured. The **RPO** (how much data could be lost) is the gap between the disaster and your last good moment, and the **RTO** (how long recovery took) is the restore time plus the time to notice. Chapter VII turns those two numbers into a design discipline.

Different disasters need different rites:

| Tool | Protects | Typical use |
|---|---|---|
| **Soft delete and versioning** | Blobs, containers, file shares | Undo an accidental delete or overwrite |
| **Point-in-time restore** | Block blobs in a whole account or prefix | Roll a container back after a bad batch job |
| **Azure Backup** | VMs, disks, file shares, SQL and SAP HANA in VMs, PostgreSQL, blobs | Scheduled, policy-driven recovery points with retention |
| **Azure Site Recovery** | Whole VMs, replicated to another region | Fail a workload over to another region, RPO of seconds to minutes |

**Backup** keeps old copies so you can go back in time. **Site Recovery** keeps a live copy elsewhere so you can keep running. A ransomware question wants backup; a regional-outage question wants Site Recovery.

### 🏰 Deep Dungeon (optional): Back Up a VM

This costs a little more and takes longer, but AZ-104 asks about VM backup in detail. One warning first: **a Recovery Services vault with protected items will not delete**, and soft-deleted backup data lingers for 14 days. For a lab, turn soft delete off before you protect anything, and stop protection before you clean up.

```bash
az backup vault create --name rsv-citadel --resource-group "$RG" --location "$LOCATION"
az backup vault backup-properties set --name rsv-citadel --resource-group "$RG" \
  --soft-delete-feature-state Disable

az vm create --resource-group "$RG" --name vm-relic --image Ubuntu2204 --size Standard_B1s \
  --admin-username azureuser --generate-ssh-keys --public-ip-address "" --nsg "" \
  --tags cost-center=learning
az backup protection enable-for-vm --vault-name rsv-citadel --resource-group "$RG" \
  --vm vm-relic --policy-name DefaultPolicy
az backup protection backup-now --vault-name rsv-citadel --resource-group "$RG" \
  --container-name vm-relic --item-name vm-relic \
  --backup-management-type AzureIaasVM --retain-until 31-01-2027
az backup job list --vault-name rsv-citadel --resource-group "$RG" --output table

# Before cleanup: stop protection and delete the backup data
az backup protection disable --vault-name rsv-citadel --resource-group "$RG" \
  --container-name vm-relic --item-name vm-relic \
  --backup-management-type AzureIaasVM --delete-backup-data true --yes
```

### 🔍 Knowledge Check

- [ ] Your restore succeeded. What was its RPO, measured from the disaster?
- [ ] A finance VM must keep 30 daily and 12 monthly recovery points. Which tool, and what do you configure?
- [ ] A region goes dark. Which tool gets the VM running elsewhere?

## 🐍 The Boss Fight: The Misconfig Hydra

**Objective:** Your ERP and your Vault are broken in four places at once: an image, a secret, a port and a network rule, though you are not told which is which. Find each broken layer from evidence, fix it, and record the command that proved the cause.

Read the rules before you summon it:

- Run the summoning scroll **without reading it**. It is folded below so you can't see it by accident.
- After summoning, the ERP will not answer and you cannot upload invoices. That is all you know.
- For each head: write the **symptom**, the **command that revealed the cause**, the **fix**, and the **proof** that the fix worked.
- Fix one layer at a time. When a fix seems to change nothing, that is not failure: the next head is now in front.

<details markdown="1">
<summary>📜 The summoning scroll (run it, don't read it)</summary>

```bash
OLD_REV=$(az containerapp revision list --name erp --resource-group "$RG" \
  --query "[?properties.active].name | [0]" --output tsv)
az containerapp secret set --name erp --resource-group "$RG" \
  --secrets django-secret-key=django-insecure-oops --only-show-errors
az containerapp revision restart --name erp --resource-group "$RG" --revision "$OLD_REV" --only-show-errors
az containerapp ingress update --name erp --resource-group "$RG" --target-port 8080 --only-show-errors
# Last change to the app, so nothing else races this still-running update
az containerapp update --name erp --resource-group "$RG" \
  --image "$ACR.azurecr.io/djangoerp:v2" --revision-suffix hydra --no-wait --only-show-errors
az storage account update --name "$SA" --resource-group "$RG" --default-action Deny --only-show-errors
echo "🐍 The Hydra has risen."
```

</details>

Your scrying tools, in the order a Ranger would reach for them:

```bash
curl -s -o /dev/null -w "%{http_code}\n" "https://$FQDN/healthz"
az containerapp revision list --name erp --resource-group "$RG" \
  --query "[].{rev:name, active:properties.active, health:properties.healthState, state:properties.runningState}" --output table
az containerapp logs show --name erp --resource-group "$RG" --type system --tail 30
az containerapp logs show --name erp --resource-group "$RG" --type console --tail 30
az containerapp show --name erp --resource-group "$RG" --query properties.configuration.ingress
az acr repository show-tags --name "$ACR" --repository djangoerp --output table
az storage account show --name "$SA" --resource-group "$RG" --query networkRuleSet
```

Container Apps rolls revisions in its own order, so the heads may not show themselves in the order the scroll raised them. Record the order you actually met them in. The restart alert you set earlier on this page should sound during the fight. Did it?

<details markdown="1">
<summary>🩸 Hints, one per head (open only when stuck)</summary>

- **The Phantom Relic:** the system log says an image cannot be pulled. Does the tag the app asks for exist in your registry?
- **The Poisoned Well:** the console log shows Django refusing to start. Read the exception, then ask what the secret now holds.
- **The Sealed Gate:** the container runs, but nothing reaches it. Which port does gunicorn listen on, and which port is the ingress sending to?
- **The Closed Vault:** uploads fail with `AuthorizationFailure` although your role is unchanged. What decides whether a request may reach the account at all, before roles are checked?

</details>

<details markdown="1">
<summary>⚔️ The fixes (for checking your work afterward)</summary>

```bash
# Sealed Gate: point the ingress at the port the app listens on
az containerapp ingress update --name erp --resource-group "$RG" --target-port 8000
# Poisoned Well: a real secret again
az containerapp secret set --name erp --resource-group "$RG" \
  --secrets django-secret-key="$(python3 -c 'import secrets; print(secrets.token_urlsafe(50))')"
# Phantom Relic: the image that exists, in a fresh revision that also reads the new secret
az containerapp update --name erp --resource-group "$RG" \
  --image "$ACR.azurecr.io/djangoerp:v1" --revision-suffix slain
# Closed Vault: this lab never needed a storage firewall, so restore the default.
# Allowing your IP works from your own machine, but not from Cloud Shell in the account's
# region: Azure never matches same-region traffic against IP rules. In production, reach
# a locked account through a private endpoint (Chapter II) instead.
az storage account update --name "$SA" --resource-group "$RG" --default-action Allow
```

</details>

**Success Criteria:**

- [ ] `curl https://$FQDN/healthz` returns a healthy response from the `slain` revision
- [ ] A new invoice uploads with `--auth-mode login`
- [ ] `hydra-report.md` records all four heads: symptom, revealing command, fix and proof
- [ ] The report names the order in which the heads revealed themselves, and why that order

### 🧹 Cleanup: End of Act One

```bash
az group delete --name "$RG" --yes --no-wait
# If you ran the Deep Dungeon and the delete fails, stop VM protection first (see above).
```

## 🧙‍♂️ Chapter 5: Sit the AZ-104 Trial

### ⚔️ Skills You'll Forge

- Preparing for, booking and passing a Microsoft role-based exam

You have built, watched, restored and repaired an Azure estate with your own hands. That is the exam's real content. Now prepare for its format:

1. **Re-read the [AZ-104 study guide](https://learn.microsoft.com/certifications/resources/study-guides/az-104)** and tick every skill you have performed in Chapters I–IV. Whatever is left (App Service networking, VMSS autoscale, Azure Files identity, Network Watcher's other tools) gets a focused hour each, with Microsoft's [AZ-104 labs](https://github.com/MicrosoftLearning/AZ-104-MicrosoftAzureAdministrator).
2. **Take the free practice assessment** from the exam page (it launches from AI Skills Navigator). Its score report explains every answer. Retake until you are consistently well above the pass mark.
3. **Try the exam sandbox** so the question formats (case studies, drag-and-drop, hot areas, yes/no series you cannot revisit) surprise you on practice day, not exam day.
4. **Book it** through Pearson VUE, at a test center or online with a proctor. Online delivery needs a clean desk, a webcam and a system check beforehand.
5. **Know the rules.** The passing score is 700 of 1000. In associate and expert exams you can open Microsoft Learn in a side pane, but the clock keeps running, so it is a reference shelf, not a textbook. If you do not pass, the retake policy sets a waiting period before each new attempt; check it on Microsoft Learn.

### 🤖 Familiar Tip: A Better Mock Exam

Ask an AI familiar for **troubleshooting** scenarios rather than definitions: *"Give me an AZ-104 style scenario where a container app fails after a change. Show only the symptoms. I'll name the cause and the command that proves it."* That is the Hydra fight again, and it trains the skill that the scenario questions reward. Check every answer the familiar gives you against Microsoft Learn.

### 🔍 Knowledge Check

- [ ] Which AZ-104 skills in the study guide have you not yet performed with your own hands?
- [ ] Why is looking up answers on Microsoft Learn during the exam a poor plan?

## ⚔️ Exam Corner: AZ-104 Monitor and Maintain

<details markdown="1">
<summary>1. You must keep a VM's guest OS event logs for 2 years and query them centrally. What do you configure?</summary>

The **Azure Monitor Agent** on the VM, a **data collection rule** that sends the Windows event logs to a **Log Analytics workspace**, and the workspace's retention set to two years (or an archive tier beyond its interactive retention).
</details>

<details markdown="1">
<summary>2. An alert must email the on-call team and call a webhook that opens a ticket. How many action groups and alert rules?</summary>

One action group holding both the email and the webhook receivers, referenced by as many alert rules as need it.
</details>

<details markdown="1">
<summary>3. A VM must be recoverable to any of the last 30 days, and the company must survive a regional outage with under 15 minutes of data loss. Which services?</summary>

**Azure Backup** for the 30 days of recovery points, and **Azure Site Recovery** for regional failover with a low RPO. They solve different problems and are often used together.
</details>

## 🔍 Quest Network

```mermaid
graph LR
    C3[⚒️ III · Forge and Vault] --> C4[🗼 IV · Watchtower Trial]
    MF[Monitoring Fundamentals] -.-> C4
    C4 --> H([🐍 Misconfig Hydra])
    H --> C5[🗺️ V · Landing Ground]
```

## 🏆 Quest Rewards & Achievements

- 🐍 **Hydra Slayer** — cleared a four-layer break-fix gauntlet with evidence for every fix
- 🛡️ **Paladin of the Heavens** — passed AZ-104, Microsoft Certified: Azure Administrator Associate
- ⚡ **Skills unlocked:** metrics, logs and the activity log, KQL, diagnostic settings, action groups and alert rules, point-in-time restore, Azure Backup and Site Recovery, layered troubleshooting
- 🧾 **Portfolio:** `hydra-report.md`, your KQL queries, and the RPO and RTO of your restore

## 🗺️ Next Steps in Your Journey

- 🗺️ **Act Two begins:** [The Landing Ground: Design Azure Landing Zones and Identity](/quests/1100/sky-citadel-05-the-landing-ground/)
- 🏰 **Campaign hub:** [The Sky Citadel](/quests/codex/sky-citadel/)
- 📯 **Go deeper on alerting:** [Alerting Systems](/quests/1010/alerting-systems/)

## 📚 Resources

- [Azure Monitor overview](https://learn.microsoft.com/azure/azure-monitor/overview) — the data platform and its streams
- [KQL overview](https://learn.microsoft.com/kusto/query/) — the query language for Log Analytics
- [Monitor logs in Azure Container Apps](https://learn.microsoft.com/azure/container-apps/log-monitoring) — the console and system log tables
- [Point-in-time restore for block blobs](https://learn.microsoft.com/azure/storage/blobs/point-in-time-restore-overview) — prerequisites and limits
- [Azure Backup overview](https://learn.microsoft.com/azure/backup/backup-overview) — what it protects and how vaults work
- [Azure Site Recovery overview](https://learn.microsoft.com/azure/site-recovery/site-recovery-overview) — replication and failover
- [Exam duration and exam experience](https://learn.microsoft.com/credentials/support/exam-duration-exam-experience) — question types and Microsoft Learn access during exams

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Sky Citadel — Azure Solutions Architect Expert]] **Level hub:** [[Level 1011 - Feature Development]] **Previous:** [[The Forge and the Vault: Azure Compute, Containers and Storage]] **Next:** [[The Landing Ground: Design Azure Landing Zones and Identity]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Forge and the Vault: Azure Compute, Containers and Storage]] · [[Monitoring Fundamentals: Metrics, Logs, and Traces]] **Unlocks:** [[The Landing Ground: Design Azure Landing Zones and Identity]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
