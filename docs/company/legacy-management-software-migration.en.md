# Migration of a legacy management software to a supported operating system

**Sector**: SME providing business services

**Period**: 02/2026 - ongoing

**Role**: Head of IT, systems administrator

**Technologies**: Ubuntu 24.04 LTS, Docker, separate containers for production and testing, relational database (MariaDB), Proxmox VE

## An archive that has to stay readable

A legacy management system now serves internally as a consultation archive. The application lived in the company's virtualized infrastructure and had to move to a supported operating system.

## Two instances on one machine

```mermaid
flowchart TD
    V["Ubuntu 24.04 LTS VM on Proxmox"] --> E["Production instance"]
    V --> C["Test instance"]
    E --> A1["Application container"]
    A1 --> D1["MariaDB container"]
    C --> A2["Application container"]
    A2 --> D2["MariaDB container"]
```

The software was rebuilt on a new virtual machine, with the application and its MariaDB database in containers. The container keeps the old application together with the versions it depends on, while the system underneath can be updated without inheriting those constraints.

Production and testing each have their own database. With a shared one, a trial could have altered the archive users consult; this way a change is tried first on separate data. The two instances do share the machine, though, and a reboot stops both.

I led the migration as Head of IT, with contributions from the team.

## Status as of December 2026

The historical data are consulted from an instance running on a supported operating system. The project is still ongoing.
