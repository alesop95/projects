# Migración de un software de gestión heredado a un sistema operativo con soporte

**Sector**: pyme de servicios a empresas

**Periodo**: 02/2026 - en curso

**Rol**: Head of IT, administrador de sistemas

**Tecnologías**: Ubuntu 24.04 LTS, Docker, contenedores separados para producción y pruebas, base de datos relacional (MariaDB), Proxmox VE

## Un archivo que tiene que seguir siendo legible

Un software de gestión histórico sirve hoy, internamente, como archivo de consulta. La aplicación vivía en la infraestructura virtualizada de la empresa y había que llevarla a un sistema operativo con soporte.

## Dos instancias en la misma máquina

```mermaid
flowchart TD
    V["VM Ubuntu 24.04 LTS en Proxmox"] --> E["Instancia de producción"]
    V --> C["Instancia de pruebas"]
    E --> A1["Contenedor de la aplicación"]
    A1 --> D1["Contenedor MariaDB"]
    C --> A2["Contenedor de la aplicación"]
    A2 --> D2["Contenedor MariaDB"]
```

El software se reconstruyó en una máquina virtual nueva, con la aplicación y su base de datos MariaDB en contenedores. El contenedor mantiene juntas la aplicación antigua y las versiones de las que depende, mientras que el sistema de debajo puede actualizarse sin arrastrar esas restricciones.

Producción y pruebas tienen cada una su propia base de datos. Con una compartida, una prueba habría podido alterar el archivo que consultan los usuarios; así cada cambio se prueba antes con datos separados. Las dos instancias comparten, eso sí, la misma máquina, y un reinicio las detiene a ambas.

Dirigí la migración como Head of IT, con la contribución del equipo.

## Estado en diciembre de 2026

Los datos históricos se consultan desde una instancia que funciona sobre un sistema operativo con soporte. El proyecto sigue en curso.
