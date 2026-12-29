---
title: 'The Commissioning: Audit, Debug and Harden a New Linux PC'
description: 'Commission a freshly built Linux PC the way a sysadmin would: inventory it read-only, read the day-one signals in the kernel log, debug a wedged Bluetooth chip that cost 64 seconds of every boot, harden access, and write it all down.'
excerpt: Take a new Linux PC from first boot to trusted machine with a read-only audit, a real hardware debugging case, and a written record.
date: '2026-11-13T00:00:00.000Z'
lastmod: '2026-11-13T00:00:00.000Z'
level: '0101'
difficulty: 🔴 Hard
estimated_time: 2-3 hours
primary_technology: linux
quest_type: main_quest
quest_series: Homelab Operations
quest_line: The Reforged Iron
quest_arc: The Commissioning
skill_focus: infrastructure
learning_style: hands-on
author: IT-Journey Team
permalink: /quests/0101/commission-a-new-linux-pc/
fmContentType: quest
layout: quest
draft: false
comments: true
mermaid: true
sub_title: 'Level 0101 (5) Quest: Main Quest - The Reforged Iron'
categories:
- Quests
- Infrastructure
- Linux
- Hard
tags:
- '0101'
- linux
- main_quest
- infrastructure
- hands-on
- hardware
- troubleshooting
- gamified-learning
keywords:
  primary:
  - '0101'
  - linux
  - hardware-troubleshooting
  secondary:
  - kernel-log
  - firmware
  - usb-enumeration
  - systemd-analyze
  - ssh-hardening
  - knowledge-base
prerequisites:
  knowledge_requirements:
  - Comfort in a Linux shell - reading command output, piping into grep, using sudo
  - Basic idea of what a kernel driver and a systemd service are
  system_requirements:
  - Any Linux machine you can run sudo on (a new build is ideal, an old laptop works)
  - A second computer on the same network for the SSH chapter
  skill_level_indicators:
  - Can install a Linux distribution unassisted
  - Willing to write down what you find before you fix it
quest_dependencies:
  required_quests:
  - /quests/0000/linux-fundamentals/
  recommended_quests:
  - /quests/0010/bash-scripting/
  - /quests/0101/second-shift-server-resurrection/
  - /quests/0111/twin-rigs-06-the-steam-rite/
  unlocks_quests:
  - /quests/1010/monitoring-fundamentals/
  - /quests/1011/security-fundamentals/
rewards:
  badges:
  - 🔦 Dungeon Delver - Read a kernel log and named the failing device
  - 🛡️ Warden of the Threshold - Locked down access to a new machine
  - 📜 Keeper of the Ledger - Wrote a known-issue entry another person could follow
  skills_unlocked:
  - 🛠️ Read-only hardware and firmware inventory
  - 🔍 Diagnosing firmware load failures, USB enumeration errors and slow boots
  - 🔐 SSH key login and tunnelled remote desktop
  progression_points: 150
  unlocks_features:
  - A dated audit of your machine to diff against after every change
validation_criteria:
  completion_requirements:
  - A dated, read-only audit folder for your machine exists
  - Your kernel log has been checked for firmware and USB errors, and each one is explained or fixed
  - SSH key login works and remote desktop, if used, goes through an SSH tunnel
  - A machine record and at least one known-issue or "no issues found" note are written
  skill_demonstrations:
  - Can translate kernel error numbers such as -2, -71 and -110 into plain words
  - Can split a diagnosis into what is established and what is inferred
  knowledge_checks:
  - Explains why no driver can fix a USB device that never returns its descriptor
  - Explains why a reboot does not reset a device but a power drain does
environment:
  os:
  - linux
  shell:
  - bash
---
*A new machine has just woken for the first time. The fans spin, the desktop appears, and every instinct says the work is done. It is not. A freshly built PC is a stranger: you do not yet know what it has, what it is missing, or what it is quietly failing at. Commissioning is the rite that turns a stranger into a trusted member of your realm: you take its measure, read its first confessions in the kernel log, fix what is broken, close the gates you did not mean to open, and write everything into a codex so the next adventurer does not have to rediscover it.*

