---
title: 'The Forge and the Vault: Azure Compute and Storage'
description: 'Pick the right Azure compute, run DjangoERP on Container Apps with a managed identity, and raise a zone-redundant storage vault with no shared keys'
excerpt: 'Chapter III of The Sky Citadel: DjangoERP on Container Apps, and a storage vault with no shared keys.'
date: '2026-12-13T00:00:00.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '1010'
difficulty: 🔴 Hard
estimated_time: 10-12 hours
primary_technology: azure
quest_type: main_quest
quest_series: The Sky Citadel
quest_line: The Sky Citadel
quest_arc: The Administrator's Oath
skill_focus: cloud
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/1010/sky-citadel-03-the-forge-and-the-vault/
fmContentType: quest
layout: quest
draft: false
comments: true
mermaid: true
categories:
- Quests
- Cloud
- Azure
- Containers
- Storage
tags:
- '1010'
- azure
- az-104
- container-apps
- azure-storage
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - '1010'
  - azure-container-apps
  - azure-storage
  - az-104
  secondary:
  - azure-container-registry
  - managed-identity
  - blob-lifecycle
  - storage-redundancy
  - djangoerp
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Has completed Chapter II of The Sky Citadel
  - Can read a Dockerfile
  system_requirements:
  - An Azure subscription where you hold the Owner role
  - The Azure CLI, or Azure Cloud Shell
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/1001/sky-citadel-02-the-walled-roads/
  - /quests/0100/docker-compose-orchestration/
  unlocks_quests:
  - /quests/1011/sky-citadel-04-the-watchtower-trial/
rewards:
  badges:
  - ⚒️ Forge and Vault Keeper — ran DjangoERP from a registry with no passwords and guarded its files without shared keys
  skills_unlocked:
  - 🧭 Choosing between VMs, App Service, Functions, Container Apps and AKS
  - 📦 Azure Container Registry and cloud builds
  - 🔑 Managed identities for registry pulls and data access
  - 🗄️ Storage redundancy, access tiers, lifecycle and data protection
  progression_points: 120
validation_criteria:
  completion_requirements:
  - DjangoERP answers on its Container Apps URL at /healthz and /version
  - A storage account with shared key access disabled, versioning on and a lifecycle policy applied
  skill_demonstrations:
  - Can pull an image with a managed identity instead of registry passwords
  - Can upload a blob with Entra authorization only
  knowledge_checks:
  - Picks a compute service from a stated requirement
  - Explains why the Archive tier is not available on a ZRS account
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
*Every citadel has two halls that never sleep. In the Forge, raw code is hammered into images and set to work. In the Vault, the realm's records are kept: invoices, contracts, the scanned receipts that auditors will ask for in seven years. Apprentices treat these halls as storerooms. Masters know each one is a choice: which anvil for which metal, which lock for which record, and which records can move to the cold cellar after ninety days.*

