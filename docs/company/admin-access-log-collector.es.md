# Colector central de los accesos de los administradores de sistemas

**Sector**: pyme de servicios a empresas

**Periodo**: 09/2026 - en curso

**Rol**: IT Manager, diseñador y desarrollador

**Tecnologías**: Debian 13, Proxmox VE, Python, Bash, PowerShell, pytest, systemd, rsyslog, SQLite, nginx, Microsoft Graph, OpenSSL, RFC 3161 timestamps, SHA-256

## Contexto

Hacía falta un punto de recogida central, separado de los administradores, para los logs de acceso, con prueba de integridad.

## Qué se hizo

Diseñé y desarrollé un colector de código abierto en una máquina virtual Debian 13 en Proxmox, a partir de un modelo de custodia que decidí yo: quien es administrador de sistemas no custodia la prueba de sus propios accesos, y el sistema se divide en tres niveles, recogida, prueba y análisis. Escribí los módulos de recogida, prueba, cadena de integridad y consulta, los runbooks de cada fuente y la matriz que compara la cobertura con todo el inventario de red, en la que cada nodo tiene un resultado motivado. Las fuentes son hipervisor, firewall, NAS, consola de gestión de servidores, red y, más recientemente, los puestos Windows, con perfiles por rol y un piloto. Para los switches gestionados desde la nube, un poller con diario duradero consulta la API del fabricante. Los resultados se consultan en local mediante una página servida por nginx, y un observador envía los avisos a través de Microsoft Graph.

La cadena de integridad es reanudable: una auditoría diaria produce un paquete verificable sin los originales, lo vincula a un sello de tiempo RFC 3161, lo sella y está preparada para copiarlo a un depósito separado releyéndolo, pero la custodia en un depósito externo aún no está activa. El despliegue de los servicios en la máquina está sujeto a un plan con huella, a una copia de seguridad y a un retorno manual que conserva los cambios ajenos. Un piloto de observabilidad Linux con Grafana Loki me llevó a condicionar el transporte de los logs a la prueba de una cola duradera con límite de espacio. Valoré y descarté un SIEM generalista con una comparación escrita. El proyecto tiene un segundo coautor; las configuraciones de las fuentes pertenecen al proyecto de documentación de red y las intervenciones en equipos reales las realiza el operador.

## Resultado

El proyecto sigue en curso; las garantías que ofrecerá se declaran una por una y se verifican con pruebas automáticas, mientras que la prueba de aceptación está en curso. La suite de pruebas incluye mutaciones introducidas a propósito para comprobar que las pruebas las detectan, y los perfiles Windows se comprueban con pruebas automáticas, mientras que el piloto en una máquina aislada está en curso.