*This quest is built on a real case. In November 2026 a new desktop (ASUS ROG Crosshair X870E Dark Hero, Ryzen 9 9950X3D2, Radeon RX 9070 XT, SteamOS 3.9.5 on kernel 7.2) booted fine, played games, and still took 1 minute 43 seconds to start, 68.5 of them inside the kernel. Bluetooth did not exist and neither did Wi-Fi. By the end of the commissioning the kernel phase was 4.4 seconds and both radios worked, with no hardware change. You will walk the same dungeon with the same torch, on whatever Linux machine you have.*

## 📖 The Legend Behind This Quest

*Most hardware faults on Linux are not dramatic. Nothing crashes. A firmware file is missing, so a radio never starts. A device times out on the USB bus, so the boot waits. A firewall ships wide open, so a service you started for one laptop is visible to the whole network. Each of these is invisible unless you look, and every one of them is visible if you know where. The skill this quest teaches is looking on purpose, on day one, while the machine is still new and every fault is still cheap.*

```mermaid
flowchart LR
    A[1. Inventory<br/>read-only audit] --> B[2. Read the signals<br/>firmware, USB, boot time]
    B --> C[3. Diagnose<br/>established vs inferred]
    C --> D[4. Fix and verify<br/>before/after table]
    D --> E[5. Harden<br/>sudo, firewall, SSH]
    E --> F[6. Record<br/>machine record + known issue]
    F -.rerun the audit after any change.-> A
```

## 🎯 Quest Objectives

By the end of this quest you will be able to:

**Primary objectives (required for completion):**

- [ ] **Inventory a machine read-only** and save the result in a dated folder you can diff later
- [ ] **Find firmware load failures and USB enumeration errors** in the kernel log and translate their error numbers
- [ ] **Measure the boot** with `systemd-analyze` and explain a slow kernel phase
- [ ] **Separate what is established from what is inferred** in a hardware diagnosis
- [ ] **Explain the MT7927 fix**: firmware outside a read-only root, a boot service for the firmware path, and a cold power drain, in that order
- [ ] **Harden access**: a sudo password, a reviewed firewall, SSH key login, and VNC only through an SSH tunnel
- [ ] **Record the machine** in a knowledge base with private details redacted

**Secondary objectives (bonus mastery):**

- [ ] Turn your inventory commands into a script that runs the same way every time
- [ ] Rerun the audit after a change and diff the two folders
- [ ] Write a known-issue entry for something you found, even a small one

## 🗺️ Quest Prerequisites

- **[Linux Fundamentals](/quests/0000/linux-fundamentals/)**: files, permissions, `sudo`, and reading command output
- **A Linux machine you control.** A brand-new build is the best stage for this quest. An old laptop or a virtual machine still works for every chapter, but a VM will have fewer interesting hardware faults.
- **A second computer** on the same network for Chapter 5.
- If your machine came from [The Steam Rite](/quests/0111/twin-rigs-06-the-steam-rite/), you are on SteamOS, exactly like the reference machine. The SteamOS notes below are for you.

> ⚠️ **Read-only first.** Chapters 1 and 2 only read. Nothing you run there changes the machine. Fixes come later, after you have written down what you saw.

## 🌍 Choose Your Adventure Platform

*Every command here is standard Linux. The differences between distributions are small but they matter for packages and the firewall.*

### 🐧 Linux

```bash
# Debian / Ubuntu: the tools used in this quest
sudo apt install pciutils usbutils lshw smartmontools

# Fedora
sudo dnf install pciutils usbutils lshw smartmontools

# Arch / SteamOS: these are usually present already.
# On SteamOS the root filesystem is read-only, so do NOT install packages with pacman.
# Use what ships, and keep anything you add in your home folder or /etc.
command -v lspci lsusb lsblk journalctl systemd-analyze
```

Which firewall do you have? Find out before Chapter 5:

```bash
systemctl is-active firewalld ufw nftables 2>/dev/null
```

Fedora and SteamOS use `firewalld`, Ubuntu uses `ufw`, and plenty of installs have none active at all. That last case is a finding worth writing down.

