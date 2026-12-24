---
title: 'The Walled Roads: Azure Virtual Networking'
description: 'Build an Azure hub-and-spoke network in Bicep: plan CIDR ranges, filter traffic with NSGs, test peering and reach storage over a private endpoint'
excerpt: 'Chapter II of The Sky Citadel: hub-and-spoke networking, traced hop by hop.'
date: '2026-12-13T00:00:00.000Z'
lastmod: '2026-12-18T00:00:00.000Z'
level: '1001'
difficulty: 🔴 Hard
estimated_time: 8-10 hours
primary_technology: azure
quest_type: main_quest
quest_series: The Sky Citadel
quest_line: The Sky Citadel
quest_arc: The Administrator's Oath
skill_focus: cloud
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/1001/sky-citadel-02-the-walled-roads/
fmContentType: quest
layout: quest
draft: false
comments: true
mermaid: true
categories:
- Quests
- Cloud
- Azure
- Networking
tags:
- '1001'
- azure
- az-104
- networking
- hub-and-spoke
- private-endpoint
- main_quest
- hands-on
- gamified-learning
keywords:
  primary:
  - '1001'
  - azure-virtual-network
  - hub-and-spoke
  - az-104
  secondary:
  - network-security-group
  - vnet-peering
  - private-endpoint
  - private-dns
  - cidr
  - gamified-learning
prerequisites:
  knowledge_requirements:
  - Has completed Chapter I of The Sky Citadel
  - Knows what an IP address and a subnet mask are
  system_requirements:
  - An Azure subscription where you hold the Owner role
  - The Azure CLI with Bicep, and Python 3, or Azure Cloud Shell
quest_dependencies:
  required_quests: []
  recommended_quests:
  - /quests/1000/sky-citadel-01-the-charter-of-the-realm/
  unlocks_quests:
  - /quests/1010/sky-citadel-03-the-forge-and-the-vault/
rewards:
  badges:
  - 🏹 Road Warden — traced traffic through a hub and spokes and proved where it cannot go
  skills_unlocked:
  - 🧮 CIDR planning for Azure
  - 🛣️ VNet peering and hub-and-spoke topology
  - 🛡️ NSG rules and IP flow verification
  - 🔒 Private endpoints and private DNS zones
  progression_points: 120
validation_criteria:
  completion_requirements:
  - carve.py passes on your own address plan
  - Ping evidence that a spoke reaches the hub but not the other spoke
  - nslookup evidence that a storage account resolves to a private IP inside the VNet
  skill_demonstrations:
  - Can read an effective route table and an IP flow verdict
  - Can explain why a private endpoint needs a private DNS zone
  knowledge_checks:
  - Explains why VNet peering is not transitive
  - Chooses between Load Balancer, Application Gateway and Front Door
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
*A castle with no roads starves. A castle with roads everywhere is overrun. The Rangers of the realm (network engineers) know that the craft is in the walls between the roads: which traveler may pass which gate, which road leads nowhere, and which name on the signpost really points to which door. Today you become one. You will build roads, then prove where they do **not** go, which is the half most travelers never test.*

*This is Chapter II of [The Sky Citadel](/quests/codex/sky-citadel/). Networking is about 15–20% of AZ-104 and runs through every AZ-305 design. It is also where the realm's most confusing outages hide. Chapter II sits at Level 1001; the campaign uses the level number for progression, so the topic differs from that level hub's Kubernetes theme.*

## 🎯 Quest Objectives

By the end of this chapter you will:

- [ ] **Plan an address space** — and let a script catch overlaps before Azure does
- [ ] **Build a hub and two spokes** — in Bicep, with peering in both directions
- [ ] **Filter with NSGs** — and get Azure's own verdict on a packet with IP flow verify
- [ ] **Prove non-transitivity** — a spoke reaches the hub but not its sibling, with route-table evidence
- [ ] **Go private** — reach a storage account through a private endpoint, resolved by a private DNS zone
- [ ] **Choose the right gate** — Load Balancer, Application Gateway, Front Door, VPN or ExpressRoute, for a stated need

