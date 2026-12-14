# home-lab-cybersec-networking

Red doméstica segmentada con firewall OPNsense, VLAN y servicios autoalojados.

- **Repositorio**: [alesop95/home-lab-cybersec-networking](https://github.com/alesop95/home-lab-cybersec-networking)
- **Tecnologías**: OPNsense, VLAN 802.1Q, TrueNAS SCALE, ZFS; previsti: Proxmox, Wazuh, Suricata, Unbound, AdGuard Home, WireGuard
- **Periodo**: 01/2026 - en curso

Diseño documentado de una red doméstica segmentada: firewall dedicado OPNsense, VLAN, monitorización de seguridad y servicios self-hosted, sobre una línea de fibra cuyo módem no se puede sustituir ni poner en modo bridge. Por eso el firewall está detrás del módem, con un doble NAT aceptado como restricción. El repositorio contiene la documentación, anonimizada y verificada por un control automático, y las herramientas que la producen.

Estado: en curso. El firewall tiene el sistema operativo instalado y la configuración de red está todavía por hacer; el switch y los puntos de acceso están elegidos, pero su compra no está documentada. El NAS, obtenido de hardware dado de baja, tiene TrueNAS instalado y un pool ZFS en espejo sobre dos NVMe creado; quedan por configurar usuarios, permisos y recursos compartidos.