## 🧙‍♂️ Chapter 1: Take the Measure (A Read-Only Inventory)

*Before you change anything, find out what you have. An inventory taken on day one is the "before" photo for every fix that follows.*

### ⚔️ Skills you'll forge

- Listing CPU, memory, storage, PCI and USB devices and their drivers
- Saving the output so it can be compared later

### 🏗️ The inventory

Run these and read the output. Every one is read-only.

```bash
cat /etc/os-release | head -4          # which OS and version
uname -r                               # which kernel
lscpu | grep -E 'Model name|^CPU\(s\)' # CPU model and thread count
free -h                                # memory
lsblk -o NAME,SIZE,TYPE,MODEL,MOUNTPOINTS  # every drive, partitioned or blank
lspci -nnk                             # PCI devices, vendor:product IDs, and the driver in use
lsusb                                  # USB devices
lsusb -t                               # the USB tree: which port each device is on
ip -br link                            # network interfaces
```

Look for three things:

1. **Every part you paid for appears.** Count the drives in `lsblk` against your parts list. A blank drive shows up with no partitions, which is fine; a missing drive does not show up at all.
2. **Every PCI device has a driver.** In `lspci -nnk`, each device should have a `Kernel driver in use:` line. One that lists `Kernel modules:` but no driver in use found its driver and then failed to start it. That is a lead.
3. **Every radio you expect is there.** A board that advertises Wi-Fi and Bluetooth should give you a `wlan0` (or `wlp…`) in `ip -br link` and a Bluetooth controller (`bluetoothctl list`, or a directory under `/sys/class/bluetooth`).

On the reference machine, check 3 failed twice: no wireless interface, no `/sys/class/bluetooth`, and nothing Bluetooth in `lsusb`.

Some details need root. The board model and BIOS version, RAM module details and drive health all come from `sudo`:

```bash
sudo dmidecode -s baseboard-product-name
sudo dmidecode -s bios-version
sudo smartctl -H /dev/nvme0n1     # adjust the device name from lsblk
```

> 🔒 **What not to publish.** `dmidecode`, `smartctl`, `lsusb -v` and `ip link` print serial numbers and MAC addresses. Keep the raw output on the machine. Chapter 6 shows how to redact before you share.

### 🧰 The full collector

