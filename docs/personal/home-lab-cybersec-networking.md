# home-lab-cybersec-networking

Rete domestica segmentata con firewall OPNsense, VLAN e servizi self-hosted.

- **Repository**: [alesop95/home-lab-cybersec-networking](https://github.com/alesop95/home-lab-cybersec-networking)
- **Tecnologie**: OPNsense, VLAN 802.1Q, TrueNAS SCALE, ZFS; previsti: Proxmox, Wazuh, Suricata, Unbound, AdGuard Home, WireGuard
- **Periodo**: 01/2026 - in corso

Progettazione documentata di una rete domestica segmentata: firewall dedicato OPNsense, VLAN, monitoraggio di sicurezza e servizi self-hosted, su una linea in fibra il cui modem non si può sostituire né mettere in bridge. Il firewall sta quindi a valle del modem, con un doppio NAT accettato come vincolo. Il repository contiene la documentazione, anonimizzata e verificata da un controllo automatico, e gli strumenti che la producono.

Stato: in corso. Il firewall ha il sistema operativo installato e la configurazione di rete è ancora da fare; switch e access point sono scelti, ma l'acquisto non è attestato. Il NAS, nato da hardware dismesso, ha TrueNAS installato e un pool ZFS in specchio su due NVMe creato; restano da configurare utenti, permessi e condivisioni.
