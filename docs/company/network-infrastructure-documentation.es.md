# Diseño y documentación de la red corporativa

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2024 - en curso; repositorio de documentación desde 06/2026

**Rol**: Head of IT, responsable técnico de la red y de los proveedores de TI

**Tecnologías**: VLAN 802.1Q, firewall de sede, VPN IPsec site-to-site, Wi-Fi 7 gestionado en la nube, Proxmox VE y su API REST, plataformas RMM y EDR, Microsoft 365 con SPF, DKIM y DMARC, autoridad de certificación interna, recogida centralizada de registros, Netdata, PowerShell, Python, topología en JSON como fuente de verdad con mapa generado, ISO/IEC 27001:2022

## El punto de partida

Cuando asumí la TI, la historia de la red no tenía documentación centralizada. Para saber por qué un enlace estaba hecho de cierta manera había que preguntárselo a quien lo había montado, y faltaba una imagen fiable del estado actual desde la que partir. Desde 2024 he llevado los cambios estructurales, de la nueva línea de fibra al servidor de virtualización. En junio de 2026 los pasé a un repositorio que reconstruye la red desde 2023 y la describe tal como es hoy.

## La topología se escribe, el mapa se genera

La topología está en un archivo JSON versionado, el único sitio donde se modifica. De ahí sale el mapa interactivo, que por tanto no puede mostrar una red distinta de la del archivo, y cada cambio se lee como diferencia entre dos versiones, línea a línea, con la fecha y el motivo del commit. Un esquema dibujado a mano no da ninguna de las dos cosas: a los pocos meses ya no se sabe si está viejo el dibujo o si ha cambiado la red.

Queda el caso en que el viejo es el archivo. Por eso varios scripts leen el estado real: uno en PowerShell consulta la API REST de Proxmox VE y otros las consolas de la plataforma RMM y del EDR. Una comparación señala los puntos en que documentación e infraestructura no coinciden. Una divergencia puede significar dos cosas opuestas, un cambio hecho y nunca anotado o una anotación equivocada, y cuál de las dos es lo decide una persona.

```mermaid
flowchart TD
    A["Cambio decidido y aplicado"] --> B["Topología en JSON, versionada"]
    B --> C["Mapa interactivo generado"]
    B --> D["Comparación de deriva"]
    E["API y consolas de las plataformas"] --> F["Scripts de lectura"]
    F --> D
    D --> G["Lista de divergencias"]
    G --> H["Revisión del responsable"]
    H --> A
    H --> B
```

Los secretos operativos quedan fuera del repositorio y cada herramienta tiene su propio token, con el privilegio mínimo que necesita. Da más trabajo que una credencial compartida, pero un token se puede revocar sin parar las demás herramientas.

## La red

La segmentación en VLAN sigue la clase de dispositivo, de modo que las reglas se escriben entre grupos y no aparato por aparato. La Wi-Fi se gestiona en la nube. El correo usa SPF, DKIM y DMARC, y una autoridad de certificación interna firma los certificados de los servicios internos. La telefonía ha pasado a una centralita en la nube con softphone, y la centralita física se retiró en julio de 2026.

En el mismo repositorio están la monitorización de las máquinas, la cualificación de proveedores, también en lo relativo al RGPD, y una auditoría del nivel físico y eléctrico, del cableado a la continuidad. La recogida de los registros de los administradores tiene [página propia](admin-access-log-collector.md).

## El camino ISO/IEC 27001 como registro

El camino hacia la certificación ISO/IEC 27001:2022 sigue la misma idea que la topología: un registro estructurado del que se generan las vistas legibles. Contiene unas cincuenta intervenciones en cuatro fases, cada una con su responsable, los controles del Annex A a los que responde y la prueba de cierre. Una intervención se cierra solo con una prueba fechada y comprobada en el sistema; no basta con declarar que el trabajo está hecho.

El registro se lee en los dos sentidos. Desde la intervención se llega a los controles que satisface, y desde la lista de controles se vuelve a las intervenciones, que es como el plan se compara con la norma. La parte técnica es mía, la dirección aprueba el alcance y los riesgos. La certificación es el objetivo de un camino que sigue en curso.

## Quién decide y quién escribe

Decido los cambios, los aplico en los equipos o los apruebo, trato con el proveedor de asistencia y con los demás proveedores, y respondo ante la dirección. Documentos, scripts y comprobaciones los redactan en buena parte agentes de IA bajo reglas escritas, y cada cambio y cada commit pasan por mí.

En diciembre de 2026 el repositorio reúne más de cien decisiones registradas y unos sesenta scripts. La configuración de un equipo dice cómo está hecho; por qué está hecho así solo consta en la decisión.