The reference build used `machine-audit.sh`, a read-only collector in [bamr87/scripts](https://github.com/bamr87/scripts). It writes one dated folder of plain-text files (hardware, firmware, USB, PCI link speeds, storage, sensors, boot health, network) so two audits can be compared with `diff -r`. Run it with `sudo`: without root there is no RAM detail, no SMART data and no true kernel timestamps. Read any script before you run it as root; this one only reads.

### 🔍 Knowledge Check

- [ ] Which command tells you the driver bound to a PCI device?
- [ ] Why is `lsusb -t` more useful than `lsusb` when a device is missing?
- [ ] Which of your inventory files contain serial numbers or MAC addresses?

## 🧙‍♂️ Chapter 2: Read the Day-One Signals

*The kernel log is the machine's first confession. Most of it is noise. Three patterns are not: firmware that failed to load, USB devices that failed to enumerate, and a kernel phase of boot that takes too long.*

### 🔥 Signal 1: firmware load failures

Many devices (Wi-Fi, Bluetooth, GPUs) need a firmware file that the driver loads from disk when the device starts. If the file is missing, the driver says so:

```bash
journalctl -k -b | grep -iE 'firmware.*(fail|error)|direct firmware load'
```

The reference machine printed this for its Wi-Fi card:

```text
mt7925e 0000:09:00.0: Direct firmware load for mediatek/mt7927/WIFI_RAM_CODE_MT6639_2_1.bin failed with error -2
mt7925e 0000:09:00.0: hardware init failed
```

The path after `load for` is relative to the firmware directory, normally `/lib/firmware` (often a link to `/usr/lib/firmware`). Check whether the file exists:

```bash
ls /lib/firmware/mediatek/ 2>/dev/null | head
```

### 🔥 Signal 2: USB enumeration errors

When a USB device is plugged in, or powered at boot, the kernel asks it for its **device descriptor**: a short record holding its vendor and product IDs. The IDs are how the kernel picks a driver. Look for devices that never answered:

```bash
journalctl -k -b | grep -E 'usb [0-9.-]+:.*error -(71|110)|unable to enumerate|not accepting address'
```

The reference machine printed this at every boot:

```text
usb 1-6: new high-speed USB device number 3 using xhci_hcd
usb 1-6: device descriptor read/64, error -110
usb 1-6: device descriptor read/64, error -110
usb usb1-port6: attempt power cycle
usb 1-6: device not accepting address 5, error -71
usb usb1-port6: unable to enumerate USB device
```

### 🔢 Translate the numbers

Kernel errors are negative `errno` values. You do not need to memorise them; ask Python:

```bash
python3 -c 'import errno, os, sys; [print(n, errno.errorcode[n], os.strerror(n)) for n in map(int, sys.argv[1:])]' 2 71 110
```

```text
2 ENOENT No such file or directory
71 EPROTO Protocol error
110 ETIMEDOUT Connection timed out
```

So: `-2` on a firmware load means the file is not there. `-110` on a descriptor read means the device was powered and electrically present but never replied. `-71` means the conversation on the wire was garbled.

### 🔥 Signal 3: a slow kernel phase

```bash
systemd-analyze                        # firmware, loader, kernel and userspace times
systemd-analyze blame | head -15       # slowest units
systemd-analyze critical-chain         # what the desktop actually waited for
systemctl --failed                     # units that failed outright
```

On a modern desktop with an NVMe drive, the **kernel** phase is usually a few seconds. The reference machine reported:

```text
Startup finished in ... + 1min 8.5s (kernel) + 3.2s (userspace)
```

`blame` will not explain a slow kernel phase, because it only lists systemd units, and the kernel phase ends before most of them start. A slow kernel phase almost always means a device timing out, so go back to Signal 2.

> 🧭 **A trap in the timestamps.** `journalctl` stamps early kernel messages with the time the journal started and flushed the kernel buffer, so every early line can show the same time. To see when each event really happened, use `sudo dmesg` (many distributions block `dmesg` for normal users). On the reference machine this was not possible at first, because the account had no password and `sudo` could not work. That is why Chapter 5 starts with a password.

### 🔍 Knowledge Check

- [ ] What does `error -2` mean on a firmware load, and what would you check next?
- [ ] A device logs `new high-speed USB device` and then `error -110`. Is it electrically present?
- [ ] Why can `systemd-analyze blame` not explain a slow kernel phase?

## 🧙‍♂️ Chapter 3: The Dungeon of Port 1-6 (A Real Diagnosis)

*Here is the reference case in full. Read it as a method, not as a recipe: the same reasoning works on any device that will not appear.*

### 🗝️ Step 1: Narrow it down

Symptoms: no Bluetooth controller, no Wi-Fi interface, a 68.5 second kernel phase. The board's radio is a MediaTek MT7927, one module with two halves: Wi-Fi on PCIe (driver `mt7925e`) and Bluetooth on an internal USB 2.0 port (drivers `btusb` and `btmtk`).

- The Bluetooth service was enabled but skipped (`ConditionPathIsDirectory=/sys/class/bluetooth` not met). The problem is below the Bluetooth stack: the kernel never saw a Bluetooth device.
- The Wi-Fi half was visible on PCIe and its driver bound, then failed with `error -2`. So the module is seated, and firmware is missing.
- Asking the drivers which files they need (`modinfo -F firmware btmtk mt7925e`) and checking `/lib/firmware` showed that all three files for this chip were absent. SteamOS 3.9.5's firmware package had no `mediatek/mt7927/` directory at all.
- Internal port 1-6 failed to enumerate at every boot with `-110` and `-71`.

### 🗝️ Step 2: Identify the silent device

A device that never returns a descriptor cannot be identified by its IDs. It can be identified by elimination. Each USB port's firmware description says whether it has a connector:

```bash
for p in /sys/bus/usb/devices/*/*-port*; do
  printf '%-45s %s\n' "$p" "$(cat "$p/connect_type" 2>/dev/null)"
done
```

`hotplug` means a user-facing socket. `hardwired` or `not used` usually means something soldered or built in. Port 1-6 was internal, and every other occupied port on that hub was accounted for. So port 1-6 was very probably the Bluetooth half.

### 🗝️ Step 3: Write down what is certain and what is not

This is the most important habit in the whole quest. Before any fix, the record split the evidence into three lists:

| Established (seen directly) | Inferred (reasoned, not seen) | Weakens the theory |
| --- | --- | --- |
| Drivers present and correct for the chip | Port 1-6 is the Bluetooth controller (by elimination) | No record that Bluetooth ever worked on this machine |
| All three firmware files missing | The controller is wedged, not broken (matches published reports for this chip) | The retry loop said to cause the wedge was not seen in the logs |
| Port 1-6 electrically present and silent, two boots running | The slow boot is caused by the enumeration timeouts | Wi-Fi reported chip ID `0x0000` (the driver has a workaround, so probably normal) |
| Kernel phase 68.5 s, userspace 3.2 s | | |

Writing the third column is what keeps you honest. A hardware fault in the Bluetooth half would have produced the same logs, and the record said so.

### 🗝️ Step 4: Why no driver can fix this

```mermaid
flowchart LR
    P[Port powers device] --> D{Device returns<br/>descriptor?}
    D -- yes --> I[Kernel reads<br/>vendor:product ID]
    I --> M[Driver matched<br/>and bound]
    M --> F[Driver loads firmware<br/>device works]
    D -- "no: error -110" --> X[No IDs, no driver.<br/>Nothing can send a reset.]
```

A driver is chosen by the device's IDs, and the IDs are in the descriptor. A device that never returns a descriptor never gets a driver, so there is no software that could tell it to reset. The kernel's own port power cycle did not help either. Published reports for this chip (an LKML bug report, a user gist with the same module on an X870E board, and an issue on the `mediatek-mt7927-dkms` project) described the same state: with the Bluetooth firmware absent, the driver retries setup and resets the device again and again until the chip stops answering, and it stays that way across reboots.

Why across reboots? Because a reboot does not remove power. A desktop power supply keeps a standby rail live whenever it is switched on at the back, and onboard devices sit on it. Only cutting power at the PSU resets them. Some boards offer an **ErP** setting (S4+S5) that cuts standby power on shutdown.

### 🗝️ Step 5: The fix, in the right order

1. **Install the firmware first.** If you drain power without the firmware present, the driver can start its retry loop again on the next boot and wedge the chip a second time.
2. **Then a cold power drain:** shut down, switch the PSU off at the rear for 60 seconds, power on.

On SteamOS there is a twist: the root filesystem is read-only and replaced on every OS update, so firmware copied into `/usr/lib/firmware` would vanish. The fix put the three files in `/etc/firmware/mediatek/mt7927/` and added a small boot service that points the kernel's extra firmware search path at `/etc/firmware` before device drivers load:

```ini
[Unit]
Description=Add /etc/firmware to the kernel firmware search path (MT7927 Wi-Fi/Bluetooth)
DefaultDependencies=no
Before=systemd-udev-trigger.service systemd-modules-load.service
ConditionPathIsDirectory=/etc/firmware

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/bin/sh -c 'printf %%s /etc/firmware > /sys/module/firmware_class/parameters/path'

[Install]
WantedBy=sysinit.target
```

The `%%` is systemd's escape for a literal `%`. The same effect can be had with the kernel parameter `firmware_class.path=/etc/firmware`. On a normal, writable distribution you would not need any of this: you would install your distribution's firmware package or drop the files into `/lib/firmware`. You can check what extra path your own kernel is using:

```bash
cat /sys/module/firmware_class/parameters/path 2>/dev/null; echo
```

The installer verified every file against a SHA-256 list before copying it. Always check firmware checksums against a published value, and never redistribute a firmware file whose licence has not cleared it (the Bluetooth file for this chip was still waiting for vendor sign-off in linux-firmware).

### 🗝️ Step 6: Verify with a before/after table

A fix is not a fix until the same checks that found the fault say it is gone:

| Check | Before | After |
| --- | --- | --- |
| USB port 1-6 | `unable to enumerate USB device` | `idVendor=0489, idProduct=e13a`, MediaTek, bound to `btusb` |
| Bluetooth | No controller | `hci0` powered, a game controller connected |
| Wi-Fi | `hardware init failed` | `wlan0` present, firmware loaded |
| Kernel phase of boot | 68.5 s | 4.4 s |
| Total boot | 1 min 43 s | 31.7 s |

The result also settled the inferences: the device ID confirmed port 1-6 was Bluetooth, the recovery with no hardware change confirmed "wedged, not broken", and a 64-second drop in the kernel phase confirmed the timeouts caused the slow boot. One thing it did **not** settle: whether the PSU switch was needed or a plain shutdown would have done. The logs cannot show whether mains power was cut. Good records say that too.

### 🔍 Knowledge Check

- [ ] Why must the firmware go in before the power drain?
- [ ] What survives a reboot that does not survive switching the PSU off?
- [ ] On an immutable OS, why put extra firmware under `/etc` instead of `/usr`?

## 🧙‍♂️ Chapter 4: Proving Your Own Machine

*Now turn the method on your own machine. These checks are safe on any Linux box.*

```bash
# Any firmware the drivers asked for and did not get? (should print nothing)
journalctl -k -b | grep -iE 'direct firmware load.*failed|firmware.*error -2'

# Any USB port that could not enumerate? (should print nothing)
journalctl -k -b | grep -E 'unable to enumerate|error -(71|110)'

# Is any PCI device missing a driver? (prints devices with no "in use" line)
lspci -k | awk '/^[0-9a-f]/{if (dev && !drv) print dev; dev=$0; drv=0} /Kernel driver in use/{drv=1} END{if (dev && !drv) print dev}'

# How long did the kernel phase take?
systemd-analyze
```

The `lspci` one-liner is approximate; read `lspci -k` yourself if it prints anything surprising. Some devices (bridges, some controllers) legitimately have no driver.

If a check prints something, you have a lead. Open the full context around it with `journalctl -k -b | grep -n -B3 -A3 '<the text>'`, and start your own three-column table before you search the web.

## 🧙‍♂️ Chapter 5: Raise the Wards (Harden Access)

*A new machine trusts everyone. Fix that while it is still new.*

### 🔑 A password, so sudo works

Some systems, SteamOS among them, ship the user account with no password. Without one, `sudo` cannot work, and nothing privileged can be diagnosed.

```bash
passwd          # set a password for your own account
sudo -v && echo "sudo works"
```

### 🧱 Review the firewall and listening ports

```bash
ss -tulpn                       # every listening port (run with sudo to see the process names)
sudo firewall-cmd --list-all    # firewalld
sudo ufw status verbose         # ufw
sudo nft list ruleset | head -40   # raw nftables, if neither of the above
```

For every listening port, name the service and decide whether it should be reachable from the network. The reference machine's `firewalld` zone allowed SSH plus every port from 1024 to 65535 by default, which means any service started later is reachable by every device on the LAN. Write that down, then narrow it. With `firewalld`, a rule that rejects a port from outside your LAN looks like this (replace `<lan-cidr>` with your network, for example the one shown by `ip -4 route`):

```bash
sudo firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source NOT address="<lan-cidr>" port port="5900" protocol="tcp" reject'
sudo firewall-cmd --reload
```

### 🗝️ SSH keys, then no passwords

On the computer you will connect **from**:

```bash
ssh-keygen -t ed25519                 # creates ~/.ssh/id_ed25519 and .pub
ssh-copy-id <user>@<host-ip>          # asks for the account password once
ssh <user>@<host-ip>                  # should not ask for the account password now
```

On first connect, SSH shows the server's host key fingerprint. Check it against the server (`ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` on the new machine) before you type `yes`.

Only after key login works, turn off password login on the new machine:

```bash
printf 'PasswordAuthentication no\nPermitRootLogin no\n' | sudo tee /etc/ssh/sshd_config.d/10-hardening.conf
sudo sshd -t && sudo systemctl reload sshd
```

`sshd -t` tests the configuration before the reload, so a typo cannot lock you out. Keep your current session open until a new one connects.

### 🖥️ Remote desktop through a tunnel

The reference machine used `krfb`, KDE's VNC server, so a Mac could connect with its built-in Screen Sharing. VNC has two weaknesses: passwords are capped at 8 characters, and the traffic (screen and keystrokes) is unencrypted. The answer is to carry it inside SSH:

```bash
# On the client: forward local port 5901 to port 5900 on the new machine
ssh -L 5901:localhost:5900 <user>@<host-ip>
# Leave that open, then point the VNC client at localhost:5901
```

Port 5901 is used on the client side because macOS may already use 5900 for its own screen sharing. With the tunnel working, you can firewall 5900 off from the LAN entirely, so the VNC password is no longer the only thing between your desktop and the network. On SteamOS, everything for `krfb` lived in the home folder because the root is read-only, and VNC only works in Desktop Mode, where there is a desktop to share.

### 🔍 Knowledge Check

- [ ] Why turn off SSH password login only after key login works?
- [ ] What does `ssh -L 5901:localhost:5900` forward, and to where?
- [ ] Which of your listening ports could you not name before this chapter?

## 🧙‍♂️ Chapter 6: Write the Codex (Record It)

*The final rite is the one most often skipped. A fix you do not write down is a fix you will do again, slower, in a year.*

The reference build keeps a small knowledge base with three parts:

- **Process**: a build checklist, one pass per machine (plan, select parts, assemble, firmware setup, install, audit, fix and harden, burn-in).
- **Machine records**: one per machine: parts, BIOS version, BIOS settings changed, OS, audit dates, open items.
- **Known issues**: one folder per problem solved, with the evidence beside the write-up and a one-line row in an index table (hardware, OS, symptom, fix, status).

A good known-issue entry has the shape of Chapter 3: summary, system, the steps you took with the log lines that proved each one, the three-column analysis, the fix, and a resolution section with the before/after table. Keep the sections you wrote **before** the fix as they were, and add the resolution below. Then a reader can check your reasoning against the outcome.

The full, redacted record of the reference machine (build process, templates, machine record, the MT7927 known issue with its installer and checksums, and the remote-access runbook) is in [bamr87/fleet-infra under `hardware/`](https://github.com/bamr87/fleet-infra/tree/main/hardware).

### 🔒 Redact before you publish

Raw audit output is full of things that identify one physical machine or one home network: serial numbers, MAC addresses, LAN addresses, SSH host key fingerprints. Model names, firmware versions, vendor:product IDs and firmware checksums are fine to share. Before you commit a record anywhere public, search it:

```bash
grep -rnE '([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}|SHA256:[A-Za-z0-9+/]{20}|\b(10|192\.168|172\.(1[6-9]|2[0-9]|3[01]))\.[0-9]{1,3}\.[0-9]{1,3}\b|[Ss]erial' my-kb/
```

Replace what it finds with placeholders such as `<host-ip>` and `<lan-cidr>`. Search for your own serial numbers by value too, since their format varies by vendor.

## 🎮 Mastery Challenges

### 🟢 Novice: The Census

Run the Chapter 1 inventory and save it.

```bash
d=~/audits/$(date +%F); mkdir -p "$d"
lspci -nnk  > "$d/pci.txt"
lsusb -t    > "$d/usb-tree.txt"
lsblk -o NAME,SIZE,TYPE,MODEL,MOUNTPOINTS > "$d/storage.txt"
systemd-analyze > "$d/boot.txt"
ls -l "$d"
```

**Success:** a dated folder with four non-empty files.

### 🟡 Apprentice: The Confession

Run the three Chapter 4 checks on your machine and translate every error number you find.

**Success:** for each line found, one sentence saying which device, which error, and what it means. If nothing is found, write "no firmware or USB errors on <date>, kernel phase <n> s". That is a result too.

### 🔴 Expert: The Wards

Set up SSH key login from a second computer, then disable password login.

```bash
# From the second computer: must succeed without the account password
ssh -o PasswordAuthentication=no <user>@<host-ip> 'echo key login ok'
# On the new machine: must print "passwordauthentication no"
sudo sshd -T | grep -i '^passwordauthentication'
```

**Success:** both commands print what the comments say.

### ⚔️ Master: The Ledger

Write a machine record and one known-issue entry (or a "no issues" note) for your machine, run the redaction search, and diff two audits taken before and after any change.

```bash
diff -r ~/audits/<old-date> ~/audits/<new-date>
```

**Success:** someone who has never seen your machine can read the record, repeat your checks, and get the same answers.

## 🏆 Quest Completion Validation

- [ ] A dated audit folder exists and contains no secrets you plan to share
- [ ] Every firmware or USB error in the kernel log is explained or fixed
- [ ] You can state your kernel boot phase and say whether it is normal
- [ ] `sudo` works, every listening port is named, and SSH uses keys
- [ ] Remote desktop, if any, goes through an SSH tunnel
- [ ] A machine record and a known-issue entry (or a "no issues" note) are written

## 🎁 Rewards

- 🔦 **Dungeon Delver**: read a kernel log and named the failing device
- 🛡️ **Warden of the Threshold**: locked down access to a new machine
- 📜 **Keeper of the Ledger**: wrote a known-issue entry another person could follow
- ⚡ Skills unlocked: read-only inventory, kernel log diagnosis, SSH hardening, technical record-keeping

## 🔮 Next Adventures

- [Monitoring Fundamentals](/quests/1010/monitoring-fundamentals/): turn one-off checks into continuous ones
- [Security Fundamentals](/quests/1011/security-fundamentals/): the reasoning behind the wards you just raised
- [The Second Shift](/quests/0101/second-shift-server-resurrection/): give an old machine a new job with the same commissioning habits
- [Forge Your Own Dev Server](/quests/1000/forge-your-own-dev-server/): build a full service stack on a machine you have commissioned

## 📚 Resource Codex

- [systemd-analyze(1)](https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html): boot timing
- [Linux kernel: firmware search paths](https://docs.kernel.org/driver-api/firmware/fw_search_path.html): including `firmware_class.path`
- [linux-firmware repository](https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git): where most Linux firmware is published
- [OpenSSH sshd_config(5)](https://man.openbsd.org/sshd_config): every server option, including `PasswordAuthentication`
- [firewalld rich rules](https://firewalld.org/documentation/man-pages/firewalld.richlanguage.html): the rule syntax used above
- [mediatek-mt7927-dkms issue #110](https://github.com/jetm/mediatek-mt7927-dkms/issues/110): the `-110` enumeration failure and the power-drain recovery
- [bamr87/fleet-infra `hardware/`](https://github.com/bamr87/fleet-infra/tree/main/hardware): the full record of the reference build
- [bamr87/scripts](https://github.com/bamr87/scripts): `machine-audit.sh`, the read-only collector

## 🕸️ Knowledge Graph

*Structured wiki-links connect this quest to the IT-Journey knowledge graph. Open the [Obsidian Graph View](/notes/obsidian/graph/) to explore connections.*

**Level hub:** [[Level 0101 - Advanced Docker & DevOps]] **Overworld:** [[🏰 Overworld - Master Quest Map]] **Prerequisites:** [[Linux Fundamentals: Enter the Penguin's Domain]] **Unlocks:** [[Monitoring Fundamentals: Metrics, Logs, and Traces]] · [[Security Fundamentals: CIA Triad and Defense in Depth]] **Related:** [[The Second Shift: Resurrect an Old Tower as a Home Server]] · [[The Steam Rite: Install SteamOS on the Great Rig]] **Recommended:** [[Bash Incantations: Level 0010 Scripting Quest]] · [[The Second Shift: Resurrect an Old Tower as a Home Server]] · [[The Steam Rite: Install SteamOS on the Great Rig]] **Obsidian docs:** [[Obsidian Knowledge Graph and Wiki Links]]
