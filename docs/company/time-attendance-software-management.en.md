# Time and attendance software migration

**Sector**: SME providing business services

**Period**: 02/2025, completed

**Role**: Head of IT, systems administrator

**Technologies**: Windows Server 2012 → Windows Server 2022, VMware vSphere → Proxmox VE, IIS, MariaDB, networked readers, network diagnosis across VLANs

## Two problems in the same month

The time and attendance and access control system, two readers with their management software on a Windows Server 2012 virtual machine, had to leave the old virtualization host, which was being replaced by a server running Proxmox. In the same month the entrance reader stopped synchronizing clock-ins. The exit reader, connected to the first one over an RS-485 serial line in a master and slave configuration, kept working.

## The reader that did not answer

The diagnosis ruled out cables and switches. What mattered was something else: the replies to my tests came from the gateway of another VLAN and not from the device, because the workstation I was testing from sat on a different network from the reader, with no routing between the two. There was a reply, but from the wrong address, and anyone checking only whether the ping comes back would have taken it as good.

Resetting the network settings brought the reader back for a day. Then the fault returned in a form that could not be fixed in software, and the reader was replaced.

## The machine that would not start

```mermaid
flowchart TD
    A["Windows Server 2012 VM on vSphere"] --> B["Direct move to Proxmox"]
    B --> C["Reboot loop"]
    C --> D["New Windows Server 2022 VM"]
    D --> E["Web application on IIS"]
    D --> F["Databases on MariaDB"]
```

Moved as it was onto the new hypervisor, the virtual machine stayed stuck in a reboot loop. Recovering it would have put a 2012 operating system back into service. I chose to migrate the services instead, that is the web application on IIS and the databases on MariaDB, to a new machine running Windows Server 2022.

I handled the work from the software to the network and through to the migration. The firmware update of the new reader, managed separately, and its wall mounting were not part of it.

## How it ended

The migration was finished by the end of February 2025. Attendance and access control run on Windows Server 2022 on the new infrastructure, and the old host has been removed from the inventory.
