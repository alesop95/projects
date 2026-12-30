# Migración y gestión del ciclo de vida de licencias de software

**Sector**: pyme de servicios a empresas

**Periodo**: 01/2025 - 03/2025

**Rol**: Head of IT, responsable de la migración y administrador de sistemas

**Tecnologías**: Windows Server 2012 R2 → Windows Server 2022, Proxmox VE, gestores de licencias de red de uso concurrente, instalación administrativa desde un recurso compartido de red

## La restricción

Una herramienta de reconocimiento óptico de caracteres (OCR) y otra de traducción asistida (CAT) usan licencias de red, que un gestor en un servidor reparte a los puestos de trabajo. El gestor del OCR funcionaba en una máquina virtual Windows Server 2012 R2, en el antiguo host de virtualización que a principios de 2025 se estaba sustituyendo por un servidor con Proxmox. Había que llevarlo a Windows Server 2022 sin dejar los puestos sin licencia. Las licencias son perpetuas; vencido el mantenimiento, la asistencia del proveedor se limitaba a activaciones y paquetes de instalación.

## Tres caminos cerrados y el bueno

```mermaid
flowchart TD
    P1["Paquete descargado por cuenta propia"] -->|"versión posterior, descartado"| P2["Paquete de la versión correcta"]
    P2 --> N["Gestor en Windows Server 2022"]
    N --> A1["Activación sin conexión"]
    N --> A2["Copia de las carpetas de licencias"]
    N --> A3["Activación en línea"]
    A1 -->|"no funcionó"| A3
    A2 -->|"inútil"| A3
    A3 --> I["Instalación administrativa en red"]
    I --> W["Primer puesto: licencia leída"]
```

El primer paquete descargable por cuenta propia instalaba un gestor de una versión posterior, incompatible con las licencias adquiridas. Lo descarté en favor del de la versión correcta. Después falló la activación sin conexión. Probé a copiar a mano las carpetas de licencias desde el servidor antiguo, pero la configuración no reside en archivos copiables. Funcionó la activación en línea.

En ese momento el gestor antiguo y el nuevo exponían el mismo número de serie. Se decidió acortar esa fase: reinstalar rápido los puestos, sin dejar ninguno sin licencia, y retirar el antiguo. Para ello preparé en el nuevo servidor un punto de instalación administrativa compartido en red, del que cada puesto toma el mismo paquete. Un error de instalación venía de datos residuales de la instalación anterior: eliminadas esas carpetas, el instalador siguió adelante.

Planteé y dirigí el trabajo, es decir, el orden de los pasos, las comprobaciones y las decisiones sobre el perímetro de las licencias, con la ayuda del equipo.

## Cómo terminó

El gestor de licencias del OCR funciona en Windows Server 2022 en la nueva infraestructura, con la misma versión de la herramienta, y el primer puesto reinstalado leyó correctamente la licencia desde el nuevo servidor. Las licencias de la herramienta CAT siguen siendo de red, servidas por un servidor.
