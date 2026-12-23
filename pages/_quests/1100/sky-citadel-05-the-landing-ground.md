---
title: 'The Landing Ground: Design Azure Landing Zones and Identity'
description: 'Design Azure landing zones with the Cloud Adoption Framework, management groups, a policy initiative as code, Entra identity and Key Vault secrets'
excerpt: 'Chapter V of The Sky Citadel: landing zones, policy initiatives and passwordless secrets.'
date: '2026-12-13T00:00:00.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '1100'
difficulty: 🔴 Hard
estimated_time: 12-16 hours
primary_technology: azure
quest_type: main_quest
quest_series: The Sky Citadel
quest_line: The Sky Citadel
quest_arc: The Architect's Ascent
skill_focus: cloud
learning_style: project-based
author: IT-Journey Team
permalink: /quests/1100/sky-citadel-05-the-landing-ground/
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
- Governance
tags:
- '1100'
- azure
- az-305
- landing-zone
- key-vault
- managed-identity
- main_quest
- project-based
- gamified-learning
keywords:
  primary:
  - '1100'
  - azure-landing-zone
  - cloud-adoption-framework
  - az-305
  secondary:
  - policy-initiative
  - management-groups
  - microsoft-entra-id
  - key-vault
  - workload-identity-federation
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Has completed Act One of The Sky Citadel (Chapters I to IV)
  - Can read and deploy Bicep
  system_requirements:
  - An Azure subscription and tenant where you may create management groups
  - The Azure CLI with Bicep, or Azure Cloud Shell
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/1011/sky-citadel-04-the-watchtower-trial/
  - /quests/1011/security-fundamentals/
  unlocks_quests:
  - /quests/1101/sky-citadel-06-the-ledger-keepers-choice/
rewards:
  badges:
  - 🗺️ Landing Surveyor — designed a landing zone and enforced its charter from the top of the hierarchy
  skills_unlocked:
  - 🏛️ Cloud Adoption Framework and landing-zone design areas
  - 📜 Policy initiatives assigned at management-group scope
  - 🪪 Entra identity design with Conditional Access and PIM
  - 🔐 Key Vault references with user-assigned managed identities
  progression_points: 150
validation_criteria:
  completion_requirements:
  - A management-group hierarchy created, and an initiative assigned at its landing-zones level
  - A container app reading a secret from Key Vault with no secret value in its configuration
  - landing-zone-design.md covering all eight design areas, plus one decision record
  skill_demonstrations:
  - Can choose the scope at which a rule belongs
  - Can explain why a user-assigned identity avoids a deployment ordering problem
  knowledge_checks:
  - Names the eight landing-zone design areas
  - Distinguishes platform landing zones from application landing zones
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
*In Act One you built castles. Now you become the one who decides where castles may be built at all. Before the first workload lands, an architect clears the ground: lays the roads once for everyone, raises one watchtower that sees every castle, writes the Charter at the top of the hierarchy so no province can forget it, and decides who holds the keys. That cleared ground is the Landing Ground (a landing zone). Every team that lands on it inherits order instead of inventing it.*

*This is Chapter V of [The Sky Citadel](/quests/codex/sky-citadel/) and the first chapter of Act Two. It covers the AZ-305 domain *Design identity, governance and monitoring solutions* (25–30%). Chapter V sits at Level 1100; the campaign uses the level for progression, so the topic differs from that level hub's data-integration theme.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Speak CAF** — the Cloud Adoption Framework's methodologies, and where landing zones fit
- [ ] **Design the eight areas** — billing and tenant, identity, resource organization, network, security, management, governance, and platform automation
- [ ] **Raise the hierarchy** — management groups shaped like an Azure landing zone
- [ ] **Assign the Charter once** — a policy initiative in Bicep, deployed at management-group scope
- [ ] **Design identity** — Conditional Access, PIM, break-glass accounts, managed identities and workload identity federation
- [ ] **Serve secrets without passwords** — a container app reading Key Vault through a user-assigned identity
- [ ] **Write the Lore** — a landing-zone design document and your first architecture decision record

## 🗺️ Quest Prerequisites