*This is Chapter III of [The Sky Citadel](/quests/codex/sky-citadel/), covering compute (20–25%) and storage (15–20%) of AZ-104. You will run a real ERP, [DjangoERP](https://github.com/bamr87/djangoerp), the open source Django and PostgreSQL system that the capstone grows into. Chapter III sits at Level 1010; the campaign uses the level for progression, so the topic differs from that level hub's automation theme.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Choose an anvil** — pick between VMs, scale sets, App Service, Functions, Container Instances, Container Apps and AKS from a requirement
- [ ] **Forge in the cloud** — build DjangoERP's production image with Azure Container Registry, with no Docker on your machine
- [ ] **Summon without passwords** — run it on Container Apps, pulling from the registry with a managed identity
- [ ] **Raise the Vault** — a zone-redundant storage account that refuses shared keys and public access
- [ ] **Protect the records** — versioning, soft delete, point-in-time restore and a seven-year lifecycle rule
- [ ] **Grant the narrowest key** — give the ERP's identity access to one container, not the whole account

## 🗺️ Quest Prerequisites

- **[Chapter II: The Walled Roads](/quests/1001/sky-citadel-02-the-walled-roads/)** — networking vocabulary for the compute choices
- **Containers** — you can read a Dockerfile; [Docker Compose Orchestration](/quests/0100/docker-compose-orchestration/) is a good refresher
- **About USD 5 of lab spend** — a Basic registry, a scale-to-zero container app and a few blobs. **Keep this resource group** for Chapter IV, which watches and restores it.

## 🌍 Choose Your Adventure Platform

*You need the Azure CLI. The Container Apps commands install their extension the first time you run them.*

### 🍎 macOS

```bash
brew upgrade azure-cli
az extension add --name containerapp --upgrade
```

### 🪟 Windows

```powershell
winget upgrade --exact --id Microsoft.AzureCLI
az extension add --name containerapp --upgrade
# Run the Bash lab steps in WSL or Cloud Shell
```

### 🐧 Linux

```bash
az upgrade --yes
az extension add --name containerapp --upgrade
```

### ☁️ Cloud

In [Azure Cloud Shell](https://shell.azure.com) run `az extension add --name containerapp --upgrade` and you are ready.

Register the resource providers this chapter uses (a one-time step per subscription):

```bash
az provider register --namespace Microsoft.App --wait
az provider register --namespace Microsoft.OperationalInsights --wait
az provider register --namespace Microsoft.ContainerRegistry --wait
```

## 🧙‍♂️ Chapter 1: Choose the Right Anvil

### ⚔️ Skills You'll Forge

- Mapping a workload's needs to an Azure compute service
- Knowing which availability option buys which VM SLA

The exam rarely asks *how* to create a VM. It asks *which* compute fits, and the answer comes from the workload's constraints:

| Azure service | Ideal use | You manage |
|---|---|---|
| **Virtual Machines** | Lift-and-shift relics, custom OS configuration, full admin access | OS, patching, runtime, app |
| **VM Scale Sets** | Many identical VMs that scale out and in | The image and the app |
| **App Service** | Web apps and APIs from code or a container | The app and its settings |
| **Container Instances** | One container, short-lived, no orchestration | The container |
| **Container Apps** | Containerized services, jobs and microservices with autoscaling, including to zero | The containers and scale rules |
| **AKS** | Full Kubernetes when you need its API, operators or fine control | Workloads, upgrades, node pools |
| **Azure Functions** | Event-driven code that runs in response to triggers | The functions |
| **Azure Batch** | Large parallel or HPC jobs | The job definitions |

```mermaid
flowchart TD
    A{Needs full OS control,<br/>or a relic that cannot change?} -->|Yes| VM[Virtual Machines<br/>or VM Scale Sets]
    A -->|No| B{Short, event-driven code?}
    B -->|Yes| F[Azure Functions]
    B -->|No| C{Shipped as a container?}
    C -->|No| AS[App Service]
    C -->|Yes| D{Do you need the<br/>Kubernetes API itself?}
    D -->|Yes| AKS[AKS]
    D -->|No| E{Long-running service,<br/>or one short task?}
    E -->|Service or microservices| ACA[Container Apps]
    E -->|One short task| ACI[Container Instances]
```

For VMs, availability is bought by placement, and the SLA changes with it:

| VM placement | Protects against | Published VM SLA |
|---|---|---|
| Single VM, premium or ultra disks | Nothing beyond the host's own redundancy | 99.9% |
| Two or more VMs in an availability set | A rack or host failure, planned maintenance | 99.95% |
| Two or more VMs across availability zones | A whole datacenter failure in the region | 99.99% |

A Django ERP with a container image, a database and background workers needs none of the Kubernetes API. That makes **Container Apps** the strong candidate, and it is what you will run next.

![Example Azure Container Apps scenarios: public API endpoints splitting traffic between revisions, background processing, event-driven processing from a queue, and microservices, each with the criteria it scales on](/assets/images/quests/1010/sky-citadel-03-the-forge-and-the-vault/container-apps-scenarios.png)

*What Container Apps is built for: APIs, background jobs, event-driven work and microservices, each scaled by its own trigger. An ERP web app is the first; its Celery worker, reading jobs from a queue, is the third. Image: Microsoft, from [Azure Container Apps overview](https://learn.microsoft.com/azure/container-apps/overview), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

### 🔍 Knowledge Check

- [ ] A vendor's MES software needs a specific Windows build and local admin rights. Which compute?
- [ ] A team wants to run a containerized API that scales to zero at night, without operating Kubernetes. Which compute?
- [ ] Why does an availability set not protect you from a full zone outage?

## 🧙‍♂️ Chapter 2: Forge DjangoERP in the Cloud

### ⚔️ Skills You'll Forge

- Creating a container registry
- Building an image from a Git repository with ACR Tasks

```bash
LOCATION=centralus
RG=rg-citadel-forge
ACR="acrcitadel$RANDOM"          # registry names: 5-50 letters and digits, globally unique
echo "FORGE_RG=$RG" >> ~/citadel.env    # Chapter IV reads these names back
echo "ACR=$ACR" >> ~/citadel.env

az group create --name "$RG" --location "$LOCATION" --tags cost-center=learning env=lab
az acr create --name "$ACR" --resource-group "$RG" --sku Basic --tags cost-center=learning
```

DjangoERP's `Dockerfile` has a `prod` stage that runs gunicorn behind WhiteNoise. ACR Tasks can build it straight from GitHub, so the build runs in Azure, not on your laptop:

```bash
az acr build --registry "$ACR" --image djangoerp:v1 --target prod \
  https://github.com/bamr87/djangoerp.git

az acr repository show-tags --name "$ACR" --repository djangoerp --output table
```

Some free-credit subscriptions cannot run ACR Tasks. If the build is refused, build on your machine with Docker and push instead:

```bash
az acr login --name "$ACR"
docker build --target prod -t "$ACR.azurecr.io/djangoerp:v1" https://github.com/bamr87/djangoerp.git
docker push "$ACR.azurecr.io/djangoerp:v1"
```

### 🔍 Knowledge Check

- [ ] Why build from a Git URL instead of your working copy, for a reproducible image?
- [ ] Why should the registry's admin user stay disabled?

## 🧙‍♂️ Chapter 3: Summon It Without Passwords

### ⚔️ Skills You'll Forge

- Creating a Container Apps environment and app
- Pulling images with a system-assigned managed identity
- Passing configuration as secrets and environment variables

A **Container Apps environment** is the shared boundary (network and logging) that apps run in. Creating one also creates a Log Analytics workspace for its logs, which Chapter IV reads.

```bash
az containerapp env create --name cae-citadel --resource-group "$RG" \
  --location "$LOCATION" --tags cost-center=learning

DJANGO_SECRET=$(python3 -c "import secrets; print(secrets.token_urlsafe(50))")

FQDN=$(az containerapp create --name erp --resource-group "$RG" \
  --environment cae-citadel \
  --image "$ACR.azurecr.io/djangoerp:v1" \
  --registry-server "$ACR.azurecr.io" --registry-identity system \
  --target-port 8000 --ingress external \
  --min-replicas 0 --max-replicas 1 --cpu 0.5 --memory 1.0Gi \
  --secrets django-secret-key="$DJANGO_SECRET" \
  --env-vars SECRET_KEY=secretref:django-secret-key \
             ALLOWED_HOSTS=.azurecontainerapps.io \
             SECURE_SSL_REDIRECT=False \
             CELERY_TASK_ALWAYS_EAGER=True \
  --tags cost-center=learning \
  --query properties.configuration.ingress.fqdn --output tsv)
echo "https://$FQDN"
```

Every setting carries a lesson:

- **`--registry-identity system`** gives the app a managed identity and grants it `AcrPull` on the registry. No registry password exists anywhere. If the first revision fails to pull, the role assignment had not propagated yet; wait a minute and run `az containerapp update --name erp --resource-group "$RG" --revision-suffix retry1`.
- **`secretref:`** keeps the Django key out of the app's plain environment listing. Chapter V moves it into Key Vault.
- **`SECURE_SSL_REDIRECT=False`** because the Container Apps ingress terminates TLS and already redirects HTTP to HTTPS. Django sees plain HTTP from the proxy, so if Django also redirects you get a redirect loop.
- **`--max-replicas 1`** because this lab's ERP keeps SQLite inside the container. That is fine for a smoke test and wrong for production: state inside a container dies with it, and two replicas would hold two different ledgers. Chapter VI gives it a real database.
- **`--min-replicas 0`** scales to zero when idle, so the first request after a pause waits for a cold start and a migration.

Prove it answers:

```bash
curl -s "https://$FQDN/healthz"; echo
curl -s "https://$FQDN/version"; echo
az containerapp revision list --name erp --resource-group "$RG" \
  --query "[].{revision:name, active:properties.active, health:properties.healthState}" --output table
```

### 🔍 Knowledge Check

- [ ] What would you have to store, rotate and protect if you had used the registry's admin password instead?
- [ ] Why is `--max-replicas 1` a deliberate limitation here rather than a production setting?
- [ ] Who terminates TLS in this design, and what does that mean for the app's own redirect settings?

## 🧙‍♂️ Chapter 4: Raise the Vault

### ⚔️ Skills You'll Forge

- Choosing redundancy and access tiers
- Disabling shared keys and public blob access
- Turning on versioning, soft delete, change feed and point-in-time restore
- Applying a lifecycle policy

An ERP produces files that must outlive the app: invoice PDFs, scanned receipts, exports for auditors. Choose the vault's redundancy first, because it changes what else you can do:

| Redundancy | Copies | Survives | Durability per year |
|---|---|---|---|
| **LRS** | 3 in one datacenter | A disk or rack failure | 11 nines |
| **ZRS** | 3 across zones in one region | A datacenter failure | 12 nines |
| **GRS / RA-GRS** | LRS here, plus LRS in the paired region | A regional disaster (RA adds read access to the copy) | 16 nines |
| **GZRS / RA-GZRS** | ZRS here, plus LRS in the paired region | A zone failure and a regional disaster | 16 nines |

And then the tier, per blob:

| Access tier | For | Minimum stay before early-deletion charge |
|---|---|---|
| **Hot** | Frequently read | none |
| **Cool** | Read rarely, needed fast | 30 days |
| **Cold** | Read very rarely, needed fast | 90 days |
| **Archive** | Kept for compliance, offline; rehydration takes hours | 180 days |

There is a trade-off hiding in those tables: **the Archive tier is not available on ZRS or GZRS accounts.** You can have zone resilience or the cheapest tier in one account, not both. Architects write that kind of choice down.

Create the Vault. It refuses shared keys, so every request must be authorized by Entra ID:

```bash
SA="stvault$RANDOM"
echo "SA=$SA" >> ~/citadel.env
az storage account create --name "$SA" --resource-group "$RG" --location "$LOCATION" \
  --sku Standard_ZRS --kind StorageV2 --min-tls-version TLS1_2 \
  --allow-blob-public-access false --allow-shared-key-access false \
  --tags cost-center=learning
SA_ID=$(az storage account show --name "$SA" --resource-group "$RG" --query id --output tsv)

# Data protection: versions, soft delete, change feed and point-in-time restore
az storage account blob-service-properties update --account-name "$SA" --resource-group "$RG" \
  --enable-versioning true \
  --enable-delete-retention true --delete-retention-days 14 \
  --enable-container-delete-retention true --container-days 14 \
  --enable-change-feed true \
  --enable-restore-policy true --restore-days 7
```

Grant yourself a **data-plane** role. Owner manages the account but cannot read blobs with Entra auth; data access is a separate set of roles:

```bash
ME=$(az ad signed-in-user show --query id --output tsv)
az role assignment create --assignee-object-id "$ME" --assignee-principal-type User \
  --role "Storage Blob Data Contributor" --scope "$SA_ID"
# Role assignments can take a few minutes to apply. If the next step says
# "not authorized", wait and retry.

az storage container create --account-name "$SA" --name attachments --auth-mode login
echo "INV-0001 | 2026-12-13 | Steel coil, 2 t | 4,200.00" > INV-0001.txt
az storage blob upload --account-name "$SA" --container-name attachments \
  --name invoices/INV-0001.txt --file INV-0001.txt --auth-mode login
```

Now teach the Vault to age its records. Save this as `lifecycle.json`: attachments cool after 30 days, go cold after 90, are deleted after seven years (a common retention period for accounting records; check yours), and old versions are pruned after 90 days:

```json
{
  "rules": [
    {
      "enabled": true,
      "name": "age-out-attachments",
      "type": "Lifecycle",
      "definition": {
        "filters": {
          "blobTypes": ["blockBlob"],
          "prefixMatch": ["attachments/"]
        },
        "actions": {
          "baseBlob": {
            "tierToCool": { "daysAfterModificationGreaterThan": 30 },
            "tierToCold": { "daysAfterModificationGreaterThan": 90 },
            "delete": { "daysAfterModificationGreaterThan": 2555 }
          },
          "version": {
            "delete": { "daysAfterCreationGreaterThan": 90 }
          }
        }
      }
    }
  ]
}
```

```bash
az storage account management-policy create --account-name "$SA" --resource-group "$RG" \
  --policy @lifecycle.json
```

Finally, give the ERP's own identity access to **one container**, not the whole account. Scope is a string, and it can point below the account:

```bash
ERP_PRINCIPAL=$(az containerapp show --name erp --resource-group "$RG" \
  --query identity.principalId --output tsv)
az role assignment create --assignee-object-id "$ERP_PRINCIPAL" \
  --assignee-principal-type ServicePrincipal \
  --role "Storage Blob Data Contributor" \
  --scope "$SA_ID/blobServices/default/containers/attachments"
```

Two more vault rooms complete the AZ-104 storage map. **Azure Files** offers SMB and NFS shares, for the relic that still saves exports to a network drive, and **Azure File Sync** caches those shares on an on-premises file server. **AzCopy** and **Storage Explorer** move bulk data. Know when each fits.

### 🔍 Knowledge Check

- [ ] Your auditors need invoice scans kept seven years at the lowest cost, and zone resilience is not required. Which redundancy and tier?
- [ ] Why can an Owner of the subscription not read a blob with `--auth-mode login` until they get a data role?
- [ ] What three features must be on before point-in-time restore works?

## 🎮 Implementation Challenge: The Forge Ledger

**Objective:** Prove the ERP runs without a single stored password, and the Vault guards its records without shared keys.

Add `compute-storage-report.md` to your capstone repository with:

```markdown
# Forge and Vault report

## Forge
- Image: <registry>.azurecr.io/djangoerp:v1 (built by ACR Tasks or pushed by Docker)
- /healthz response: <paste>
- /version response: <paste>
- How the app authenticates to the registry: <one sentence>

## Vault
- Redundancy and why: <one sentence, including the Archive trade-off>
- Shared key access: disabled (paste the allowSharedKeyAccess value from az storage account show)
- Data protection: versioning, soft delete (14 days), change feed, restore window (7 days)
- Lifecycle rule: <summarize lifecycle.json>
- ERP identity scope: <paste the scope string>

## Compute decision
- Why Container Apps and not App Service, AKS or a VM for this ERP: <one paragraph>
```

**Success Criteria:**

- [ ] `curl https://<fqdn>/healthz` returns a healthy response
- [ ] `az storage account show --name "$SA" --query allowSharedKeyAccess` prints `false`
- [ ] `az storage account management-policy show --account-name "$SA" --resource-group "$RG"` returns your rule
- [ ] The report names the compute choice and its rejected alternatives
- [ ] **The resource group still exists**, because Chapter IV watches and restores it

### 🧹 Cleanup (only if you are pausing for weeks)

Chapter IV continues in this resource group and deletes it at the end. If you are stopping for a long time, delete it now and rerun this page's labs (forging, summoning and the Vault) when you return:

```bash
az group delete --name "$RG" --yes --no-wait
```

## ⚔️ Exam Corner: AZ-104 Compute and Storage

<details markdown="1">
<summary>1. A web app needs a staging copy that you can swap into production with no downtime. What is the smallest App Service change that allows it?</summary>

Use a **deployment slot**, which needs the Standard tier or higher. Deploy to the staging slot, warm it up, then swap.
</details>

<details markdown="1">
<summary>2. Users must read blobs from the secondary region during a regional outage without waiting for a failover. Which redundancy?</summary>

**RA-GRS** or **RA-GZRS**. The plain GRS and GZRS options keep the secondary copy unreadable until a failover.
</details>

<details markdown="1">
<summary>3. A partner needs to upload files to one container for 24 hours. Least privilege, with no account keys?</summary>

A **user delegation SAS**, signed with Entra credentials, scoped to that container with write and create permissions only, expiring in 24 hours.
</details>

## 🔍 Quest Network

```mermaid
graph LR
    C2[🏹 II · Walled Roads] --> C3[⚒️ III · Forge and Vault]
    DC[Docker Compose Orchestration] -.-> C3
    C3 --> C4[🗼 IV · Watchtower Trial]
```

## 🏆 Quest Rewards & Achievements

- ⚒️ **Forge and Vault Keeper** — ran DjangoERP from a registry with no passwords and guarded its files without shared keys
- ⚡ **Skills unlocked:** compute selection, VM availability options, ACR and ACR Tasks, Container Apps, managed identities, storage redundancy and tiers, data protection, lifecycle management, data-plane RBAC
- 🧾 **Portfolio:** `compute-storage-report.md` and `lifecycle.json`

## 🗺️ Next Steps in Your Journey

- 🗼 **Next chapter:** [The Watchtower Trial: Monitor, Recover and Pass AZ-104](/quests/1011/sky-citadel-04-the-watchtower-trial/)
- 🏰 **Campaign hub:** [The Sky Citadel](/quests/codex/sky-citadel/)
- 🐳 **Go deeper on containers:** [Kubernetes Fundamentals](/quests/1001/kubernetes-fundamentals/), for when you do need the Kubernetes API

## 📚 Resources

- [Choose an Azure compute service](https://learn.microsoft.com/azure/architecture/guide/technology-choices/compute-decision-tree) — Microsoft's own decision tree
- [Azure Container Apps overview](https://learn.microsoft.com/azure/container-apps/overview) — environments, revisions and scaling
- [Managed identity image pulls in Container Apps](https://learn.microsoft.com/azure/container-apps/managed-identity-image-pull) — the registry identity option used here
- [Azure Storage redundancy](https://learn.microsoft.com/azure/storage/common/storage-redundancy) — every option and what it survives
- [Access tiers for blob data](https://learn.microsoft.com/azure/storage/blobs/access-tiers-overview) — tiers, minimum durations and the Archive limits
- [Lifecycle management policies](https://learn.microsoft.com/azure/storage/blobs/lifecycle-management-overview) — rule structure and actions
- [DjangoERP](https://github.com/bamr87/djangoerp) — the reference workload, with its Dockerfile and health probes

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Sky Citadel — Azure Solutions Architect Expert]] **Level hub:** [[Level 1010 - Automation & Testing]] **Previous:** [[The Walled Roads: Azure Virtual Networking]] **Next:** [[The Watchtower Trial: Monitor, Recover and Pass AZ-104]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Walled Roads: Azure Virtual Networking]] · [[Docker Compose Orchestration: Multi-Container Apps]] **Unlocks:** [[The Watchtower Trial: Monitor, Recover and Pass AZ-104]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
