# home-lab-cybersec-networking

Design of a segmented home network with an OPNsense firewall, VLANs and self-hosted services.

- **Repository**: [alesop95/home-lab-cybersec-networking](https://github.com/alesop95/home-lab-cybersec-networking)
- **Technologies**: OPNsense, VLAN 802.1Q, TrueNAS SCALE, ZFS; previsti: Proxmox, Wazuh, Suricata, Unbound, AdGuard Home, WireGuard
- **Period**: 01/2026 - ongoing

The design of a home network split into zones, with a dedicated firewall, a NAS and a server for services. As of December 2026 it is mostly a design: the network does not exist yet. The firewall has OPNsense installed and no configuration, the NAS runs on the bench with no users or shared folders, and the switch and access points have been chosen but not bought. The repository holds the documentation, anonymised, and the tools that check it.

## The layout

```mermaid
flowchart TD
    M["Operator's modem"] -.-> F["OPNsense firewall, to configure"]
    F -.-> S["Layer 2 switch (planned)"]
    F -.-> D["Exposed zone (planned)"]
    S -.-> A["Access points (planned)"]
    S -.-> N["TrueNAS NAS, on the bench"]
    S -.-> P["Proxmox server (planned)"]
    A -.-> W["Home, IoT and guests (planned)"]
    P -.-> Z["Wazuh and internal DNS (planned)"]
```

Every link is dashed because none of those cables is in service.

There are six separate networks, each grouping devices with the same level of trust: home, services, smart devices, guests, lab and management. Traffic crosses from one to another in a single place, the firewall, which denies everything and opens port by port. That is why the switch is layer 2: one that could route would have created a second place to make decisions, to be kept in step with the first. The design has a stated limit, since two devices on the same network talk through the switch and the firewall never sees them.

## The firewall cannot go in front

The first idea was to connect the firewall straight to the fibre terminal. A supplier's test got no traffic through, and in February 2026 the operator's support confirmed that it cannot be done on that line; the modem has no bridge mode. The most likely explanation, never proven, is that the terminal only accepts the modem's hardware address.

So the firewall sits behind it, with two address translations in a row. A less obvious consequence follows: the modem's own Wi-Fi would end up on the wrong side. Access points downstream of the switch are there to bring wireless devices back under the same rules; without them the separation would only apply to wired machines.

## Decisions that changed their mind

There are 52 recorded decisions, each with the alternatives it rejected, and several of them correct earlier ones. OPNsense beat pfSense on licensing and openness of development, and beat a hand-filtered Linux on the tuning and update work that would have needed. The running cost of the PC hosting it, though, had been estimated with the wholesale energy price, less than half of what the bill actually charges. Once the sum was redone the machine stayed off: nothing was connected to it.

That led to a comparison with cloud alternatives and with appliances drawing a few watts. A pair of services that looked sufficient fell on a detail, because their two clients cannot be active together on a phone. The current preference is the PC already at hand, switched on by schedule, provided its BIOS can start it unattended. One conflict remains: at night the always-on server would be left without Internet.

The disks moved too. Two NVMe drives were meant for the NAS, where a 1 Gbit network would have wasted them; they went to the server, which will have to carry virtual machines and Wazuh's indexes. The NAS runs on two salvaged SATA SSDs in a 213 GiB ZFS mirror, plus a third, weaker disk for booting only. If that one fails it gets reinstalled, and the configuration has already been exported and checked three times.

## What the bench taught

The NAS is built from retired computers. The first pair of memory modules passed four Memtest86+ passes and threw an error on the fifth, after 3 hours and 46 minutes: an hour-long check would have cleared it. Tested one at a time, three modules out of four failed. The fourth ran for about twenty-two hours without errors, so the NAS has 8 GB instead of the 16 intended.

## Documentation that gets checked

There are 185 documents, which began as a converted Word file and have been written by hand since. Comparing the original with the result found 1,591 paragraphs out of 1,591, but doing so exposed a defect: the converter was emptying seven sections while its report listed them as preserved. Since then a tool has verified that every page can be reached and that no link is broken.

Another check looks for real data before anything is published. It once cleared a file that should have been stopped, because nobody had yet told it which values to look for. The file never went out, and the list was completed.

## Next steps

The NAS disks and users come first, then the firewall and a speed test, the switch and access points, and finally the server. The acceptance tests are written and none has been run. They include an attempt to reach the NAS from the smart-device network, which must fail, and a full restore of the NAS on another machine.
