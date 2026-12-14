# Migración de un software de gestión heredado a un sistema operativo con soporte

**Sector**: pyme de servicios a empresas

**Periodo**: 02/2026 - en curso

**Rol**: IT Manager, administrador de sistemas

**Tecnologías**: Ubuntu 24.04 LTS, Docker, contenedores separados para producción y pruebas, base de datos relacional (MariaDB), Proxmox VE

## Contexto

Un software de gestión histórico, hoy usado como archivo de consulta: se consulta internamente para los datos históricos. Estaba alojado dentro de la infraestructura virtualizada de la empresa.

## Qué se hizo

El software se reconstruyó en un sistema con soporte, una nueva máquina virtual Ubuntu 24.04 LTS en la infraestructura Proxmox, con la aplicación y su base de datos en contenedores. En la misma máquina funcionan dos instancias independientes, una de producción y otra de pruebas, cada una con su propia base de datos, para que los cambios se prueben antes de tocar el archivo que consultan los usuarios. La migración la dirigió el IT Manager, con la contribución del equipo.

## Resultado

Los datos históricos se pueden consultar desde una instancia que funciona sobre un sistema operativo con soporte, con un entorno de pruebas separado del de producción.