## 🗺️ Quest Prerequisites

- **[Chapter I: The Charter of the Realm](/quests/1000/sky-citadel-01-the-charter-of-the-realm/)** — you will reuse its habits: tags, `what-if`, cleanup
- **Subnet basics** — `/24` means 256 addresses. If that is new, read any CIDR primer first.
- **Python 3** — to run the address planner. Cloud Shell has it.
- **About USD 1–2 of lab spend** — three tiny VMs for an hour or two. Delete them at the end.

## 🌍 Choose Your Adventure Platform

*The lab is Bash plus the Azure CLI. Set it up as in Chapter I.*

### 🍎 macOS

```bash
brew install azure-cli python@3
az login && az bicep install
```

### 🪟 Windows

```powershell
# The lab scripts are Bash: use WSL or Cloud Shell
wsl --install
```

### 🐧 Linux

```bash
python3 --version   # 3.9 or newer
az version
```

### ☁️ Cloud

Open [Azure Cloud Shell](https://shell.azure.com) in **Bash**. Everything this chapter needs is installed.

## 🧙‍♂️ Chapter 1: Plan the Roads on Paper

### ⚔️ Skills You'll Forge

- Sizing VNets and subnets in CIDR
- Reserving room for Azure's special subnets
- Catching overlaps before they become outages

Address space is the one decision that is painful to change later. Peered networks cannot overlap, and neither can the networks on the far side of your VPN. Plan for on-premises, every spoke you expect, and the special subnets Azure insists on naming itself:

| Special subnet | Holds | Size |
|---|---|---|
| `GatewaySubnet` | VPN or ExpressRoute gateway | `/27` or larger recommended |
| `AzureFirewallSubnet` | Azure Firewall | `/26` |
| `AzureBastionSubnet` | Azure Bastion | `/26` or larger |

Azure also keeps **five addresses in every subnet** (the network address, the default gateway, two for DNS, and the broadcast address), so a `/24` gives you 251 usable addresses, not 254.

Save this as `carve.py`. It is your address plan as data, checked before anything is built:

```python
#!/usr/bin/env python3
"""carve.py: check an Azure address plan before you build it.

Fails (exit 1) if a subnet falls outside its VNet, if any two ranges
overlap (including on-premises), or if a special subnet is too small.
"""
import ipaddress
import sys

PLAN = {
    "on-premises": {"prefix": "192.168.0.0/16", "subnets": {}},
    "vnet-hub": {
        "prefix": "10.0.0.0/22",
        "subnets": {
            "GatewaySubnet": "10.0.0.0/27",
            "AzureFirewallSubnet": "10.0.0.64/26",
            "AzureBastionSubnet": "10.0.0.128/26",
            "shared": "10.0.1.0/24",
        },
    },
    "vnet-spoke-erp": {
        "prefix": "10.1.0.0/22",
        "subnets": {"app": "10.1.0.0/24", "data": "10.1.1.0/24", "endpoints": "10.1.2.0/24"},
    },
    "vnet-spoke-mes": {"prefix": "10.2.0.0/22", "subnets": {"app": "10.2.0.0/24"}},
}

# Smallest prefix Azure accepts (or recommends) for its special subnets.
MIN_PREFIX = {"GatewaySubnet": 27, "AzureFirewallSubnet": 26, "AzureBastionSubnet": 26}
AZURE_RESERVED = 5  # network, gateway, two DNS, broadcast: Azure keeps 5 per subnet


def main() -> int:
    errors = []
    vnets = {name: ipaddress.ip_network(v["prefix"]) for name, v in PLAN.items()}

    names = list(vnets)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if vnets[a].overlaps(vnets[b]):
                errors.append(f"{a} {vnets[a]} overlaps {b} {vnets[b]}")

    for vnet_name, spec in PLAN.items():
        seen = []
        for sub_name, cidr in spec["subnets"].items():
            net = ipaddress.ip_network(cidr)
            if not net.subnet_of(vnets[vnet_name]):
                errors.append(f"{vnet_name}/{sub_name} {net} is outside {vnets[vnet_name]}")
            for other_name, other in seen:
                if net.overlaps(other):
                    errors.append(f"{vnet_name}/{sub_name} overlaps {other_name}")
            if sub_name in MIN_PREFIX and net.prefixlen > MIN_PREFIX[sub_name]:
                errors.append(f"{sub_name} must be /{MIN_PREFIX[sub_name]} or larger, got /{net.prefixlen}")
            usable = net.num_addresses - AZURE_RESERVED
            print(f"{vnet_name:16} {sub_name:20} {str(net):16} {usable:5} usable")
            seen.append((sub_name, net))

    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    print("plan OK" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
```

```bash
python3 carve.py
# Change vnet-spoke-mes to 10.1.0.0/22 and run it again: watch it refuse.
```

### 🔍 Knowledge Check

- [ ] Why must the hub and spokes avoid the on-premises range, even before a VPN exists?
- [ ] How many usable addresses does a `/26` give you in Azure?
- [ ] What breaks if two peered VNets share an address range?

## 🧙‍♂️ Chapter 2: Raise the Hub and Spokes

### ⚔️ Skills You'll Forge

- Declaring VNets, subnets and NSGs in Bicep
- Peering in both directions
- Reading peering state

**Hub and spoke** is the realm's most common pattern. Shared services (the firewall, the VPN gateway, Bastion, DNS) live once in the hub. Each workload gets its own spoke, peered to the hub, so teams stay isolated and pay for shared plumbing once.

```mermaid
flowchart LR
    OP[🏢 On-premises<br/>192.168.0.0/16] -. VPN or ExpressRoute .- H
    subgraph H[vnet-hub 10.0.0.0/22]
        B[Bastion] 
        S[shared]
    end
    H -- peering --- E[vnet-spoke-erp<br/>10.1.0.0/22]
    H -- peering --- M[vnet-spoke-mes<br/>10.2.0.0/22]
    E -. no route .- M
```

Save this as `hub-spoke.bicep`. The NSG lets only the Bastion subnet reach SSH in the app subnets. The template builds only the subnets this lab uses; the gateway and firewall subnets stay reserved in `carve.py`'s plan until a design needs them:

```bicep
// hub-spoke.bicep: one hub, two spokes, peered both ways.
// Deploy with: az deployment group create -g <rg> -f hub-spoke.bicep
param location string = resourceGroup().location

var hub = {
  name: 'vnet-hub'
  prefix: '10.0.0.0/22'
  subnets: [
    { name: 'AzureBastionSubnet', prefix: '10.0.0.128/26', nsg: false }
    { name: 'shared', prefix: '10.0.1.0/24', nsg: false }
  ]
}

var spokes = [
  {
    name: 'vnet-spoke-erp'
    prefix: '10.1.0.0/22'
    subnets: [
      { name: 'app', prefix: '10.1.0.0/24', nsg: true }
      { name: 'data', prefix: '10.1.1.0/24', nsg: false }
      { name: 'endpoints', prefix: '10.1.2.0/24', nsg: false }
    ]
  }
  {
    name: 'vnet-spoke-mes'
    prefix: '10.2.0.0/22'
    subnets: [
      { name: 'app', prefix: '10.2.0.0/24', nsg: true }
    ]
  }
]

// Only the bastion subnet in the hub may knock on SSH in an app subnet.
resource nsgApp 'Microsoft.Network/networkSecurityGroups@2024-05-01' = {
  name: 'nsg-app'
  location: location
  tags: { 'cost-center': 'learning' }
  properties: {
    securityRules: [
      {
        name: 'allow-ssh-from-bastion'
        properties: {
          priority: 100
          direction: 'Inbound'
          access: 'Allow'
          protocol: 'Tcp'
          sourceAddressPrefix: '10.0.0.128/26'
          sourcePortRange: '*'
          destinationAddressPrefix: '*'
          destinationPortRange: '22'
        }
      }
      {
        name: 'deny-ssh-from-anywhere-else'
        properties: {
          priority: 200
          direction: 'Inbound'
          access: 'Deny'
          protocol: 'Tcp'
          sourceAddressPrefix: '*'
          sourcePortRange: '*'
          destinationAddressPrefix: '*'
          destinationPortRange: '22'
        }
      }
    ]
  }
}

resource hubVnet 'Microsoft.Network/virtualNetworks@2024-05-01' = {
  name: hub.name
  location: location
  tags: { 'cost-center': 'learning' }
  properties: {
    addressSpace: { addressPrefixes: [ hub.prefix ] }
    subnets: [for s in hub.subnets: {
      name: s.name
      properties: { addressPrefix: s.prefix }
    }]
  }
}

resource spokeVnets 'Microsoft.Network/virtualNetworks@2024-05-01' = [for spoke in spokes: {
  name: spoke.name
  location: location
  tags: { 'cost-center': 'learning' }
  properties: {
    addressSpace: { addressPrefixes: [ spoke.prefix ] }
    subnets: [for s in spoke.subnets: {
      name: s.name
      properties: {
        addressPrefix: s.prefix
        networkSecurityGroup: s.nsg ? { id: nsgApp.id } : null
      }
    }]
  }
}]

// Peerings are one-way links. Each pair needs both directions.
// batchSize(1) avoids two peering writes racing on the hub at once.
@batchSize(1)
resource hubToSpoke 'Microsoft.Network/virtualNetworks/virtualNetworkPeerings@2024-05-01' = [for (spoke, i) in spokes: {
  parent: hubVnet
  name: 'hub-to-${spoke.name}'
  properties: {
    remoteVirtualNetwork: { id: spokeVnets[i].id }
    allowVirtualNetworkAccess: true
    allowForwardedTraffic: true
    allowGatewayTransit: false // true once the hub has a VPN or ExpressRoute gateway
    useRemoteGateways: false
  }
}]

@batchSize(1)
resource spokeToHub 'Microsoft.Network/virtualNetworks/virtualNetworkPeerings@2024-05-01' = [for (spoke, i) in spokes: {
  parent: spokeVnets[i]
  name: '${spoke.name}-to-hub'
  properties: {
    remoteVirtualNetwork: { id: hubVnet.id }
    allowVirtualNetworkAccess: true
    allowForwardedTraffic: true
    allowGatewayTransit: false
    useRemoteGateways: false // true to borrow the hub's gateway
  }
}]

output vnetIds array = [for (spoke, i) in spokes: spokeVnets[i].id]
```

Deploy it:

```bash
LOCATION=centralus
RG=rg-citadel-roads
az group create --name "$RG" --location "$LOCATION" --tags cost-center=learning env=lab

az deployment group create --resource-group "$RG" --template-file hub-spoke.bicep \
  --query "properties.provisioningState" --output tsv

az network vnet peering list --resource-group "$RG" --vnet-name vnet-hub \
  --query "[].{name:name, state:peeringState, sync:peeringSyncLevel}" --output table
# Both peerings should read Connected and FullyInSync.
```

**Since March 31, 2026, subnets in newly created virtual networks are private by default.** A VM with no public IP gets no implicit route to the internet. That is safer, but plan an explicit way out (a NAT gateway, or a firewall in the hub) before a workload needs to download updates.

### 🔍 Knowledge Check

- [ ] Why does every peering need two halves?
- [ ] Which setting would let the spokes use a VPN gateway that lives in the hub?
- [ ] Why might `@batchSize(1)` matter on the peering loops?

## 🧙‍♂️ Chapter 3: Prove Where the Roads Do Not Go

### ⚔️ Skills You'll Forge

- Testing reachability from inside a VNet without a public IP
- Reading effective routes and IP flow verdicts

Place one tiny VM in the hub and one in each spoke. None gets a public IP. You will command them through the VM agent with **run command**, so no SSH port ever opens:

```bash
for spec in "vm-hub vnet-hub shared" "vm-erp vnet-spoke-erp app" "vm-mes vnet-spoke-mes app"; do
  set -- $spec
  az vm create --resource-group "$RG" --name "$1" --vnet-name "$2" --subnet "$3" \
    --image Ubuntu2204 --size Standard_B1s --admin-username azureuser \
    --generate-ssh-keys --public-ip-address "" --nsg "" \
    --tags cost-center=learning --no-wait
done
az vm wait --resource-group "$RG" --name vm-mes --created
az vm wait --resource-group "$RG" --name vm-erp --created
az vm wait --resource-group "$RG" --name vm-hub --created

HUB_IP=$(az vm show -d --resource-group "$RG" --name vm-hub --query privateIps --output tsv)
ERP_IP=$(az vm show -d --resource-group "$RG" --name vm-erp --query privateIps --output tsv)
MES_IP=$(az vm show -d --resource-group "$RG" --name vm-mes --query privateIps --output tsv)
echo "hub=$HUB_IP erp=$ERP_IP mes=$MES_IP"
```

If `Standard_B1s` is unavailable in your region, list small sizes with `az vm list-skus --location "$LOCATION" --size Standard_B --output table` and pick another.

Now probe:

```bash
probe() {   # probe <from-vm> <target-ip>
  az vm run-command invoke --resource-group "$RG" --name "$1" \
    --command-id RunShellScript --scripts "ping -c 3 -W 2 $2 | tail -2" \
    --query "value[0].message" --output tsv
}

probe vm-erp "$HUB_IP"   # expect: 3 received, 0% packet loss
probe vm-hub "$MES_IP"   # expect: 3 received, 0% packet loss
probe vm-erp "$MES_IP"   # expect: 0 received, 100% packet loss
```

The ERP spoke reaches the hub, and the hub reaches the MES spoke, but the ERP spoke cannot reach the MES spoke. **Peering is not transitive.** Ask Azure why, using the routes it actually programmed on the VM's network card:

```bash
az network nic show-effective-route-table --resource-group "$RG" --name vm-erpVMNic --output table
# You will see 10.1.0.0/22 (VnetLocal) and 10.0.0.0/22 (VNetPeering), and no 10.2.0.0/22.
```

There are four ways to connect sibling spokes, and choosing between them is an exam favorite:

| Option | How | When |
|---|---|---|
| Direct spoke-to-spoke peering | Peer them to each other | Few spokes; no inspection needed |
| Route through the hub | UDRs send spoke traffic to Azure Firewall or an NVA in the hub | Traffic must be inspected and logged |
| Azure Virtual Network Manager | A managed connectivity configuration builds the mesh or hub-and-spoke for you | Many spokes, managed centrally |
| Virtual WAN | A Microsoft-managed hub with transitive routing built in | Large, multi-region or branch-heavy estates |

![Two spoke virtual networks peered to a hub: one spoke sends traffic through a user-defined route to a network virtual appliance in the hub, the other uses the hub's VPN gateway through gateway transit to reach on-premises](/assets/images/quests/1001/sky-citadel-02-the-walled-roads/peering-gateway-transit.png)

*Two hub patterns in one picture: a spoke routing through an appliance in the hub with a user-defined route (UDR), and a spoke borrowing the hub's VPN gateway through gateway transit. Image: Microsoft, from [Azure Virtual Network Peering](https://learn.microsoft.com/azure/virtual-network/virtual-network-peering-overview), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

The enterprise default is **route through the hub**, because the firewall sees and logs everything. A route table on each spoke subnet does it. The commands below are commented out on purpose: without a real firewall at that address they would send the ERP subnet's traffic nowhere and break the rest of this lab. Read them; deploy a firewall only if you want to pay for one by the hour:

```bash
# Reading only. Send all traffic from the ERP app subnet to a firewall at 10.0.0.68:
# az network route-table create --resource-group "$RG" --name rt-spoke-erp
# az network route-table route create --resource-group "$RG" --route-table-name rt-spoke-erp \
#   --name all-via-firewall --address-prefix 0.0.0.0/0 \
#   --next-hop-type VirtualAppliance --next-hop-ip-address 10.0.0.68
# az network vnet subnet update --resource-group "$RG" --vnet-name vnet-spoke-erp \
#   --name app --route-table rt-spoke-erp
```

Finally, ask Azure to judge a packet against your NSG, without sending one:

```bash
# SSH into vm-erp from the hub's shared subnet: expect Deny
az network watcher test-ip-flow --resource-group "$RG" --vm vm-erp \
  --direction Inbound --protocol TCP --local "$ERP_IP:22" --remote "$HUB_IP:60000"

# SSH from inside the Bastion subnet: expect Allow
az network watcher test-ip-flow --resource-group "$RG" --vm vm-erp \
  --direction Inbound --protocol TCP --local "$ERP_IP:22" --remote 10.0.0.132:60000
```

![An IP flow verify result in the Azure portal reading Access denied, naming the security rule and the network security group that decided it](/assets/images/quests/1001/sky-citadel-02-the-walled-roads/ip-flow-verify-denied.png)

*The portal shows the same verdict: the access decision, and the rule and NSG that made it. Image: Microsoft, from [IP Flow Verify Overview](https://learn.microsoft.com/azure/network-watcher/ip-flow-verify-overview), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

Each verdict names the rule that decided it. That habit, finding the deciding rule instead of guessing, is the one that slays the Hydra in Chapter IV.

### 🔍 Knowledge Check

- [ ] Ping from the hub to the MES spoke works. Why does that not make ERP to MES work?
- [ ] Why does `--nsg ""` matter on `az vm create` in this lab?
- [ ] NSG rules are stateful. What does that mean for the reply to an allowed request?

## 🧙‍♂️ Chapter 4: The Hidden Door — Private Endpoints and Private DNS

### ⚔️ Skills You'll Forge

- Turning off a PaaS service's public endpoint
- Giving it a private IP inside your VNet
- Making its public name resolve to that private IP

A storage account normally answers on the internet. A **private endpoint** gives it a network interface with a private IP in your subnet. A **private DNS zone** makes the usual name resolve to that IP from inside your network. You need both. Without the DNS zone, your code keeps resolving the public IP, and the connection is refused once you close the public door.

```bash
SA="stroads$RANDOM"
az storage account create --name "$SA" --resource-group "$RG" --location "$LOCATION" \
  --sku Standard_LRS --public-network-access Disabled --allow-blob-public-access false \
  --min-tls-version TLS1_2 --tags cost-center=learning
SA_ID=$(az storage account show --name "$SA" --resource-group "$RG" --query id --output tsv)

# The private DNS zone for blob, linked to the spoke that needs it
ZONE=privatelink.blob.core.windows.net
az network private-dns zone create --resource-group "$RG" --name "$ZONE"
az network private-dns link vnet create --resource-group "$RG" --zone-name "$ZONE" \
  --name link-spoke-erp --virtual-network vnet-spoke-erp --registration-enabled false

# The private endpoint, and a zone group that writes its A record for you
az network private-endpoint create --resource-group "$RG" --name pe-blob \
  --vnet-name vnet-spoke-erp --subnet endpoints \
  --private-connection-resource-id "$SA_ID" --group-id blob --connection-name blob-conn
az network private-endpoint dns-zone-group create --resource-group "$RG" \
  --endpoint-name pe-blob --name default --private-dns-zone "$ZONE" --zone-name blob
```

Now compare the two views of the same name:

```bash
# From inside the ERP spoke: a 10.1.2.x address, through a privatelink CNAME
az vm run-command invoke --resource-group "$RG" --name vm-erp --command-id RunShellScript \
  --scripts "getent hosts $SA.blob.core.windows.net" --query "value[0].message" --output tsv

# From your own machine: a public address, which now refuses you
nslookup "$SA.blob.core.windows.net"
```

| | Service endpoint | Private endpoint |
|---|---|---|
| **The service's IP** | Stays public | A private IP in your subnet |
| **Reachable from on-premises** | No | Yes, over VPN or ExpressRoute, with DNS forwarding |
| **Needs DNS work** | No | Yes, a private DNS zone (and a DNS Private Resolver for hybrid) |
| **Cost** | Free | Per hour plus per GB |

In a real landing zone, private DNS zones live once in the hub (or a connectivity subscription) and link to every spoke. On-premises DNS servers forward the `privatelink` zones to an **Azure DNS Private Resolver** inbound endpoint. Chapter V designs that.

### 🔍 Knowledge Check

- [ ] Why does the private endpoint fail without the private DNS zone?
- [ ] An on-premises app must reach this storage account privately. What two things must you add?
- [ ] When is a service endpoint good enough?

## 🧙‍♂️ Chapter 5: Choose the Right Gate

### ⚔️ Skills You'll Forge

- Matching load balancers and connectivity services to requirements

You will not deploy these today (several cost real money by the hour), but you must be able to pick one from a sentence of requirements:

| Service | Layer | Reach | Pick it when |
|---|---|---|---|
| **Load Balancer** | 4 (TCP/UDP) | Regional, plus a cross-region tier | Spreading TCP or UDP traffic across VMs |
| **Application Gateway** | 7 (HTTP) | Regional | Path routing, TLS termination, a web application firewall in one region |
| **Front Door** | 7 (HTTP) | Global | Global entry point, caching, failover between regions, WAF at the edge |
| **Traffic Manager** | DNS | Global | Steering any protocol between regions by DNS |
| **VPN Gateway** | 3 | Hybrid | Encrypted tunnels over the internet; quick to set up |
| **ExpressRoute** | 3 | Hybrid | Private circuit through a provider, predictable latency, not over the internet |
| **Azure Firewall** | 3–7 | Hub | Central, logged egress and east-west inspection |
| **Azure Bastion** | — | Hub | Browser RDP and SSH without public IPs on VMs |

```mermaid
flowchart TD
    Q{Is the traffic HTTP?} -->|No| L4{Global or regional?}
    L4 -->|Regional| LB[Load Balancer]
    L4 -->|Global| TM[Traffic Manager or<br/>cross-region Load Balancer]
    Q -->|Yes| G{Global users or multi-region failover?}
    G -->|Yes| FD[Front Door]
    G -->|No| AG[Application Gateway]
```

One trap to remember: **ExpressRoute is private, but it is not encrypted by default.** If a requirement says *encrypted*, add IPsec over ExpressRoute or MACsec on ExpressRoute Direct, or use VPN.

### 🔍 Knowledge Check

- [ ] Users in three continents need one URL with failover between two regions. Which gate?
- [ ] A factory needs a predictable, private link to Azure for its ERP integration. Which gate, and what else does the security team need to hear?
- [ ] Why is Bastion usually placed in the hub, not in each spoke?

## 🎮 Implementation Challenge: The Road Warden's Map

**Objective:** Leave behind an address plan and the evidence that your roads go only where you meant them to.

Add a `network/` folder to your `azure-enterprise-architecture` repository with:

- `carve.py`, changed to your own future estate: at least three spokes and an on-premises range
- `hub-spoke.bicep`, extended to match the plan
- `roads-report.md`, holding the ping results, the effective route table for `vm-erp`, the two IP flow verdicts, and the private and public DNS answers for your storage account

**Success Criteria:**

- [ ] `python3 carve.py` exits 0 on your plan, and exits 1 when you introduce an overlap
- [ ] The report shows ERP to hub working and ERP to MES failing, with the route table that explains it
- [ ] The report shows the storage name resolving to a `10.1.2.x` address inside the spoke
- [ ] The report contains no subscription IDs, and the lab resource group is deleted

### 🧹 Cleanup

```bash
az group delete --name "$RG" --yes --no-wait
# NetworkWatcherRG may remain; it is free and other labs reuse it.
```

## ⚔️ Exam Corner: AZ-104 Virtual Networking

<details markdown="1">
<summary>1. VNet A peers with B, and B peers with C. A VM in A cannot reach a VM in C. What is the least-effort fix if no inspection is required?</summary>

Peer A with C directly. Peering is not transitive. If traffic must be inspected, route it through a firewall in B with user-defined routes instead.
</details>

<details markdown="1">
<summary>2. An app reaches a storage account by name, and you add a private endpoint and disable public access. The app now fails. What did you forget?</summary>

The private DNS zone (`privatelink.blob.core.windows.net`) linked to the app's VNet, with the endpoint's A record. Without it, the name still resolves to the public IP, which is now closed.
</details>

<details markdown="1">
<summary>3. Two NSG rules match a packet: priority 300 allows, priority 200 denies. What happens?</summary>

It is denied. The lowest priority number is evaluated first, and the first match wins.
</details>

## 🔍 Quest Network

```mermaid
graph LR
    C1[📜 I · Charter of the Realm] --> C2[🏹 II · Walled Roads]
    C2 --> C3[⚒️ III · Forge and Vault]
```

## 🏆 Quest Rewards & Achievements

- 🏹 **Road Warden** — traced traffic through a hub and spokes and proved where it cannot go
- ⚡ **Skills unlocked:** CIDR planning, VNet peering, hub-and-spoke, NSGs and IP flow verify, effective routes, private endpoints and private DNS, choosing a load balancer or a hybrid link
- 🧾 **Portfolio:** `network/` with the plan, the Bicep and the roads report

## 🗺️ Next Steps in Your Journey

- ⚒️ **Next chapter:** [The Forge and the Vault: Azure Compute and Storage](/quests/1010/sky-citadel-03-the-forge-and-the-vault/)
- 🏰 **Campaign hub:** [The Sky Citadel](/quests/codex/sky-citadel/)
- 📜 **Previous chapter:** [The Charter of the Realm](/quests/1000/sky-citadel-01-the-charter-of-the-realm/)

## 📚 Resources

- [Virtual network concepts and best practices](https://learn.microsoft.com/azure/virtual-network/concepts-and-best-practices) — address planning and subnets
- [Hub-spoke network topology in Azure](https://learn.microsoft.com/azure/architecture/networking/architecture/hub-spoke) — the reference architecture
- [Virtual network peering](https://learn.microsoft.com/azure/virtual-network/virtual-network-peering-overview) — gateway transit and non-transitivity
- [Private endpoint DNS configuration](https://learn.microsoft.com/azure/private-link/private-endpoint-dns) — every `privatelink` zone name
- [Default outbound access](https://learn.microsoft.com/azure/virtual-network/ip-services/default-outbound-access) — private subnets and explicit egress
- [Load-balancing options](https://learn.microsoft.com/azure/architecture/guide/technology-choices/load-balancing-overview) — Microsoft's own decision guide

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Campaign hub:** [[Epic Quest: The Sky Citadel — Azure Solutions Architect Expert]] **Level hub:** [[Level 1001 (9) - Kubernetes Orchestration]] **Previous:** [[The Charter of the Realm: Azure Identity and Governance]] **Next:** [[The Forge and the Vault: Azure Compute, Containers and Storage]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Recommended:** [[The Charter of the Realm: Azure Identity and Governance]] **Unlocks:** [[The Forge and the Vault: Azure Compute, Containers and Storage]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