- **[Chapter IV: The Watchtower Trial](/quests/1011/sky-citadel-04-the-watchtower-trial/)** — Act One complete, ideally with AZ-104 passed
- **[Security Fundamentals](/quests/1011/security-fundamentals/)** — defense in depth and least privilege, in general terms
- **Permission to create management groups** — true by default in a personal tenant. **In an employer's tenant, do not touch the hierarchy**; read along and design on paper instead.

## 🌍 Choose Your Adventure Platform

*Same tools as Act One.*

### 🍎 macOS

```bash
az upgrade && az bicep upgrade
```

### 🪟 Windows

```powershell
az upgrade; az bicep upgrade
# Run the Bash lab steps in WSL or Cloud Shell
```

### 🐧 Linux

```bash
az upgrade --yes && az bicep upgrade
```

### ☁️ Cloud

[Azure Cloud Shell](https://shell.azure.com) in **Bash** is kept up to date for you.

## 🧙‍♂️ Chapter 1: The Adoption Map

### ⚔️ Skills You'll Forge

- Placing a design decision inside the Cloud Adoption Framework
- Naming the landing-zone design areas

The **Well-Architected Framework** (Chapter VII) judges one workload. The **Cloud Adoption Framework** (CAF) guides a whole organization into the cloud, through these methodologies:

| Methodology | The question it answers |
|---|---|
| **Strategy** | Why are we moving, and what outcome counts as success? |
| **Plan** | Which workloads, in which order, with which skills? |
| **Ready** | Is the ground prepared? (This is where landing zones live.) |
| **Adopt** | Migrate, modernize, or build new |
| **Govern** | Which rules protect us, and how are they enforced? |
| **Secure** | How do we keep the estate secure as it grows? |
| **Manage** | How do we operate it day to day? |

A **landing zone** is the environment workloads are deployed into, already wired for identity, networking, logging, policy and cost. Microsoft splits it in two:

- **Platform landing zones** — shared services run by a central team: identity, management (logging), connectivity (the hub network).
- **Application landing zones** — subscriptions handed to workload teams, which inherit the platform's rules.

Every landing-zone design answers eight **design areas**:

| Design area | Decide |
|---|---|
| Azure billing and Entra tenant | Agreement type, how many tenants (usually one) |
| Identity and access management | Who signs in, how, and with what privilege |
| Resource organization | Management groups, subscriptions, naming and tags |
| Network topology and connectivity | Hub-and-spoke or Virtual WAN, hybrid links, DNS |
| Security | Defender for Cloud, Key Vault, encryption, Sentinel |
| Management | Central logging, monitoring, backup, patching |
| Governance | Policy, cost management, compliance |
| Platform automation and DevOps | Landing zones deployed and changed as code |

### 🔍 Knowledge Check

- [ ] Which CAF methodology does a landing zone belong to?
- [ ] Who usually owns the connectivity subscription, and who owns an application landing zone?
- [ ] Why do most organizations want exactly one Entra tenant?

## 🧙‍♂️ Chapter 2: Raise the Hierarchy

### ⚔️ Skills You'll Forge

- Building a management-group hierarchy in the Azure landing zone shape
- Choosing the scope where each rule belongs

The Azure landing zone reference shape puts one **intermediate root** under the tenant root, so the organization's rules never touch the tenant root itself:

```mermaid
flowchart TB
    Root[Tenant root group] --> C[🏰 mg-citadel<br/>intermediate root]
    C --> P[Platform]
    C --> LZ[Landing zones]
    C --> SB[Sandbox]
    C --> DC[Decommissioned]
    P --> PI[Identity]
    P --> PM[Management]
    P --> PC[Connectivity]
    LZ --> CO[Corp<br/>private, connected to the hub]
    LZ --> ON[Online<br/>internet-facing]
```

![Microsoft's sample management group hierarchy: tenant root group, an intermediate root, Platform with Security, Management, Identity and Connectivity groups, Landing zones with Corp and Online, plus Decommissioned and Sandbox, each with subscriptions beneath](/assets/images/quests/1100/sky-citadel-05-the-landing-ground/mg-hierarchy.png)

*Microsoft's current reference hierarchy, which also adds a Security group under Platform. The lab below builds the same shape without it. Image: Microsoft, from [Organize your resources with management groups](https://learn.microsoft.com/azure/governance/management-groups/overview), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

Raise it from the CLI. Management-group IDs are permanent, so choose them with care:

```bash
az account management-group create --name mg-citadel --display-name "Citadel"
for mg in platform landingzones sandbox decommissioned; do
  az account management-group create --name "mg-citadel-$mg" --display-name "Citadel $mg" --parent mg-citadel
done
for mg in identity management connectivity; do
  az account management-group create --name "mg-citadel-platform-$mg" --display-name "Platform $mg" --parent mg-citadel-platform
done
for mg in corp online; do
  az account management-group create --name "mg-citadel-lz-$mg" --display-name "Landing zone $mg" --parent mg-citadel-landingzones
done

az account management-group show --name mg-citadel --expand --recurse \
  --query "children[].{name:name, children:children[].name}" --output json
```

Where does each rule belong? Put it at the **highest scope where it is true for everything below**, and no higher:

| Rule | Scope |
|---|---|
| Allowed regions for the whole company | `mg-citadel` |
| Workloads may not create public IPs | `mg-citadel-lz-corp` |
| Platform team holds Contributor on the hub | `mg-citadel-platform-connectivity` |
| A team may experiment freely, with a budget | `mg-citadel-sandbox` |

This lab assigns its initiative one level lower, at `mg-citadel-landingzones`, so your experiments cannot touch the platform groups. In production, a region rule this broad usually sits at `mg-citadel`. Note too that *Require a tag on resources* does not apply to resource groups themselves; a separate built-in, *Require a tag on resource groups*, covers those.

### 🔍 Knowledge Check

- [ ] Why not assign company-wide policy at the tenant root group?
- [ ] An internet-facing storefront and an internal ERP: which landing-zone groups, and why do they differ?
- [ ] What makes the Sandbox group safe to be generous in?

## 🧙‍♂️ Chapter 3: Assign the Charter from the Top

### ⚔️ Skills You'll Forge

- Bundling built-in policies into an initiative
- Deploying policy at management-group scope
- Rolling out a rule safely with `DoNotEnforce`

In Chapter I you assigned two policies to one resource group. At enterprise scale you bundle them into an **initiative** and assign it once, high in the hierarchy. Save this as `charter-initiative.bicep`:

```bicep
// charter-initiative.bicep: the Charter as one initiative, assigned to a management group.
// Deploy with:
//   az deployment mg create --management-group-id mg-citadel-landingzones \
//     --location centralus --template-file charter-initiative.bicep
targetScope = 'managementGroup'

@description('Regions that workloads under this management group may use.')
param allowedLocations array = [
  'centralus'
  'eastus2'
]

@description('The tag that names who pays for a resource.')
param costTagName string = 'cost-center'

@description('Deny enforces the rules; DoNotEnforce reports without blocking, for a safe rollout.')
@allowed([
  'Default'
  'DoNotEnforce'
])
param enforcementMode string = 'Default'

var builtIn = {
  allowedLocations: tenantResourceId('Microsoft.Authorization/policyDefinitions', 'e56962a6-4747-49cd-b67b-bf8b01975c4c')
  allowedRgLocations: tenantResourceId('Microsoft.Authorization/policyDefinitions', 'e765b5de-1225-4ba3-bd56-1ac6695af988')
  requireTag: tenantResourceId('Microsoft.Authorization/policyDefinitions', '871b6d14-10aa-478d-b590-94f262ecfa99')
}

resource charter 'Microsoft.Authorization/policySetDefinitions@2023-04-01' = {
  name: 'citadel-charter'
  properties: {
    displayName: 'Citadel Charter: regions and cost ownership'
    description: 'Every landing zone deploys only to approved regions, and every resource names who pays for it.'
    policyType: 'Custom'
    metadata: {
      category: 'Citadel'
      version: '1.0.0'
    }
    parameters: {
      listOfAllowedLocations: {
        type: 'Array'
        metadata: { displayName: 'Allowed locations' }
      }
      tagName: {
        type: 'String'
        metadata: { displayName: 'Cost tag name' }
      }
    }
    policyDefinitions: [
      {
        policyDefinitionReferenceId: 'allowed-locations'
        policyDefinitionId: builtIn.allowedLocations
        parameters: {
          listOfAllowedLocations: { value: '[parameters(\'listOfAllowedLocations\')]' }
        }
      }
      {
        policyDefinitionReferenceId: 'allowed-rg-locations'
        policyDefinitionId: builtIn.allowedRgLocations
        parameters: {
          listOfAllowedLocations: { value: '[parameters(\'listOfAllowedLocations\')]' }
        }
      }
      {
        policyDefinitionReferenceId: 'require-cost-tag'
        policyDefinitionId: builtIn.requireTag
        parameters: {
          tagName: { value: '[parameters(\'tagName\')]' }
        }
      }
    ]
  }
}

resource charterAssignment 'Microsoft.Authorization/policyAssignments@2024-04-01' = {
  name: 'citadel-charter'
  properties: {
    displayName: 'Citadel Charter'
    policyDefinitionId: charter.id
    enforcementMode: enforcementMode
    parameters: {
      listOfAllowedLocations: { value: allowedLocations }
      tagName: { value: costTagName }
    }
    nonComplianceMessages: [
      {
        message: 'The Citadel Charter allows ${join(allowedLocations, ', ')} only, and every resource needs a ${costTagName} tag.'
      }
    ]
  }
}

output initiativeId string = charter.id
output assignmentId string = charterAssignment.id
```

Notice the escaped `[parameters(...)]` strings: they are policy-language expressions that must reach the policy engine untouched, so Bicep writes them out for ARM to pass through rather than evaluate.

Roll it out the safe way: report first, enforce second:

```bash
# Preview, then deploy in report-only mode
az deployment mg what-if --management-group-id mg-citadel-landingzones \
  --location centralus --template-file charter-initiative.bicep \
  --parameters enforcementMode=DoNotEnforce
az deployment mg create --management-group-id mg-citadel-landingzones \
  --location centralus --template-file charter-initiative.bicep \
  --parameters enforcementMode=DoNotEnforce
```

The initiative governs only subscriptions placed under `mg-citadel-landingzones`. Move a **lab** subscription under `mg-citadel-lz-corp` (never a subscription other people depend on), and read the report-only verdict once a scan has run:

```bash
SUB_ID=$(az account show --query id --output tsv)
az account management-group subscription add --name mg-citadel-lz-corp --subscription "$SUB_ID"
az policy state summarize --management-group mg-citadel-landingzones \
  --query "results.{nonCompliantResources:nonCompliantResources, nonCompliantPolicies:nonCompliantPolicies}"
```

![Azure Policy compliance details for one assignment with the Audit effect: zero percent compliant, twelve non-compliant resources, the first two listed with their locations and scopes](/assets/images/quests/1100/sky-citadel-05-the-landing-ground/policy-compliance-details.png)

*What report-only mode buys you: a list of everything the rule would have refused, before it refuses anything. Image: Microsoft, from [Get policy compliance data](https://learn.microsoft.com/azure/governance/policy/how-to/get-compliance-data), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

**Stay in report-only mode until the end of this chapter.** The Key Vault lab below creates a Container Apps environment, and Azure creates its Log Analytics workspace for you, without your tag, so an enforced *require a tag* rule would refuse it. That is a real landing-zone lesson: before you enforce, give platform-created resources a way through, with a tag-inheriting `Modify` policy or a scoped exemption. You enforce the Charter in the Implementation Challenge, once the labs are done.

Monitoring is governed the same way. Real landing zones use `DeployIfNotExists` initiatives to attach diagnostic settings to every new resource, so logs flow to the central workspace in the Management subscription without anyone remembering to configure them.

### 🔍 Knowledge Check

- [ ] Why does the compiled template contain `[[parameters(...)]`?
- [ ] What does `DoNotEnforce` let you learn before you block anyone?
- [ ] Which policy effect attaches diagnostic settings to new resources automatically?

## 🧙‍♂️ Chapter 4: Design Who Holds the Keys

### ⚔️ Skills You'll Forge

- Choosing the right Entra feature for an identity requirement
- Designing workload identities with no secrets

Most AZ-305 identity questions are one requirement and one feature. Learn the pairs:

| Requirement | Feature | License note |
|---|---|---|
| Require MFA, block risky sign-ins, allow only compliant devices | **Conditional Access** | Entra ID P1 |
| Admins get privileged roles just in time, with approval and an expiry | **Privileged Identity Management (PIM)** | Entra ID P2 or ID Governance |
| Managers confirm every quarter who still needs access | **Access reviews** | Entra ID P2 or ID Governance |
| On-premises AD users sign in to Azure with the same identity | **Entra Connect Sync** or **Cloud Sync** | Included |
| Partner company users get access with their own accounts | **B2B collaboration** | Included, usage-based |
| Customers sign up to your app | **Entra External ID** | Usage-based |
| An Azure resource calls another Azure service | **Managed identity** | Included |
| A GitHub workflow deploys to Azure | **Workload identity federation** (OIDC) | Included |
| Someone must get in when Conditional Access or MFA breaks | **Two break-glass accounts**, excluded from Conditional Access and monitored | — |

Workload identity federation deserves a closer look, because it removes the last long-lived secret most teams keep: the pipeline's service principal password. Azure trusts GitHub's short-lived OIDC token for one repository and branch instead:

```bash
RG=rg-citadel-landing
LOCATION=centralus
az group create --name "$RG" --location "$LOCATION" --tags cost-center=learning env=lab
az identity create --name id-deployer --resource-group "$RG" --tags cost-center=learning
az identity federated-credential create --name github-main \
  --identity-name id-deployer --resource-group "$RG" \
  --issuer https://token.actions.githubusercontent.com \
  --subject "repo:<your-github-user>/azure-enterprise-architecture:ref:refs/heads/main" \
  --audiences api://AzureADTokenExchange
```

The workflow then signs in with the identity's client ID, tenant ID and subscription ID (none of which are secrets) and receives a token that lives for minutes, not years.

### 🔍 Knowledge Check

- [ ] An auditor finds a pipeline secret that has not been rotated in two years. What design removes the secret entirely?
- [ ] Why must break-glass accounts be excluded from Conditional Access, and why must their sign-ins raise an alert?
- [ ] P1 or P2: just-in-time Global Administrator for four hours with approval?

## 🧙‍♂️ Chapter 5: The Vault of Keys — Key Vault by Managed Identity

### ⚔️ Skills You'll Forge

- Creating a Key Vault with the RBAC permission model
- Granting a user-assigned identity read access to secrets
- Referencing a Key Vault secret from Container Apps

In Chapter III the Django key lived in the container app's own secret store. Now it moves into **Key Vault**, and the app reads it through an identity. Use a **user-assigned** identity: it exists before the app does, so you can grant its role first and avoid the chicken-and-egg ordering problem of a system-assigned identity, which only exists once the app does.

```bash
# 1. The identity, created before the app that will wear it
az identity create --name id-erp --resource-group "$RG" --tags cost-center=learning
ID_ID=$(az identity show --name id-erp --resource-group "$RG" --query id --output tsv)
ID_PRINCIPAL=$(az identity show --name id-erp --resource-group "$RG" --query principalId --output tsv)

# 2. The vault, using Azure RBAC rather than legacy access policies.
#    Lab settings: short soft-delete retention and no purge protection, so you can purge it
#    at the end. In production, turn purge protection ON.
KV="kv-citadel-$RANDOM"
az keyvault create --name "$KV" --resource-group "$RG" --location "$LOCATION" \
  --enable-rbac-authorization true --retention-days 7 --tags cost-center=learning
KV_ID=$(az keyvault show --name "$KV" --query id --output tsv)
KV_URI=$(az keyvault show --name "$KV" --query properties.vaultUri --output tsv)

# 3. You may write secrets; the ERP's identity may only read them
ME=$(az ad signed-in-user show --query id --output tsv)
az role assignment create --assignee-object-id "$ME" --assignee-principal-type User \
  --role "Key Vault Secrets Officer" --scope "$KV_ID"
az role assignment create --assignee-object-id "$ID_PRINCIPAL" --assignee-principal-type ServicePrincipal \
  --role "Key Vault Secrets User" --scope "$KV_ID"

# 4. The secret itself (wait a minute if the role has not applied yet)
az keyvault secret set --vault-name "$KV" --name django-secret-key \
  --value "$(python3 -c 'import secrets; print(secrets.token_urlsafe(50))')" --output none
```

Now a container app that holds a **reference**, not a value. Microsoft's quickstart image stands in for the ERP, because this lab is about the plumbing:

```bash
sleep 60   # new role assignments take a minute or so to apply; the app reads the vault at creation
az containerapp env create --name cae-landing --resource-group "$RG" --location "$LOCATION" \
  --tags cost-center=learning
az containerapp create --name erp-landing --resource-group "$RG" --environment cae-landing \
  --image mcr.microsoft.com/k8se/quickstart:latest --target-port 80 --ingress external \
  --min-replicas 0 --user-assigned "$ID_ID" \
  --secrets "django-secret-key=keyvaultref:${KV_URI}secrets/django-secret-key,identityref:$ID_ID" \
  --env-vars SECRET_KEY=secretref:django-secret-key \
  --tags cost-center=learning

# The app's configuration holds a vault URL and an identity, never the value
az containerapp secret list --name erp-landing --resource-group "$RG" \
  --query "[].{name:name, keyVaultUrl:keyVaultUrl, identity:identity}" --output json
```

Because the reference has no version in its URL, the app follows the latest version of the secret. Rotate it in Key Vault and running apps pick up the new value without a redeploy (within about half an hour, or at the next restart). One vault per application per environment is the usual pattern, so a leaked role on one vault exposes one app, not the estate.

### 🔍 Knowledge Check

- [ ] Why does a user-assigned identity remove an ordering problem that a system-assigned identity has?
- [ ] Which role lets an app read secrets but not list keys or change anything?
- [ ] Why is purge protection right for production and wrong for this lab?

## 🎮 Implementation Challenge: The Landing Ground Survey

**Objective:** Design the landing zone your capstone ERP will land in, and record the first decision that shapes it.

In your `azure-enterprise-architecture` repository, add `architecture/landing-zone-design.md` with one section per design area (2–6 sentences each), and `architecture/decisions/0001-management-group-hierarchy.md` using this template:

```markdown
# ADR-0001: Management-group hierarchy

- Status: accepted
- Date: 2026-12-13

## Context
What forces are at play: compliance, team structure, cost reporting, the ERP's needs.

## Options considered
1. Flat: every subscription under the tenant root.
2. The Azure landing zone shape: intermediate root, platform, landing zones, sandbox.
3. One management group per department.

## Decision
Which option, in one sentence.

## Consequences
What gets easier, what gets harder, and what we will watch.

## Requirements that forced this
The specific requirement behind each part of the decision.
```

Also add `infrastructure/policies/charter-initiative.bicep`. Then switch the Charter on, and prove it bites:

```bash
az deployment mg create --management-group-id mg-citadel-landingzones \
  --location centralus --template-file infrastructure/policies/charter-initiative.bicep   # enforcementMode defaults to Default
# A few minutes later, retry Chapter I's out-of-region storage account: expect RequestDisallowedByPolicy
```

**Success Criteria:**

- [ ] The hierarchy exists, and the initiative is assigned at `mg-citadel-landingzones`, first report-only, then enforced
- [ ] An out-of-region deployment into the moved subscription is refused by the enforced Charter
- [ ] `az containerapp secret list --output json` shows a Key Vault URL and an identity, and no secret value
- [ ] The design document covers all eight design areas
- [ ] ADR-0001 names at least one option you rejected and why
- [ ] The cleanup below has run

### 🧹 Cleanup

In a new shell, set `RG`, `KV`, `LOCATION` and `SUB_ID` again before you start.

```bash
az group delete --name "$RG" --yes
az keyvault purge --name "$KV" --location "$LOCATION"     # possible because purge protection is off

# Move your subscription back out (if you moved it), then remove the hierarchy bottom-up
az account management-group subscription remove --name mg-citadel-lz-corp --subscription "$SUB_ID"
az account management-group delete --name mg-citadel-lz-corp
az account management-group delete --name mg-citadel-lz-online
for mg in identity management connectivity; do az account management-group delete --name "mg-citadel-platform-$mg"; done
# Remove the assignment and initiative before deleting the group that holds them
az policy assignment delete --name citadel-charter --scope /providers/Microsoft.Management/managementGroups/mg-citadel-landingzones
az policy set-definition delete --name citadel-charter --management-group mg-citadel-landingzones
for mg in platform landingzones sandbox decommissioned; do az account management-group delete --name "mg-citadel-$mg"; done
az account management-group delete --name mg-citadel
```

Keep the hierarchy instead if this is your own tenant and you plan to use it. It costs nothing.

## ⚔️ Exam Corner: AZ-305 Identity, Governance and Monitoring

<details markdown="1">
<summary>1. A company needs MFA for all users when they sign in from outside the corporate network, with the least administrative effort. What do you recommend?</summary>

**Conditional Access** with a named location for the corporate network, requiring MFA outside it. It needs Entra ID P1.
</details>

<details markdown="1">
<summary>2. Developers must not be able to deploy resources without a cost-center tag in any current or future subscription. What do you recommend, and where?</summary>

An Azure Policy (*Require a tag on resources*, in an initiative) assigned at the management group that contains all workload subscriptions, so future subscriptions inherit it.
</details>

<details markdown="1">
<summary>3. Logs from 40 subscriptions must be queryable in one place, kept for two years, and every new resource must send its logs there automatically. What do you recommend?</summary>

A central **Log Analytics workspace** in the Management subscription with two-year retention (or long-term retention beyond the interactive period), and a **DeployIfNotExists** policy initiative at the intermediate root that creates diagnostic settings pointing to it.
</details>

## 🔍 Quest Network

```mermaid
graph LR
    C4[🗼 IV · Watchtower Trial] --> C5[🗺️ V · Landing Ground]
    SF[Security Fundamentals] -.-> C5
    C5 --> C6[📚 VI · Ledger Keeper's Choice]
```

## 🏆 Quest Rewards & Achievements

- 🗺️ **Landing Surveyor** — designed a landing zone and enforced its charter from the top of the hierarchy
- ⚡ **Skills unlocked:** CAF methodologies, landing-zone design areas, management-group design, policy initiatives, safe policy rollout, Entra identity design, workload identity federation, Key Vault with RBAC, Key Vault references
- 🧾 **Portfolio:** `landing-zone-design.md`, ADR-0001 and `charter-initiative.bicep`

## 🗺️ Next Steps in Your Journey

- 📚 **Next chapter:** [The Ledger Keeper's Choice: Azure Data Architecture](/quests/1101/sky-citadel-06-the-ledger-keepers-choice/)
- 🏰 **Campaign hub:** [The Sky Citadel](/quests/codex/sky-citadel/)
- 📋 **Related:** [Compliance Standards](/quests/1011/compliance-standards/), for the frameworks your policies will be audited against

## 📚 Resources

- [Cloud Adoption Framework](https://learn.microsoft.com/azure/cloud-adoption-framework/) — the methodologies end to end
- [What is an Azure landing zone?](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/) — platform and application landing zones
- [Landing-zone design areas](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-areas) — the eight areas in depth
- [Azure Policy initiative definition structure](https://learn.microsoft.com/azure/governance/policy/concepts/initiative-definition-structure) — parameters and references
- [Workload identity federation](https://learn.microsoft.com/entra/workload-id/workload-identity-federation) — trusting external tokens instead of secrets
- [Manage secrets in Azure Container Apps](https://learn.microsoft.com/azure/container-apps/manage-secrets) — Key Vault references and rotation
- [Azure Verified Modules](https://azure.github.io/Azure-Verified-Modules/) — Microsoft's maintained Bicep and Terraform modules, including landing-zone accelerators

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Sky Citadel — Azure Solutions Architect Expert]] **Level hub:** [[Level 1100 - Data Integration & Template Systems]] **Previous:** [[The Watchtower Trial: Monitor, Recover and Pass AZ-104]] **Next:** [[The Ledger Keeper's Choice: Azure Data Architecture]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Watchtower Trial: Monitor, Recover and Pass AZ-104]] · [[Security Fundamentals: CIA Triad and Defense in Depth]] **Unlocks:** [[The Ledger Keeper's Choice: Azure Data Architecture]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
