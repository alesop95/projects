# Corporate network design and documentation

**Sector**: SME providing business services

**Period**: 10/2024 - ongoing; documentation repository since 06/2026

**Role**: Head of IT, technical owner of the network and of IT suppliers

**Technologies**: 802.1Q VLANs, site firewall, site-to-site IPsec VPN, cloud-managed Wi-Fi 7, Proxmox VE and its REST API, RMM and EDR platforms, Microsoft 365 with SPF, DKIM and DMARC, internal certificate authority, central log collection, Netdata, PowerShell, Python, JSON topology as the source of truth with a generated map, ISO/IEC 27001:2022

## Where it started

When I took over IT, the history of the network had no central documentation. To find out why a link was set up in a certain way you had to ask whoever had built it, and there was no reliable picture of the current state to start from. Since 2024 I have handled the structural changes, from the new fibre line to the virtualization server. In June 2026 I moved them into a repository that reconstructs the network from 2023 onwards and describes it as it is today.

## The topology is written, the map is generated

The topology lives in a versioned JSON file, the only place where it is edited. The interactive map is generated from it, so it cannot show a different network from the one in the file, and every change reads as a line-by-line difference between two versions, with the date and reason of the commit. A hand-drawn diagram gives you neither: after a few months nobody can tell whether the drawing is out of date or the network has changed.

The file itself can still go stale. That is why a set of scripts reads the real state: one, in PowerShell, queries the Proxmox VE REST API, others read the RMM and EDR consoles. A comparison then flags the points where documentation and infrastructure disagree. A mismatch can mean two opposite things, a change that was made and never written down or an entry that was wrong, and a person decides which.

```mermaid
flowchart TD
    A["Change decided and applied"] --> B["JSON topology, versioned"]
    B --> C["Generated interactive map"]
    B --> D["Drift comparison"]
    E["Platform APIs and consoles"] --> F["Reader scripts"]
    F --> D
    D --> G["List of mismatches"]
    G --> H["Check by the network owner"]
    H --> A
    H --> B
```

Operational secrets are kept outside the repository, and each tool has its own token with the least privilege it needs. That is more work than one shared credential, but a token can be revoked without stopping the other tools.

## The network

VLAN segmentation follows device class, so rules are written between groups instead of device by device. Wi-Fi is managed from the cloud. Mail uses SPF, DKIM and DMARC, and an internal certificate authority signs the certificates of internal services. Telephony has moved to a cloud PBX with softphones, and the physical PBX was decommissioned in July 2026.

The same repository holds machine monitoring, supplier qualification, including the GDPR side, and an audit of the physical and electrical layer, from cabling to continuity. The collection of administrator logs has [its own page](admin-access-log-collector.md).

## The ISO/IEC 27001 path as a register

The path towards ISO/IEC 27001:2022 certification follows the same idea as the topology: a structured register from which the readable views are generated. It holds about fifty actions in four phases, each with its owner, the Annex A controls it answers and its closing evidence. An action closes only on dated evidence checked on the system; saying that the work is done is not enough.

The register can be read both ways. From an action you reach the controls it satisfies, and from the list of controls you get back to the actions, which is how the plan is compared with the standard. I own the technical side, management approves scope and risks. Certification is the goal of a path that is still under way.

## Who decides and who writes

I decide the changes, apply them on the devices or approve them, deal with the support provider and the other suppliers, and answer to management. Documents, scripts and checks are largely drafted by AI agents under written rules, and every change and every commit goes through me.

As of December 2026 the repository holds more than a hundred recorded decisions and about sixty scripts. A device's configuration tells you how it is set up; why it is set up that way is written only in the decision.
