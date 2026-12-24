---
title: 'The Charter of the Realm: Azure Identity and Governance'
description: "Write your Azure realm's laws as code with Entra ID, RBAC, Azure Policy, budgets and locks, then prove the charter by watching it refuse a deployment"
excerpt: 'Chapter I of The Sky Citadel: governance as code, proven by a refused deployment.'
date: '2026-12-13T00:00:00.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '1000'
difficulty: 🟡 Medium
estimated_time: 8-10 hours
primary_technology: azure
quest_type: main_quest
quest_series: The Sky Citadel
quest_line: The Sky Citadel
quest_arc: The Administrator's Oath
skill_focus: cloud
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/1000/sky-citadel-01-the-charter-of-the-realm/
fmContentType: quest
layout: quest
draft: false
comments: true
mermaid: true
categories:
- Quests
- Cloud
- Azure
- Governance
tags:
- '1000'
- azure
- az-104
- governance
- azure-policy
- rbac
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - '1000'
  - azure-policy
  - azure-rbac
  - az-104
  secondary:
  - microsoft-entra-id
  - management-groups
  - resource-locks
  - azure-budgets
  - bicep
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Comfortable in a terminal
  - Knows what a cloud subscription is
  system_requirements:
  - An Azure subscription where you hold the Owner role
  - The Azure CLI with Bicep, or Azure Cloud Shell
quest_dependencies:
  required_quests:
  - /quests/1000/cloud-computing-fundamentals/
  recommended_quests:
  - /quests/codex/sky-citadel/
  - /quests/1000/infrastructure-as-code/
  unlocks_quests:
  - /quests/1001/sky-citadel-02-the-walled-roads/
rewards:
  badges:
  - 📜 Charter Keeper — governed a resource group as code and proved it with a refused deployment
  skills_unlocked:
  - 🧭 Azure resource hierarchy and scope
  - 🔐 Azure RBAC and Entra ID groups
  - ⚖️ Azure Policy assignments and effects
  - 💰 Budgets, tags and resource locks
  progression_points: 100
validation_criteria:
  completion_requirements:
  - governance.bicep deployed to a lab resource group
  - Two deployments refused by policy, with the refusals saved
  - The lab resource group deleted at the end
  skill_demonstrations:
  - Can assign a role to a group at the narrowest useful scope
  - Can assign a built-in policy with parameters from Bicep
  knowledge_checks:
  - Explains the difference between Entra roles and Azure roles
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
*Every realm that lasts was chartered before it was built. Somebody wrote down who may enter, who may build, where castles may stand, and who pays for them, and then made those laws enforce themselves at the gate. Realms that skip this step still get laws. They just learn them one outage, one leaked key and one surprise invoice at a time.*

