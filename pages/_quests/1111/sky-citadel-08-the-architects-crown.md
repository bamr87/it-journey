---
title: "The Architect's Crown: ERP Capstone and the AZ-305 Trial"
description: 'Design, build and defend a manufacturing ERP on Azure with Bicep, a live cost model and decision records, then face the design review and AZ-305'
excerpt: "Chapter VIII of The Sky Citadel: an ERP reference architecture, defended in writing, and the AZ-305 exam."
date: '2026-12-13T00:00:00.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '1111'
difficulty: ⚔️ Epic
estimated_time: 20-25 hours
primary_technology: azure
quest_type: main_quest
quest_series: The Sky Citadel
quest_line: The Sky Citadel
quest_arc: The Architect's Ascent
skill_focus: cloud
learning_style: project-based
author: IT-Journey Team
permalink: /quests/1111/sky-citadel-08-the-architects-crown/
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
- az-305
- erp-architecture
- capstone
- main_quest
- project-based
- gamified-learning
keywords:
  primary:
  - '1111'
  - azure-solutions-architect-expert
  - az-305
  - erp-architecture
  secondary:
  - reference-architecture
  - architecture-decision-records
  - azure-retail-prices-api
  - service-bus
  - azure-migrate
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Has completed Chapters I to VII of The Sky Citadel
  - Has written at least two decision records in the capstone repository
  system_requirements:
  - An Azure subscription for an optional short-lived deployment
  - The Azure CLI with Bicep, Python 3 and Git, or Azure Cloud Shell
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/1110/sky-citadel-07-the-unbroken-realm/
  - /quests/1111/architecture-reviews/
  unlocks_quests: []
rewards:
  badges:
  - 🏰 Sky Citadel Architect — designed, built and defended an ERP reference architecture on Azure
  - 🗿 Colossus Breaker — cut a gilded design down to what the requirements force
  - 👑 Microsoft Certified Azure Solutions Architect Expert — passed AZ-305 with AZ-104
  skills_unlocked:
  - 🏛️ End-to-end solution architecture on Azure
  - 📨 Messaging and integration design
  - 💵 Cost models from live list prices
  - 🗣️ Defending designs against requirements in writing
  progression_points: 250
validation_criteria:
  completion_requirements:
  - A public capstone repository with designs, Bicep, decision records, cost model and drill evidence
  - erp-app.bicep compiles, and a what-if or deployment against your subscription is recorded
  - A Colossus-breaking table for the Ironvale case study
  skill_demonstrations:
  - Can trace every component of a design to the requirement that forces it
  - Can produce a monthly cost estimate with its sources
  knowledge_checks:
  - Chooses between Service Bus, Event Grid and Event Hubs
  - Explains what the certification does not teach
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
*The crown is not given for knowing the most services. It is given for knowing which ones to leave out. You have chartered a realm, laid its roads, forged and vaulted, watched and restored, cleared a landing ground, chosen the ledger's home and priced its resilience. Now you put it all into one citadel: a manufacturing ERP on Azure, joined to a plant that is not moving to the cloud this year. Then you defend it, line by line, against the most dangerous creature in architecture: the beautiful design that nobody needed.*

*This is the final chapter of [The Sky Citadel](/quests/codex/sky-citadel/). It covers the largest AZ-305 domain, *Design infrastructure solutions* (30–35%), and ends with the exam and the road beyond it. It sits at Level 1111, the realm's leadership level, because defending a design to the people who must pay for it and run it is a leadership skill.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Close the infrastructure domain** — application architecture, messaging, API and migration choices
- [ ] **Draw the citadel** — a manufacturing ERP reference architecture joined to an on-premises plant
- [ ] **Build its heart in Bicep** — DjangoERP's web and worker with one identity, Key Vault references and no stored passwords
- [ ] **Price it from live data** — a monthly cost model from Azure's public Retail Prices API
- [ ] **Write the Lore** — decision records for every choice that would be expensive to reverse
- [ ] **Break the Gilded Colossus** — cut an over-built design down to what the requirements force
- [ ] **Take the crown** — sit AZ-305, and plan the road past it

## 🗺️ Quest Prerequisites

- **[Chapter VII: The Unbroken Realm](/quests/1110/sky-citadel-07-the-unbroken-realm/)** — your DR document and the rest of the capstone repository so far
- **[Architecture Reviews](/quests/1111/architecture-reviews/)** — running a review and facilitating trade-offs
- **Your capstone repository** — `azure-enterprise-architecture`, with the reports and ADRs from Chapters I–VII

