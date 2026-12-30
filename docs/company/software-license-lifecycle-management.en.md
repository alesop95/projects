# Software license migration and lifecycle management

**Sector**: SME providing business services

**Period**: 01/2025 - 03/2025

**Role**: Head of IT, migration lead and systems administrator

**Technologies**: Windows Server 2012 R2 → Windows Server 2022, Proxmox VE, concurrent-use network license managers, administrative installation from a network share

## The constraint

An optical character recognition (OCR) tool and a computer-assisted translation (CAT) tool use network licenses, which a manager on a server hands out to the workstations. The OCR license manager ran on a Windows Server 2012 R2 virtual machine, on the old virtualization host that was being replaced in early 2025 by a server running Proxmox. It had to move to Windows Server 2022 without leaving the workstations unlicensed. The licenses are perpetual; with the maintenance expired, the vendor's support was limited to activations and installation packages.

## Three dead ends and the way through

```mermaid
flowchart TD
    P1["Package downloaded directly"] -->|"later version, discarded"| P2["Package for the correct version"]
    P2 --> N["Manager on Windows Server 2022"]
    N --> A1["Offline activation"]
    N --> A2["Copy of the license folders"]
    N --> A3["Online activation"]
    A1 -->|"failed"| A3
    A2 -->|"useless"| A3
    A3 --> I["Administrative installation over the network"]
    I --> W["First workstation: license read"]
```

The first package that could be downloaded directly installed a manager of a later version, incompatible with the licenses owned. I discarded it in favour of the one for the correct version. Offline activation was the next thing to fail. I tried copying the license folders by hand from the old server, but the configuration does not live in files that can be copied. Online activation worked.

At that point the old and the new manager exposed the same serial number. The decision was to keep that phase short: reinstall the workstations quickly, leaving none without a license, and decommission the old manager. For that I set up an administrative installation point on the new server, shared on the network, from which every workstation takes the same package. One setup error came from leftover data of the old installation: once those folders were removed, the setup ran.

I planned and led the work, meaning the order of the steps, the checks and the choices on the license perimeter, with help from the team.

## How it ended

The OCR license manager runs on Windows Server 2022 on the new infrastructure, with the same version of the tool, and the first reinstalled workstation read its license correctly from the new server. The CAT tool licenses remain network licenses, served by a server.
