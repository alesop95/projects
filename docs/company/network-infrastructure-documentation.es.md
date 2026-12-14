# Diseño y documentación de la red corporativa

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2024 - en curso; repositorio de documentación desde 06/2026

**Rol**: IT Manager, responsable técnico de la red y de los proveedores de TI

**Tecnologías**: VLAN 802.1Q, firewall de sede, VPN IPsec site-to-site, Wi-Fi 7 gestionado en la nube, Proxmox VE y su API REST, plataformas RMM y EDR, Microsoft 365 con SPF, DKIM y DMARC, autoridad de certificación interna, recogida centralizada de registros, Netdata, PowerShell, Python, topología en JSON como fuente de verdad con mapa generado, ISO/IEC 27001:2022

## Contexto

Cuando asumí la TI, la historia de la red (topología, firewall, virtualización, enlaces) no tenía una documentación centralizada: cada intervención dependía de la memoria de quien la había hecho y no existía una imagen fiable del estado actual desde la que partir. Desde 2024 he llevado los cambios estructurales, de la nueva línea de fibra al servidor de virtualización, y desde junio de 2026 los he llevado a un repositorio que reconstruye la red desde 2023 y la describe tal como es hoy.

## Qué se hizo

Soy el responsable técnico de la red: decido los cambios, los aplico yo mismo en los equipos o los apruebo, trato con el proveedor de soporte y con los demás proveedores, y respondo ante la dirección. En el repositorio trabajo con agentes de IA que redactan documentos, scripts y comprobaciones bajo reglas escritas; cada cambio y cada commit pasan por mí.

La red está segmentada en VLAN por clase de dispositivo. El Wi-Fi está gestionado en la nube, el correo usa SPF, DKIM y DMARC, un túnel IPsec une la sede con el centro de datos externo y una autoridad de certificación interna firma los certificados de los servicios internos. La telefonía migró a una centralita en la nube con softphones, y la centralita física se retiró en julio de 2026.

La topología vive en un archivo JSON versionado del que se generan el mapa de red interactivo y las comprobaciones de desviación: un script de PowerShell consulta la API REST de Proxmox VE, otros leen las consolas de la plataforma RMM y del EDR, y una comparación señala dónde divergen la documentación y la infraestructura real. Los secretos operativos quedan fuera del repositorio, con tokens de API separados y de mínimo privilegio para cada herramienta. Alrededor de la red están la monitorización de las máquinas, la recogida centralizada de los registros de acceso de los administradores, que tiene su propia página, la cualificación de los proveedores también desde el punto de vista del RGPD y una auditoría de la capa física y eléctrica, del cableado a la continuidad.

El camino hacia la certificación ISO/IEC 27001:2022 es un registro operativo en formato estructurado: unas cincuenta intervenciones en cuatro fases, desde las exposiciones que hay que cerrar de inmediato hasta la segmentación, los controles repetibles y el sistema de gestión con auditoría interna y revisión por la dirección, cada una con su prueba de cierre, su responsable y los controles del Anexo A que atiende. Del registro se generan las vistas legibles, y una intervención solo se cierra con una prueba fechada y comprobada en el sistema. Un análisis de los controles del Anexo A frente a las intervenciones muestra dónde el plan aún no cubre la norma. El alcance, la declaración de aplicabilidad y el registro de riesgos se están elaborando con la dirección, y la certificación aún no se ha obtenido.

## Resultado

Una única fuente de verdad sobre el estado de la red, contrastada con la infraestructura real mediante comprobaciones automáticas de desviación, y una historia de intervenciones que ya no depende de la memoria de quien las hizo. El repositorio reúne más de cien decisiones registradas y unos sesenta scripts, y hoy es también la base documental del camino hacia ISO/IEC 27001.
