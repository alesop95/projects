# Colector central de los accesos de los administradores de sistemas

**Sector**: empresa de servicios lingüísticos y traducción profesional

**Periodo**: 09/2026 - en curso

**Rol**: IT Manager, diseñador y desarrollador

**Tecnologías**: Debian 13, Proxmox VE, Python, pytest, systemd, RFC 3161 timestamps, SHA-256

## Contexto

La normativa italiana sobre administradores de sistemas exige registrar sus accesos y conservarlos íntegros e inalterables, y un requisito de seguridad de un cliente pedía demostrarlo. Los logs estaban dispersos en los equipos y nadie los custodiaba por separado de quien administra.

## Qué se hizo

Un colector de código abierto en una máquina virtual Debian 13 en Proxmox, diseñado a partir de un modelo de custodia: quien es administrador de sistemas no custodia la prueba de sus propios accesos, y el sistema se divide en tres niveles, recogida, prueba y análisis. Cada fuente, es decir hipervisor, firewall, NAS, consola de gestión de servidores y red, tiene un runbook con pruebas reales separadas de las pruebas locales, y una matriz verificada por una herramienta compara la cobertura con todo el inventario de red. La cadena de integridad vincula los lotes de logs a un sello de tiempo RFC 3161, los verifica criptográficamente, los sella y los copia a un depósito separado releyéndolos, con lotes reanudables hasta siete días y controles para un watchdog. La decisión de no adoptar un SIEM generalista está documentada con una comparación escrita.

## Resultado

La suite cuenta con 810 funciones de test; en el último acta de pruebas 189 pruebas en Linux salieron bien sin errores ni omisiones, y se detectaron cuatro mutaciones introducidas a propósito. El propio proyecto declara lo que aún no demuestra, como la conservación inalterable y la custodia independiente, hasta que una prueba lo confirme.
