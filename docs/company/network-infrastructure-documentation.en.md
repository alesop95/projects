# Corporate network design and documentation

**Sector**: SME providing business services

**Period**: 10/2024 - ongoing; documentation repository since 06/2026

**Role**: IT Manager, technical owner of the network and of IT suppliers

**Technologies**: 802.1Q VLANs, site firewall, site-to-site IPsec VPN, cloud-managed Wi-Fi 7, Proxmox VE and its REST API, RMM and EDR platforms, Microsoft 365 with SPF, DKIM and DMARC, internal certificate authority, central log collection, Netdata, PowerShell, Python, JSON topology as the source of truth with a generated map, ISO/IEC 27001:2022

## Context

When I took over IT, the history of the network (topology, firewall, virtualization, links) had no central documentation: every change depended on the memory of whoever had made it, and there was no reliable picture of the current state to start from. Since 2024 I have handled the structural changes, from the new fibre line to the virtualization server, and since June 2026 I have kept them in a repository that reconstructs the network from 2023 and describes it as it is now.

## What was done

I am the technical owner of the network: I decide the changes, apply them myself on the devices or approve them, deal with the support provider and the other suppliers, and report to management. In the repository I work with AI agents that draft documents, scripts and checks under written rules; every change and every commit goes through me.

The network is segmented into VLANs by device class. Wi-Fi is cloud-managed, email uses SPF, DKIM and DMARC, an IPsec tunnel links the site to the external datacenter and an internal certificate authority signs the certificates of internal services. Telephony moved to a cloud PBX with softphones, and the physical PBX was retired in July 2026.

The topology lives in a versioned JSON file that generates the interactive network map and the drift checks: a PowerShell script queries the Proxmox VE REST API, others read the RMM and EDR consoles, and a comparison flags where documentation and real infrastructure diverge. Operational secrets stay out of the repository, with separate least-privilege API tokens for each tool. Around the network there is machine monitoring, central collection of administrators' access logs, which has its own page, supplier qualification including GDPR, and an audit of the physical and electrical layer, from cabling to power continuity.

The path towards ISO/IEC 27001:2022 certification is an operational register in structured form: about fifty interventions in four phases, from exposures to close at once to segmentation, repeatable controls and the management system with internal audit and management review, each with its closing evidence, owner and the Annex A controls it addresses. Readable views are generated from the register, and an intervention is closed only with dated evidence checked on the system. An analysis of the Annex A controls against the interventions shows where the plan does not yet cover the standard. Scope, statement of applicability and risk register are being worked out with management, and certification has not been obtained yet.

## Result

A single source of truth for the state of the network, checked against the real infrastructure by automatic drift checks, and a history of interventions that no longer depends on the memory of whoever made them. The repository holds over a hundred recorded decisions and around sixty scripts, and it is now also the documentary base of the ISO/IEC 27001 path.