## 🌍 Choose Your Adventure Platform

*Bicep and Python again. The cost model needs internet access but no Azure sign-in.*

### 🍎 macOS

```bash
az bicep upgrade && python3 --version
```

### 🪟 Windows

```powershell
az bicep upgrade
py --version   # the cost model runs on Windows Python too
```

### 🐧 Linux

```bash
az bicep upgrade && python3 --version
```

### ☁️ Cloud

[Azure Cloud Shell](https://shell.azure.com) has Bicep and Python. Clone your capstone repository into it with `git clone`.

## 🧙‍♂️ Chapter 1: The Rest of the Infrastructure Domain

### ⚔️ Skills You'll Forge

- Choosing a messaging service from the shape of the traffic
- Choosing a migration path for each workload

You chose compute in Chapter III, networking in Chapter II and data in Chapter VI. The infrastructure domain adds how the parts talk and how old systems move. Messaging is the exam's favorite three-way trap:

| Service | Shape | Pick it for |
|---|---|---|
| **Service Bus** | Queues and topics; ordering with sessions, transactions, dead-lettering | Business messages that must not be lost: orders, production completions, invoices |
| **Event Grid** | Push-based event routing, "something happened" | Reacting to state changes: a blob arrived, a resource was created |
| **Event Hubs** | Partitioned streaming log, high throughput, replay | Telemetry and machine data at scale |
| **Storage queues** | Simple, cheap queue | Basic buffering when Service Bus features are not needed |

![Diagram of Service Bus message sessions: an interleaved queue of messages tagged with session IDs 1 to 4 is split by session, and each session's messages are received in order by its own receiver](/assets/images/quests/1111/sky-citadel-08-the-architects-crown/service-bus-sessions.png)

*Sessions keep each work order's messages in order: every message with the same session ID goes to one receiver, first in, first out. Image: Microsoft, from [Azure Service Bus Enable FIFO with Sessions](https://learn.microsoft.com/azure/service-bus-messaging/message-sessions), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

**API Management** puts one governed front door in front of many APIs (keys, quotas, versioning, a developer portal). **Azure Managed Redis**, the successor to Azure Cache for Redis, holds caches, sessions and the Celery broker.

Moving existing systems is its own decision. The Cloud Adoption Framework names the options:

| Option | Means | Example |
|---|---|---|
| **Retire** | Turn it off | A report nobody has opened in two years |
| **Rehost** | Lift and shift to VMs | The plant's MES server, unchanged |
| **Replatform** | Small changes for a managed service | SQL Server to Azure SQL Managed Instance |
| **Refactor or rearchitect** | Change code or structure for the cloud | The ERP into containers and a managed database |
| **Rebuild or replace** | Write anew, or buy SaaS | Expense reports to a SaaS product |

**Azure Migrate** discovers and assesses servers and moves them; **Azure Database Migration Service** moves databases. For a relic that cannot be cut over in one night, the strangler fig pattern from [The Relic Raisers](/quests/codex/relic-raisers/) grows the new system around the old one, one route at a time.

### 🔍 Knowledge Check

- [ ] The plant sends a "work order completed" message every few minutes. Losing one would misstate inventory. Which messaging service?
- [ ] Ten thousand sensors report temperature every second. Which one?
- [ ] An ERP on SQL Server uses SQL Agent jobs and cannot be rewritten this year. Which migration option and target?

## 🧙‍♂️ Chapter 2: Draw the Citadel

### ⚔️ Skills You'll Forge

- Composing a full reference architecture from the campaign's parts
- Marking what is conceptual and what is proven

This is the capstone design: DjangoERP on Azure, joined to a manufacturing plant that keeps its MES and an older ERP on-premises.

```mermaid
flowchart LR
    subgraph OnPrem[🏭 Plant, on-premises]
        MES[MES]
        OLD[Legacy ERP relic]
        DNSO[On-prem DNS]
    end
    subgraph Hub[Hub VNet · connectivity subscription]
        VPN[VPN Gateway]
        FW[Azure Firewall]
        RES[DNS Private Resolver]
        BAS[Bastion]
    end
    subgraph Spoke[ERP spoke · application landing zone]
        subgraph CAE[Container Apps environment, internal]
            WEB[erp-web]
            WRK[erp-worker · Celery]
        end
        PG[(PostgreSQL<br/>zone-redundant HA)]
        RED[(Managed Redis)]
        SB[[Service Bus]]
        KV[(Key Vault)]
        ST[(Blob storage<br/>invoices, 7 years)]
    end
    USERS[👥 Users] --> FD[Front Door + WAF]
    FD -- Private Link --> WEB
    OnPrem -- site-to-site VPN --- VPN
    VPN --- FW --- Spoke
    MES -- completions --> SB --> WRK
    WEB --> PG
    WRK --> PG
    WRK --> RED
    WEB -. secrets by identity .-> KV
    WEB --> ST
    DNSO -. forwards privatelink zones .-> RES
    CAE -. logs .-> LAW[(Log Analytics<br/>management subscription)]
```

*This is a conceptual capstone design, not a production-validated network topology. The parts you deployed in Chapters II–VII are proven; their composition here still needs detailed configuration and testing.*

Every arrow is a decision you have already made somewhere in the campaign, and each should already have a decision record. Organize the repository so a reviewer can find each one:

```text
azure-enterprise-architecture/
├── README.md                    # the one-page summary and the diagram
├── architecture/
│   ├── solution-design.md
│   ├── landing-zone-design.md   # Chapter V
│   ├── network-design.md        # Chapter II
│   ├── data-architecture.md     # Chapter VI
│   ├── disaster-recovery.md     # Chapter VII
│   ├── cost-analysis.md         # this chapter
│   └── decisions/               # ADR-0001 onward
├── infrastructure/
│   ├── modules/                 # erp-app.bicep, hub-spoke.bicep, ...
│   ├── policies/                # charter-initiative.bicep
│   └── environments/            # dev, staging, production parameter files
├── tools/                       # carve.py, decide.py, sla.py, dr_econ.py, price.py
├── evidence/                    # the reports and drill logs from every chapter
└── .github/workflows/           # what-if on pull requests, deploy on merge (OIDC, Chapter V)
```

### 🔍 Knowledge Check

- [ ] Why is the Container Apps environment internal, with Front Door reaching it through Private Link?
- [ ] Which two arrows would stop working first if the DNS Private Resolver were missing?
- [ ] Which components live in the platform's subscriptions, and which in the application landing zone?

## 🧙‍♂️ Chapter 3: Build the Citadel's Heart

### ⚔️ Skills You'll Forge

- Composing identity, registry, secrets and two container apps in one Bicep file
- Using values Bicep can compute at deployment start

Save this as `infrastructure/modules/erp-app.bicep`. It runs DjangoERP's web app and its Celery worker, both wearing one user-assigned identity that can pull images and read secrets, and nothing else:

```bicep
// erp-app.bicep: DjangoERP's web and worker on Container Apps, with no stored passwords.
// Expects, in the same resource group: a container registry holding djangoerp:<imageTag>,
// and a Key Vault (RBAC model) holding the secrets django-secret-key, database-url, redis-url.
// Deploy with:
//   az deployment group create -g <rg> -f erp-app.bicep -p acrName=<acr> keyVaultName=<kv>
param location string = resourceGroup().location
param acrName string
param keyVaultName string
param imageTag string = 'v1'

@description('Optional: an empty subnet in your spoke to run the environment inside the VNet (sizes differ by environment type; see the Container Apps networking docs).')
param infrastructureSubnetId string = ''

var tags = { 'cost-center': 'erp', workload: 'djangoerp' }
var roles = {
  acrPull: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7f951dda-4ed3-4680-a7ca-43fe172d538d')
  keyVaultSecretsUser: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '4633458b-17de-408a-b874-0445c86b69e6')
}

resource acr 'Microsoft.ContainerRegistry/registries@2023-07-01' existing = {
  name: acrName
}

resource vault 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
  name: keyVaultName
}

// One identity, created before the apps, so its roles exist before the first image pull.
resource erpIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'id-erp'
  location: location
  tags: tags
}

resource acrPull 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(acr.id, erpIdentity.id, 'AcrPull')
  scope: acr
  properties: {
    roleDefinitionId: roles.acrPull
    principalId: erpIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}

resource secretsUser 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(vault.id, erpIdentity.id, 'KeyVaultSecretsUser')
  scope: vault
  properties: {
    roleDefinitionId: roles.keyVaultSecretsUser
    principalId: erpIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}

resource logs 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
  name: 'law-erp'
  location: location
  tags: tags
  properties: {
    sku: { name: 'PerGB2018' }
    retentionInDays: 30
  }
}

resource env 'Microsoft.App/managedEnvironments@2024-03-01' = {
  name: 'cae-erp'
  location: location
  tags: tags
  properties: {
    appLogsConfiguration: {
      destination: 'log-analytics'
      logAnalyticsConfiguration: {
        customerId: logs.properties.customerId
        sharedKey: logs.listKeys().primarySharedKey
      }
    }
    vnetConfiguration: empty(infrastructureSubnetId) ? null : {
      infrastructureSubnetId: infrastructureSubnetId
      internal: true
    }
  }
}

// Every secret is a reference into Key Vault, read with the app's identity.
var secretRefs = [for name in ['django-secret-key', 'database-url', 'redis-url']: {
  name: name
  keyVaultUrl: 'https://${keyVaultName}${environment().suffixes.keyvaultDns}/secrets/${name}'
  identity: erpIdentity.id
}]

var sharedEnv = [
  { name: 'SECRET_KEY', secretRef: 'django-secret-key' }
  { name: 'DATABASE_URL', secretRef: 'database-url' }
  { name: 'REDIS_URL', secretRef: 'redis-url' }
]

var image = '${acr.properties.loginServer}/djangoerp:${imageTag}'

resource web 'Microsoft.App/containerApps@2024-03-01' = {
  name: 'erp-web'
  location: location
  tags: tags
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: { '${erpIdentity.id}': {} }
  }
  properties: {
    managedEnvironmentId: env.id
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
        transport: 'auto'
      }
      registries: [
        { server: acr.properties.loginServer, identity: erpIdentity.id }
      ]
      secrets: secretRefs
    }
    template: {
      containers: [
        {
          name: 'web'
          image: image
          resources: { cpu: json('1.0'), memory: '2Gi' }
          env: concat(sharedEnv, [
            { name: 'ALLOWED_HOSTS', value: 'erp-web.${env.properties.defaultDomain}' }
            { name: 'SECURE_SSL_REDIRECT', value: 'False' } // the ingress already redirects to HTTPS
          ])
          probes: [
            {
              type: 'Liveness'
              httpGet: { path: '/healthz', port: 8000 }
              periodSeconds: 30
            }
          ]
        }
      ]
      scale: {
        minReplicas: 1
        maxReplicas: 3
        rules: [
          { name: 'http', http: { metadata: { concurrentRequests: '50' } } }
        ]
      }
    }
  }
  dependsOn: [
    acrPull
    secretsUser
  ]
}

resource worker 'Microsoft.App/containerApps@2024-03-01' = {
  name: 'erp-worker'
  location: location
  tags: tags
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: { '${erpIdentity.id}': {} }
  }
  properties: {
    managedEnvironmentId: env.id
    configuration: {
      registries: [
        { server: acr.properties.loginServer, identity: erpIdentity.id }
      ]
      secrets: secretRefs
    }
    template: {
      containers: [
        {
          name: 'worker'
          image: image
          // The image's entrypoint runs these args; the worker never migrates (the web app owns the schema).
          args: [ 'celery', '-A', 'djangoerp', 'worker', '--loglevel=info' ]
          resources: { cpu: json('0.5'), memory: '1Gi' }
          env: concat(sharedEnv, [
            { name: 'RUN_MIGRATIONS', value: '0' }
            { name: 'BOOTSTRAP_ADMIN', value: '0' }
          ])
        }
      ]
      scale: {
        minReplicas: 1
        maxReplicas: 1
      }
    }
  }
  dependsOn: [
    acrPull
    secretsUser
  ]
}

output url string = 'https://${web.properties.configuration.ingress.fqdn}'
```

Three details in that file are worth a reviewer's question:

- The Key Vault URL is built from the vault's **name** and `environment().suffixes.keyvaultDns`, not from the vault's properties, because a loop's values must be known when the deployment starts.
- `ALLOWED_HOSTS` is built from the environment's default domain, so Django accepts exactly its own hostname and nothing else.
- The worker passes only `args`, so the image's entrypoint still runs. `RUN_MIGRATIONS=0` keeps two containers from racing to migrate the same schema.

As written, the module creates a public, consumption-only environment so the lab works without a VNet. Making it internal, as the diagram shows, takes two changes: pass `infrastructureSubnetId` (an empty subnet in the ERP spoke), and switch the environment to a workload-profiles environment, because Front Door Premium can reach a Container Apps environment through Private Link only in that mode. Check the current subnet-size and Private Link requirements in the Container Apps networking docs when you make the switch.

![Diagram of a locked-down Container Apps environment inside a customer virtual network: traffic enters through Application Gateway and an internal load balancer, and outbound traffic leaves through Azure Firewall by a route table](/assets/images/quests/1111/sky-citadel-08-the-architects-crown/container-apps-locked-down.png)

*The internal shape, drawn by Microsoft with Application Gateway at the front. In the capstone, Front Door with Private Link plays that role; your own target is the diagram in *Draw the Citadel* above. Image: Microsoft, from [Networking in an Azure Container Apps Environment](https://learn.microsoft.com/azure/container-apps/networking), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

Earlier chapters deleted their registries and vaults, so raise a fresh pair for the crown, record them in your realm ledger, then compile and preview:

```bash
source ~/citadel.env
RG=rg-citadel-crown
ACR="acrcrown$RANDOM"
KV="kv-crown-$RANDOM"
az group create --name "$RG" --location "${LOCATION:-centralus}" --tags cost-center=learning env=lab
az acr create --name "$ACR" --resource-group "$RG" --sku Basic --tags cost-center=learning
az keyvault create --name "$KV" --resource-group "$RG" \
  --enable-rbac-authorization true --retention-days 7 --tags cost-center=learning
printf 'CROWN_RG=%s\nCROWN_ACR=%s\nCROWN_KV=%s\n' "$RG" "$ACR" "$KV" >> ~/citadel.env

az bicep build --file infrastructure/modules/erp-app.bicep
az deployment group what-if --resource-group "$RG" \
  --template-file infrastructure/modules/erp-app.bicep \
  --parameters acrName="$ACR" keyVaultName="$KV"
```

Deploying it for an hour is a fine finale. First build `djangoerp:v1` into the registry (Chapter III's `az acr build`), and store three secrets in the vault as in Chapter V: `django-secret-key`, `database-url` (a server like Chapter VI's) and `redis-url`. A missing secret stops the revision from starting. Then swap `what-if` for `create`. Record the `what-if` output in `evidence/` either way, then clean up:

```bash
az group delete --name "$RG" --yes
az keyvault purge --name "$KV"
```

### 🔍 Knowledge Check

- [ ] Why do both apps depend explicitly on the role assignments?
- [ ] What breaks if the worker also runs migrations?
- [ ] What would you change to run the environment inside the ERP spoke?

## 🧙‍♂️ Chapter 4: Price the Citadel

### ⚔️ Skills You'll Forge

- Building a cost model from Azure's public Retail Prices API
- Showing your sources for every number

Finance asks one question before any other: *what will it cost each month?* Answer it with numbers anyone can check. Save this as `tools/price.py`:

```python
#!/usr/bin/env python3
"""price.py: a monthly cost model built from Azure's public Retail Prices API.

No sign-in needed. Each line names a meter (as an OData filter) and how many
units you expect to use a month. The script fetches the list price, prints the
meter it matched so you can check it, and totals the month. List prices only:
no discounts, free grants, reservations or taxes. Confirm the final model in
the Azure Pricing Calculator.
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://prices.azure.com/api/retail/prices"
REGION = "centralus"
HOURS = 730  # an average month

# (label, OData filter, monthly quantity, how the quantity was derived)
LINES = [
    ("ERP web: Container Apps vCPU",
     "serviceName eq 'Azure Container Apps' and meterName eq 'Standard vCPU Active Usage'",
     1.0 * 12 * 22 * 3600, "1 vCPU, 12 h a day, 22 working days, in seconds"),
    ("ERP web: Container Apps memory",
     "serviceName eq 'Azure Container Apps' and meterName eq 'Standard Memory Active Usage'",
     2.0 * 12 * 22 * 3600, "2 GiB for the same hours, in GiB-seconds"),
    ("Ledger: PostgreSQL compute",
     "serviceName eq 'Azure Database for PostgreSQL' "
     "and productName eq 'Azure Database for PostgreSQL Flexible Server General Purpose Ddsv5 Series Compute' "
     "and skuName eq '2 vCore'",
     HOURS, "a 2-vCore General Purpose server, always on"),
    ("Logs: Log Analytics ingestion",
     "serviceName eq 'Log Analytics' and meterName eq 'Analytics Logs Data Ingestion'",
     10, "10 GB a month"),
    ("Secrets: Key Vault operations",
     "serviceName eq 'Key Vault' and meterName eq 'Operations'",
     50, "500,000 operations, priced per 10K"),
]


def fetch(odata_filter: str) -> list:
    url = f"{API}?" + urllib.parse.urlencode({
        "$filter": f"{odata_filter} and armRegionName eq '{REGION}' and priceType eq 'Consumption'"})
    items = []
    while url:
        for attempt in range(5):
            try:
                with urllib.request.urlopen(url, timeout=30) as resp:
                    page = json.load(resp)
                break
            except urllib.error.HTTPError as err:
                if err.code != 429 or attempt == 4:
                    raise
                time.sleep(2 ** attempt * 3)  # the API rate-limits bursts; back off and retry
        items.extend(page["Items"])
        url = page.get("NextPageLink")
    return items


def main() -> None:
    total = 0.0
    print(f"Region: {REGION}. List prices in USD.\n")
    for label, odata_filter, qty, basis in LINES:
        items = [i for i in fetch(odata_filter) if i["retailPrice"] > 0]
        if not items:
            print(f"{label:34} no priced meter matched; refine the filter")
            continue
        top = max(items, key=lambda i: i["retailPrice"])  # filters should match one meter; if several do, take the dearest
        cost = qty * top["retailPrice"]
        total += cost
        print(f"{label:34} {cost:>10,.2f}  ({basis})")
        print(f"{'':34} matched: {top['productName']} / {top['meterName']} @ {top['retailPrice']} per {top['unitOfMeasure']}")
    print(f"\n{'Estimated month':34} {total:>10,.2f}")


if __name__ == "__main__":
    main()
```

```bash
python3 tools/price.py
```

The script prints the meter it matched for every line, so a reviewer can check your source rather than trust your total. Extend `LINES` until it covers every box in your diagram: Front Door, the VPN gateway, the firewall, Redis, Service Bus, storage and backup. Put the result in `architecture/cost-analysis.md` beside two things the list prices do not show: the monthly free grants (Container Apps has one) and the discounts available from reservations and savings plans. Then compare with the [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/), which remains the reference for final estimates.

### 🔍 Knowledge Check

- [ ] Which line dominates your estimate, and which requirement forces it?
- [ ] Why print the matched meter instead of only the total?
- [ ] What would a one-year reservation change, and what would it commit you to?

## 🗿 The Boss Fight: The Gilded Colossus

**Objective:** A vendor has proposed a design for a real-sounding company. It is impressive, expensive, and wrong in at least eight places. Cut it down to what the requirements force.

**The case: Ironvale Fasteners** (a fictional company)

- 120 employees; one plant and one warehouse in the United States
- About 60 ERP users, 6 a.m. to 10 p.m. on weekdays
- The plant's MES stays on-premises and reports a production completion every few minutes
- **RPO 15 minutes, RTO 4 hours**; data must stay in the United States
- MFA for every administrator; no database may have a public endpoint
- Invoices kept 7 years; a controller wants reports refreshed nightly
- A two-person IT team that has never run Kubernetes; a budget of about USD 1,500 a month

**The gilded proposal:**

1. AKS with three node pools across zones, in two regions, active-active
2. Cosmos DB with multi-region writes for the general ledger
3. A 1 Gbps ExpressRoute circuit to the plant, with VPN as backup
4. Azure Firewall Premium in each region
5. API Management Premium for the MES integration
6. An Event Hubs Dedicated cluster for production completions
7. Front Door Premium with WAF in front of the ERP
8. Invoices in the Archive tier of a GZRS storage account
9. A Synapse dedicated SQL pool for the nightly reports

For each line, write a row: **the requirement that forces it** (or "none"), **your replacement**, and **why**. Then price your replacement design with `price.py`.

<details markdown="1">
<summary>🗡️ One way to break the Colossus (compare after you have written your own)</summary>

| # | Forced by a requirement? | Replacement | Why |
|---|---|---|---|
| 1 | No | Container Apps, zone-redundant, one region; pilot light in a second US region | Nobody needs the Kubernetes API, the team cannot run it, and the targets do not require active-active |
| 2 | No | PostgreSQL flexible server, zone-redundant HA, geo-redundant backup | The ledger needs ACID and constraints; a 15-minute RPO does not need multi-region writes |
| 3 | No | Site-to-site VPN | A few messages a minute need neither 1 Gbps nor a private circuit; nothing states a latency or privacy requirement that VPN fails |
| 4 | Partly | One Azure Firewall in the hub, Basic or Standard tier sized to the traffic | Central egress control is reasonable; Premium features and a second region are not required |
| 5 | No | Service Bus queue (add API Management in a consumption tier later if partners need an API) | The integration is a message, not a public API program |
| 6 | No | The same Service Bus queue | A few events a minute need ordering and no loss, not a dedicated streaming cluster |
| 7 | Defensible | Keep Front Door with WAF if users come in from outside the plant; Premium only for Private Link to an internal environment. Or skip public entry entirely and reach the ERP over the VPN | Architects can disagree here, so the decision record matters more than the choice |
| 8 | No, and impossible | GRS (or LRS) storage with a lifecycle rule to Archive, or ZRS with the Cold tier | The Archive tier is not available on GZRS accounts (Chapter III) |
| 9 | No | Power BI importing nightly from a read replica, or Microsoft Fabric if analytics grows | One controller's nightly refresh does not need a dedicated warehouse |

</details>

**Success Criteria:**

- [ ] Every one of the nine lines has a row, with a requirement or "none"
- [ ] Your replacement design meets RPO 15 minutes and RTO 4 hours (show the `dr_econ.py` run)
- [ ] Your replacement is priced, with matched meters, and lands near the budget
- [ ] Line 7 has a decision record, because reasonable architects disagree on it

## 🧙‍♂️ Chapter 5: Sit the AZ-305 Trial

### ⚔️ Skills You'll Forge

- Reading a case study for the requirement that decides the answer

AZ-305 questions are design scenarios, often built on a **case study**: several screens of company background, requirements and constraints, followed by questions that each depend on one or two of those lines. The Colossus fight was that skill. Prepare the same way you did for AZ-104:

1. Tick every skill in the [AZ-305 study guide](https://learn.microsoft.com/certifications/resources/study-guides/az-305) against your capstone repository. Each unticked skill gets a focused session in the [Azure Architecture Center](https://learn.microsoft.com/azure/architecture/).
2. Take the free practice assessment until your scores are steady, and read every rationale, including those for questions you got right.
3. In each case study, **underline the requirements first**, then read the questions. Many wrong answers are technically possible; the right one satisfies the stated requirements at the least cost and complexity.
4. Book the exam. With AZ-104 already passed, a pass on AZ-305 earns **Microsoft Certified: Azure Solutions Architect Expert**. Renew it each year with the free online assessment on Microsoft Learn.

### 🤖 Familiar Tip: The Skeptical Reviewer

Paste one of your decision records into an AI familiar and ask: *"Argue against this decision three times: as a CFO who cares about cost, as a security architect, and as the on-call engineer at 3 a.m. Then tell me which objection is strongest."* Answer each objection in the record's *Consequences* section. Verify every factual claim the familiar makes about Azure against Microsoft Learn, because a confident, outdated answer is still wrong.

### 🔍 Knowledge Check

- [ ] Why read a case study's requirements before its questions?
- [ ] In the Ironvale case, which single requirement eliminates the most gilded lines?

## ⚔️ Exam Corner: AZ-305 Practice Trial

*Original practice questions in the style of the exam, not Microsoft exam content.*

<details markdown="1">
<summary>1. A manufacturer runs a legacy ERP that needs a custom OS configuration and unrestricted administrative access. Which service?</summary>

**Azure Virtual Machines** provide the operating-system-level control legacy software needs.
</details>

<details markdown="1">
<summary>2. An enterprise needs private connectivity between its datacenter and Azure without routing traffic over the public internet. Which service?</summary>

**ExpressRoute**, a private connection through a connectivity provider. Assess encryption separately: ExpressRoute is private, not encrypted by default.
</details>

<details markdown="1">
<summary>3. A Django application must reach Key Vault without storing credentials. What do you recommend?</summary>

A **managed identity** with the Key Vault Secrets User role on the vault.
</details>

<details markdown="1">
<summary>4. A financial system can tolerate no more than five minutes of lost transactions. Which requirement does this describe?</summary>

The **RPO**, the maximum acceptable data loss expressed in time.
</details>

<details markdown="1">
<summary>5. Teams must be prevented from deploying resources in unapproved regions. Which service?</summary>

**Azure Policy** with the *Allowed locations* definition, assigned at a management group so every subscription below inherits it.
</details>

<details markdown="1">
<summary>6. A containerized REST API needs automatic scaling without managing Kubernetes directly. Which service is a strong candidate?</summary>

**Azure Container Apps**: managed container hosting with autoscaling, including to zero, and no Kubernetes administration.
</details>

<details markdown="1">
<summary>7. Production completions from a plant must reach the ERP in order, exactly once per work order, and survive an ERP outage of an hour. Which service and feature?</summary>

**Service Bus** queues with **sessions** (keyed by work order) for ordering, duplicate detection, and the queue itself as the buffer during the outage. Dead-lettering catches messages that cannot be processed.
</details>

<details markdown="1">
<summary>8. 300 on-premises VMware servers must be assessed for Azure sizing and cost before any move. Which tool?</summary>

**Azure Migrate** discovery and assessment, which sizes each server for Azure and estimates its monthly cost.
</details>

## 🧭 Beyond the Crown

The credential is a foundation. These paths build well on it (check each one's current prerequisites on Microsoft Learn before planning):

| Certification | Specialization | Why after AZ-305 |
|---|---|---|
| **AZ-400** | DevOps engineering | Automates everything this campaign deployed by hand |
| **AB-100** | Agentic AI business solutions architecture | Designs AI agents into business processes; needs an associate-level AI business certification first |
| **SC-100** | Cybersecurity architecture | Deepens the identity and security design of Chapter V |
| **AZ-700** | Network engineering | Deepens Chapter II: routing, hybrid links, Virtual WAN |
| **TOGAF** | Vendor-neutral enterprise architecture | Architecture beyond any one cloud |

Roles the combination supports include Azure Solutions Architect, Enterprise Architect, ERP Cloud Architect, Platform Architect, Cloud Transformation Architect and FinOps Architect. The strongest differentiator is rarely Azure knowledge alone. It is Azure joined to something else you know deeply: accounting, manufacturing, a business process, an industry.

One caution to carry out of the citadel. **Microsoft's certifications teach Microsoft's solutions; they do not teach you when not to use Azure.** Keep the portable skills close: PostgreSQL, containers, Terraform and Bicep side by side, OpenTelemetry, open integration standards. The goal is to become an enterprise architect who understands Azure, rather than an Azure architect who only understands Azure.

## 🔍 Quest Network

```mermaid
graph LR
    C7[🌅 VII · Unbroken Realm] --> C8[🏰 VIII · Architect's Crown]
    AR[Architecture Reviews] -.-> C8
    C8 --> B([🗿 Gilded Colossus])
    B --> Crown[👑 Azure Solutions Architect Expert]
```

## 🏆 Quest Rewards & Achievements

- 🏰 **Sky Citadel Architect** — designed, built and defended an ERP reference architecture on Azure
- 🗿 **Colossus Breaker** — cut a gilded design down to what the requirements force
- 👑 **Microsoft Certified: Azure Solutions Architect Expert** — AZ-104 and AZ-305 passed
- ⚡ **Skills unlocked:** messaging and integration design, migration strategy, end-to-end reference architecture, Bicep composition, live cost modeling, requirement-driven design review
- 🧾 **Portfolio:** the complete `azure-enterprise-architecture` repository, ready to show in any interview

## 🗺️ Next Steps in Your Journey

- 🏰 **Look back over the campaign:** [The Sky Citadel](/quests/codex/sky-citadel/)
- 🏚️ **Migrate a relic for real:** [The Relic Raisers](/quests/codex/relic-raisers/)
- 🧭 **Lead the review, not just pass it:** [Technical Leadership](/quests/1111/technical-leadership/)
- 🧱 **Design patterns in depth:** [Event-Driven Design](/quests/1110/event-driven-design/)

## 📚 Resources

- [Azure Architecture Center](https://learn.microsoft.com/azure/architecture/) — reference architectures to compare your capstone against
- [Asynchronous messaging options](https://learn.microsoft.com/azure/service-bus-messaging/compare-messaging-services) — Service Bus, Event Grid and Event Hubs compared
- [Azure Container Apps Bicep reference](https://learn.microsoft.com/azure/templates/microsoft.app/containerapps) — every property used in `erp-app.bicep`
- [Azure Retail Prices REST API](https://learn.microsoft.com/rest/api/cost-management/retail-prices/azure-retail-prices) — the public source behind `price.py`
- [Azure Migrate](https://learn.microsoft.com/azure/migrate/migrate-services-overview) — discovery, assessment and migration
- [Architecture decision records](https://learn.microsoft.com/azure/well-architected/architect-role/architecture-decision-record) — Microsoft's guidance on keeping the Lore
- [AZ-305 study guide](https://learn.microsoft.com/certifications/resources/study-guides/az-305) — the skills outline to tick against your repository

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Sky Citadel — Azure Solutions Architect Expert]] **Level hub:** [[Level 1111: Leadership & Innovation]] **Previous:** [[The Unbroken Realm: Business Continuity and Trade-offs]] **Next:** none — final chapter **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Unbroken Realm: Business Continuity and Trade-offs]] · [[Architecture Reviews: ADRs and Trade-off Facilitation]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
