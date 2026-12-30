# Migración del software de control de presencia

**Sector**: pyme de servicios a empresas

**Periodo**: 02/2025, concluido

**Rol**: Head of IT, administrador de sistemas

**Tecnologías**: Windows Server 2012 → Windows Server 2022, VMware vSphere → Proxmox VE, IIS, MariaDB, lectores de red, diagnóstico de red entre VLAN

## Dos problemas en el mismo mes

El sistema de control de presencia y de accesos, dos lectores con su software de gestión en una máquina virtual Windows Server 2012, tenía que salir del antiguo host de virtualización, sustituido por un servidor con Proxmox. Ese mismo mes el lector de entrada dejó de sincronizar los fichajes. El de salida, conectado al primero por una línea serie RS-485 en configuración maestro y esclavo, seguía funcionando.

## El lector que no respondía

El diagnóstico descartó cables y switches. El dato importante era otro: a las pruebas respondía la puerta de enlace de otra VLAN y no el dispositivo, porque el puesto desde el que probaba estaba en una red distinta de la del lector, sin enrutamiento entre ambas. Respuesta había, pero llegaba de la dirección equivocada, y quien solo mira si el ping vuelve la habría dado por buena.

Un restablecimiento de la configuración de red devolvió el lector al funcionamiento durante un día. Después la avería volvió de una forma que no se podía resolver por software, y el lector se sustituyó.

## La máquina que no arrancaba

```mermaid
flowchart TD
    A["VM Windows Server 2012 en vSphere"] --> B["Traslado directo a Proxmox"]
    B --> C["Ciclo de reinicios"]
    C --> D["Nueva VM Windows Server 2022"]
    D --> E["Aplicación web en IIS"]
    D --> F["Bases de datos en MariaDB"]
```

Trasladada tal cual al nuevo hipervisor, la máquina virtual se quedaba atrapada en un ciclo de reinicios. Recuperarla habría devuelto al servicio un sistema operativo de 2012. Preferí migrar los servicios, es decir, la aplicación web en IIS y las bases de datos en MariaDB, a una máquina nueva con Windows Server 2022.

Me encargué del trabajo desde el software hasta la red y la migración. Quedan fuera la actualización del firmware del nuevo lector, gestionada aparte, y su montaje en la pared.

## Cómo terminó

La migración se completó antes de que terminara febrero de 2025. Presencia y accesos funcionan en Windows Server 2022 sobre la nueva infraestructura, y el antiguo host se ha retirado del inventario.