*In this first chapter of [The Sky Citadel](/quests/codex/sky-citadel/), you write the Charter (Azure's governance layer) as code. Then you try to break it, and keep the refusal as proof that it holds. This is the largest slice of the AZ-104 exam, and the foundation for every design in AZ-305.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Map the hierarchy** — tenant, management groups, subscriptions, resource groups and resources, and how rules flow down it
- [ ] **Grant access the narrow way** — an Entra ID group with a role at resource-group scope, plus a custom role
- [ ] **Tell the two role systems apart** — Entra roles for the directory, Azure roles for resources
- [ ] **Write the Charter in Bicep** — allowed regions, a required tag, a budget with alerts, and a delete lock
- [ ] **Prove it** — two deployments refused by policy, captured in a charter report
- [ ] **Leave no trace** — remove the lock on purpose and delete everything you built

## 🗺️ Quest Prerequisites

- **[The Sky Citadel](/quests/codex/sky-citadel/)** — read the campaign hub and its War Chest rules first
- **[Cloud Computing Fundamentals](/quests/1000/cloud-computing-fundamentals/)** — subscriptions, regions and shared responsibility
- **The Owner role on a subscription** — you will assign roles and policies, which Contributor cannot do
- **An email address** — the budget alerts go there

## 🌍 Choose Your Adventure Platform

*You need the Azure CLI 2.60 or newer and the Bicep CLI. Pick your forge.*

### 🍎 macOS

```bash
brew update && brew install azure-cli
az bicep install
az login                 # opens a browser to sign in
az version               # confirm the CLI version
```

### 🪟 Windows

```powershell
winget install --exact --id Microsoft.AzureCLI
# Close and reopen the terminal so PATH updates, then:
az bicep install
az login
az version
```

The lab scripts below are Bash. Run them in WSL (`wsl --install` gives you Ubuntu) or in Cloud Shell. The `az` commands are identical in PowerShell; only the variable syntax changes (`$RG = "rg-citadel-charter"` instead of `RG=rg-citadel-charter`).

### 🐧 Linux

```bash
# Debian and Ubuntu. For other distributions, see the Azure CLI install docs.
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash
az bicep install
az login --use-device-code   # handy on a headless machine
az version
```

### ☁️ Cloud

Open [Azure Cloud Shell](https://shell.azure.com), choose **Bash**, and skip the install. The CLI and Bicep are already there and you are already signed in.

Whichever forge you chose, confirm the subscription you are about to govern. Every command in this campaign runs against the **current** subscription:

```bash
az account list --output table
az account set --subscription "<your subscription name or id>"
az account show --query "{name:name, id:id, tenant:tenantId, you:user.name}" --output table
```

## 🧙‍♂️ Chapter 1: Map the Realm Before You Rule It

### ⚔️ Skills You'll Forge

- Reading the Azure resource hierarchy
- Predicting where a rule applies from its **scope**

Every Azure rule (a role assignment, a policy, a lock, a budget) is attached at a **scope**, and everything below that scope inherits it. Learn this one diagram and half the exam questions about "where should you assign X?" answer themselves.

```mermaid
flowchart TB
    T[🏛️ Microsoft Entra tenant<br/>identities live here] --> R[Tenant root management group]
    R --> MG1[Management group: Platform]
    R --> MG2[Management group: Landing zones]
    MG2 --> S1[Subscription: erp-prod<br/>billing + scale boundary]
    MG2 --> S2[Subscription: erp-dev]
    S1 --> RG1[Resource group: rg-erp-app<br/>lifecycle boundary]
    S1 --> RG2[Resource group: rg-erp-data]
    RG1 --> X1[Container app]
    RG2 --> X2[PostgreSQL server]
```

| Scope | What it is for | Facts the exam likes |
|---|---|---|
| **Entra tenant** | The directory of users, groups and apps | One tenant trusts many subscriptions; a subscription trusts exactly one tenant |
| **Management group** | Grouping subscriptions so they share rules | Up to six levels deep below the root; rules inherit downward |
| **Subscription** | A billing, quota and access boundary | Many orgs split prod and non-prod by subscription |
| **Resource group** | Resources that live and die together | A resource lives in exactly one group; deleting the group deletes them all |
| **Resource** | The thing itself | The narrowest scope you can assign to |

Look at your own realm:

```bash
# Management groups (may be empty, or need permissions, in a personal tenant)
az account management-group list --output table

# Your subscription and its resource groups
az account show --output table
az group list --query "[].{name:name, location:location}" --output table
```

### 🔍 Knowledge Check

- [ ] Where would you assign a rule that must hold for every subscription in the company?
- [ ] Why do teams usually put prod and dev in separate subscriptions rather than separate resource groups?
- [ ] What happens to the resources inside a resource group when you delete the group?

## 🧙‍♂️ Chapter 2: Two Kinds of Keys — Entra Roles and Azure Roles

### ⚔️ Skills You'll Forge

- Assigning an Azure role to a group at resource-group scope
- Reading what a role actually permits
- Writing a custom role

Azure has **two separate role systems**, and the exam tests whether you know which one a scenario needs:

| | Microsoft Entra roles | Azure roles (Azure RBAC) |
|---|---|---|
| **Controls** | The directory: users, groups, app registrations, licenses | Azure resources: VMs, networks, databases |
| **Examples** | Global Administrator, User Administrator | Owner, Contributor, Reader, User Access Administrator |
| **Scope** | The tenant, or an administrative unit | Management group, subscription, resource group, resource |

An Azure role assignment has three parts: **who** (a security principal: user, group, service principal or managed identity), **what** (a role definition, which is a list of allowed actions), and **where** (a scope). Assignments are additive: your effective permissions are the union of every role you hold at every scope above the resource.

Start the lab by creating a resource group with tags:

```bash
# Lab variables. Re-run this block if you open a new terminal.
LOCATION=centralus
RG=rg-citadel-charter
ALERT_EMAIL="you@example.com"     # change this to your own address

# Start your realm's ledger: later chapters read their settings from this file.
# It holds names, never secrets.
echo "LOCATION=$LOCATION" >> ~/citadel.env
echo "ALERT_EMAIL=$ALERT_EMAIL" >> ~/citadel.env

az group create --name "$RG" --location "$LOCATION" \
  --tags cost-center=learning env=lab owner=citadel-quest
RG_ID=$(az group show --name "$RG" --query id --output tsv)
```

Grant a group read access at the narrowest useful scope. Assign roles to **groups**, not people: when someone changes jobs, you change one membership instead of hunting their assignments across a realm.

```bash
# An Entra security group (directory object, so this is Entra's side)
GROUP_ID=$(az ad group create --display-name citadel-readers \
  --mail-nickname citadel-readers --query id --output tsv)

# An Azure role assignment (resource side): group + role + scope
az role assignment create \
  --assignee-object-id "$GROUP_ID" \
  --assignee-principal-type Group \
  --role Reader \
  --scope "$RG_ID"

az role assignment list --resource-group "$RG" --output table
```

If `az ad group create` is refused, your tenant restricts group creation. Ask an administrator, or skip to the custom role below; the rest of the chapter does not need the group.

Now read what a role really allows. **Contributor** can build anything but cannot grant access; **Owner** can do both. That single difference decides many exam answers:

```bash
az role definition list --name Contributor \
  --query "[0].permissions[0].{actions:actions, notActions:notActions}" --output json
```

Built-in roles too broad? Write your own. This custom role lets an operator start and restart VMs and nothing else:

```bash
SUB_ID=$(az account show --query id --output tsv)
cat > vm-operator.json <<EOF
{
  "Name": "Citadel VM Operator",
  "Description": "Can read, start and restart virtual machines. Nothing else.",
  "Actions": [
    "Microsoft.Compute/virtualMachines/read",
    "Microsoft.Compute/virtualMachines/start/action",
    "Microsoft.Compute/virtualMachines/restart/action"
  ],
  "NotActions": [],
  "AssignableScopes": ["/subscriptions/$SUB_ID"]
}
EOF
az role definition create --role-definition @vm-operator.json
```

Applications get identities too. A **managed identity** is an identity Azure creates and rotates for a resource, so your code never holds a password. You will give one to a container in Chapter III and to a Key Vault reader in Chapter V.

### 🔍 Knowledge Check

- [ ] A colleague must reset user passwords but must not touch any VM. Entra role or Azure role?
- [ ] Why is Contributor not enough to complete this chapter?
- [ ] Why assign roles to groups instead of to individual users?

## 🧙‍♂️ Chapter 3: Write the Charter in Bicep

### ⚔️ Skills You'll Forge

- Assigning built-in Azure Policy definitions with parameters
- Creating a budget with actual and forecast alerts
- Protecting a resource group with a delete lock

RBAC answers **who** may act. **Azure Policy** answers **what state resources may be in**, whoever creates them. Even an Owner cannot deploy to a region the policy forbids. Each policy has an **effect**:

| Effect | What it does | Typical use |
|---|---|---|
| `Deny` | Refuses the request | Allowed regions, forbidden SKUs |
| `Audit` | Allows it, flags it as non-compliant | Rolling out a new rule safely |
| `Modify` | Adds or changes tags or properties | Inherit a tag from the resource group |
| `Append` | Adds fields to the request | Add a default setting |
| `DeployIfNotExists` | Deploys a companion resource | Send diagnostic logs to a workspace |
| `AuditIfNotExists` | Flags a missing companion resource | Report VMs without backup |
| `Disabled` | Turns the rule off | Temporary exemption of a whole assignment |

Group related policies into an **initiative** (a policy set) and assign it once. You will build one in Chapter V.

Save this as `governance.bicep`. It assigns two built-in policies by their fixed IDs, creates a budget with three alarms, and locks the resource group against deletion:

```bicep
// governance.bicep: the Charter for one resource group.
// Deploy with: az deployment group create -g <rg> -f governance.bicep -p alertEmail=you@example.com
targetScope = 'resourceGroup'

@description('Regions this resource group may deploy into.')
param allowedLocations array = [
  'centralus'
  'eastus2'
]

@description('The tag every resource must carry.')
param requiredTagName string = 'cost-center'

@description('Monthly lab budget in your billing currency.')
param monthlyBudget int = 30

@description('Who hears the budget alarms.')
param alertEmail string

@description('First day of the current month; budgets must start on the 1st.')
param budgetStartDate string = utcNow('yyyy-MM-01')

// Built-in policy definitions are tenant-level resources with fixed IDs.
var allowedLocationsPolicy = tenantResourceId('Microsoft.Authorization/policyDefinitions', 'e56962a6-4747-49cd-b67b-bf8b01975c4c')
var requireTagPolicy = tenantResourceId('Microsoft.Authorization/policyDefinitions', '871b6d14-10aa-478d-b590-94f262ecfa99')

resource allowedLocationsAssignment 'Microsoft.Authorization/policyAssignments@2024-04-01' = {
  name: 'charter-allowed-locations'
  properties: {
    displayName: 'Charter: allowed locations'
    policyDefinitionId: allowedLocationsPolicy
    parameters: {
      listOfAllowedLocations: {
        value: allowedLocations
      }
    }
    nonComplianceMessages: [
      {
        message: 'The Charter allows only these regions: ${join(allowedLocations, ', ')}.'
      }
    ]
  }
}

resource requireTagAssignment 'Microsoft.Authorization/policyAssignments@2024-04-01' = {
  name: 'charter-require-${requiredTagName}'
  properties: {
    displayName: 'Charter: require ${requiredTagName} tag'
    policyDefinitionId: requireTagPolicy
    parameters: {
      tagName: {
        value: requiredTagName
      }
    }
    nonComplianceMessages: [
      {
        message: 'Every resource needs a ${requiredTagName} tag so its cost has an owner.'
      }
    ]
  }
}

resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'charter-monthly-budget'
  properties: {
    category: 'Cost'
    amount: monthlyBudget
    timeGrain: 'Monthly'
    timePeriod: {
      startDate: budgetStartDate
    }
    notifications: {
      actual50: {
        enabled: true
        operator: 'GreaterThanOrEqualTo'
        threshold: 50
        thresholdType: 'Actual'
        contactEmails: [
          alertEmail
        ]
      }
      actual80: {
        enabled: true
        operator: 'GreaterThanOrEqualTo'
        threshold: 80
        thresholdType: 'Actual'
        contactEmails: [
          alertEmail
        ]
      }
      forecast100: {
        enabled: true
        operator: 'GreaterThanOrEqualTo'
        threshold: 100
        thresholdType: 'Forecasted'
        contactEmails: [
          alertEmail
        ]
      }
    }
  }
}

resource noDelete 'Microsoft.Authorization/locks@2020-05-01' = {
  name: 'charter-no-delete'
  properties: {
    level: 'CanNotDelete'
    notes: 'The Charter: remove this lock on purpose, never by accident.'
  }
}

output assignments array = [
  allowedLocationsAssignment.id
  requireTagAssignment.id
]
```

Preview it, then deploy it:

```bash
# What would change? Nothing is deployed by what-if.
az deployment group what-if --resource-group "$RG" \
  --template-file governance.bicep --parameters alertEmail="$ALERT_EMAIL"

az deployment group create --resource-group "$RG" \
  --template-file governance.bicep --parameters alertEmail="$ALERT_EMAIL" \
  --query "properties.provisioningState" --output tsv
```

A new policy assignment can take up to about 30 minutes to start enforcing. Take a break. The Charter is drying.

Two things trip up new keepers of the Charter:

- **Tags do not inherit.** A tag on a resource group does not appear on the resources inside it. The built-in policy *Inherit a tag from the resource group* (a `Modify` effect) fixes that.
- **Budgets alarm; they never stop anything.** When the 80% email arrives, you act. If you need a hard stop, you automate it yourself with an action group and a runbook.

![The Azure portal's budget alert settings: an alert at 90% of actual spend and one at 100% of forecast spend, with an email recipient, beside a monthly cost chart with the budget line](/assets/images/quests/1000/sky-citadel-01-the-charter-of-the-realm/budget-alert.png)

*Budget alerts in the Azure portal: thresholds on actual and forecast spend, each sent to a named recipient. Microsoft's example uses 90% actual and 100% forecast; your Bicep declared 50% and 80% actual plus 100% forecast, and you'll know it worked when the same rows appear on your budget's **Alert conditions** tab. Alerts only; nothing is stopped. Image: Microsoft, from [Tutorial - Create and manage budgets](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

### 🔍 Knowledge Check

- [ ] Why can an Owner still be refused by Azure Policy?
- [ ] You want to measure how many resources lack a tag without blocking anyone yet. Which effect?
- [ ] What does the `ReadOnly` lock block that `CanNotDelete` allows?

## 🧙‍♂️ Chapter 4: Test the Charter

### ⚔️ Skills You'll Forge

- Proving a control works by trying to break it
- Reading refusals and the activity log

A rule you have never seen refuse anything is a rumor. Try to break your Charter twice, then keep within it once:

```bash
SA="stcharter$RANDOM"   # storage account names: 3-24 lowercase letters and digits

# 1. Wrong region. Expect: RequestDisallowedByPolicy
az storage account create --name "${SA}a" --resource-group "$RG" \
  --location westeurope --sku Standard_LRS --tags cost-center=learning \
  2>&1 | tee refusal-region.txt

# 2. Missing tag. Expect: RequestDisallowedByPolicy
az storage account create --name "${SA}b" --resource-group "$RG" \
  --location "$LOCATION" --sku Standard_LRS \
  2>&1 | tee refusal-tag.txt

# 3. Inside the Charter. Expect: success
az storage account create --name "${SA}c" --resource-group "$RG" \
  --location "$LOCATION" --sku Standard_LRS --tags cost-center=learning \
  --query provisioningState --output tsv
```

The refusal carries your `nonComplianceMessages` text, so the person refused learns *why*. Now look at the record. The activity log keeps every control-plane request, allowed or not:

```bash
az monitor activity-log list --resource-group "$RG" --offset 1h \
  --query "[?contains(operationName.value, 'storageAccounts') || contains(operationName.value, 'policies')].{op:operationName.value, status:status.value, by:caller}" \
  --output table
```

Ask Policy for its verdict on what already exists. Compliance scans run on their own schedule, so start one and give it a few minutes:

```bash
az provider register --namespace Microsoft.PolicyInsights --wait   # once per subscription
az policy state trigger-scan --resource-group "$RG" --no-wait
az policy state summarize --resource-group "$RG" \
  --query "results.{nonCompliantResources:nonCompliantResources, nonCompliantPolicies:nonCompliantPolicies}"
```

![The Azure Policy compliance page: overall resource compliance percentage, a donut chart of compliant and non-compliant resources, and a list of assignments with their compliance state](/assets/images/quests/1000/sky-citadel-01-the-charter-of-the-realm/policy-compliance.png)

*The same verdict in the portal: Azure Policy's compliance page, by assignment. Image: Microsoft, from [Get policy compliance data](https://learn.microsoft.com/azure/governance/policy/how-to/get-compliance-data), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

Finally, try to delete the storage account that you were allowed to create:

```bash
az storage account delete --name "${SA}c" --resource-group "$RG" --yes
# Expect: ScopeLocked. The lock protects the realm from you, too.
```

### 🔍 Knowledge Check

- [ ] Which of the three storage accounts exists, and why did the other two fail?
- [ ] Where would you look to find out who tried to deploy outside the Charter last week?
- [ ] Why does the lock refuse even you, an Owner?

## 🎮 Implementation Challenge: The Charter Stone

**Objective:** Leave behind proof that your Charter holds, then leave no resources behind.

Write `charter-report.md` in your capstone repository (create `azure-enterprise-architecture` on GitHub now; it grows through all eight chapters). It must contain:

```markdown
# Charter report

- Subscription scope tested: <name only, never the id>
- Policies assigned: allowed locations (centralus, eastus2), require cost-center tag
- Budget: 30 per month, alarms at 50% and 80% actual, 100% forecast
- Lock: CanNotDelete on the lab resource group

## Evidence
- Region refusal: <paste the error code and message from refusal-region.txt>
- Tag refusal: <paste the error code and message from refusal-tag.txt>
- Lock refusal: <paste the ScopeLocked message>

## What I would change for production
- <one paragraph: which of these rules belongs at management-group scope instead, and why>
```

**Success Criteria:**

- [ ] `governance.bicep` compiles (`az bicep build --file governance.bicep`) and deploys
- [ ] Two policy refusals and one lock refusal are recorded in the report
- [ ] The report contains no subscription IDs, tenant IDs or keys
- [ ] The cleanup below has run and `az group exists --name "$RG"` prints `false`

### 🧹 Cleanup: Lift the Lock on Purpose

```bash
az lock delete --name charter-no-delete --resource-group "$RG"
az group delete --name "$RG" --yes --no-wait
az role definition delete --name "Citadel VM Operator"
az ad group delete --group citadel-readers
# A few minutes later. Expect: false (the realm is gone, so the bill is too)
az group exists --name "$RG"
```

## ⚔️ Exam Corner: AZ-104 Identity and Governance

<details markdown="1">
<summary>1. A team must be prevented from creating public IP addresses in any subscription under the "Corp" management group. What do you use, and where do you assign it?</summary>

An Azure Policy with the `Deny` effect (the built-in *Not allowed resource types*, listing public IP addresses), assigned at the Corp management group so every subscription below inherits it. RBAC cannot express "anyone except this resource type" cleanly, and a lock does not block creation.
</details>

<details markdown="1">
<summary>2. An auditor needs to read every resource in one subscription and change nothing. Which built-in role, at which scope?</summary>

**Reader** at the subscription scope, ideally assigned to an auditors group.
</details>

<details markdown="1">
<summary>3. A Contributor runs a pipeline that must create role assignments. It fails. Why, and what is the least-privilege fix?</summary>

Contributor excludes `Microsoft.Authorization/*/Write`. Grant **Role Based Access Control Administrator** (or User Access Administrator) at the narrowest scope the pipeline needs, ideally with a condition that limits which roles it may assign.
</details>

## 🔍 Quest Network

```mermaid
graph LR
    CCF[Cloud Computing Fundamentals] --> C1[📜 I · Charter of the Realm]
    Hub[🏰 The Sky Citadel] --> C1
    C1 --> C2[🏹 II · Walled Roads]
```

## 🏆 Quest Rewards & Achievements

- 📜 **Charter Keeper** — governed a resource group as code and proved it with a refused deployment
- ⚡ **Skills unlocked:** resource hierarchy and scope, Entra groups, Azure RBAC and custom roles, Azure Policy effects, budgets, tags and locks
- 🧾 **Portfolio:** `charter-report.md` and `governance.bicep` in your capstone repository

## 🗺️ Next Steps in Your Journey

- 🏹 **Next chapter:** [The Walled Roads: Azure Virtual Networking](/quests/1001/sky-citadel-02-the-walled-roads/)
- 🏰 **Campaign hub:** [The Sky Citadel](/quests/codex/sky-citadel/)
- 🔑 **Related:** [Secrets Management](/quests/0101/secrets-management/) for the keys your pipelines carry

## 📚 Resources

- [What is Azure RBAC?](https://learn.microsoft.com/azure/role-based-access-control/overview) — principals, role definitions and scope
- [Azure Policy definition structure: effects](https://learn.microsoft.com/azure/governance/policy/concepts/effect-basics) — every effect and its evaluation order
- [Azure Policy built-in definitions](https://learn.microsoft.com/azure/governance/policy/samples/built-in-policies) — the IDs used in `governance.bicep`
- [Management groups](https://learn.microsoft.com/azure/governance/management-groups/overview) — hierarchy limits and inheritance
- [Lock resources](https://learn.microsoft.com/azure/azure-resource-manager/management/lock-resources) — what `CanNotDelete` and `ReadOnly` block
- [Create and manage budgets](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets) — alerts, thresholds and forecasts

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Sky Citadel — Azure Solutions Architect Expert]] **Level hub:** [[Level 1000 (8) - Cloud Computing Fundamentals]] **Previous:** none — first chapter **Next:** [[The Walled Roads: Azure Virtual Networking]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Prerequisites:** [[Cloud Computing Fundamentals: IaaS, PaaS, and SaaS Explained]] **Recommended:** [[Epic Quest: The Sky Citadel — Azure Solutions Architect Expert]] · [[Infrastructure as Code: Terraform Fundamentals and State]] **Unlocks:** [[The Walled Roads: Azure Virtual Networking]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
