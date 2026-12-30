# home-lab-cybersec-networking

Proyecto de una red doméstica segmentada con firewall OPNsense, VLAN y servicios autoalojados.

- **Repositorio**: [alesop95/home-lab-cybersec-networking](https://github.com/alesop95/home-lab-cybersec-networking)
- **Tecnologías**: OPNsense, VLAN 802.1Q, TrueNAS SCALE, ZFS; previsti: Proxmox, Wazuh, Suricata, Unbound, AdGuard Home, WireGuard
- **Periodo**: 01/2026 - en curso

El proyecto de una red doméstica dividida en zonas, con un firewall dedicado, un NAS y un servidor para los servicios. En diciembre de 2026 es sobre todo un proyecto: la red todavía no existe. El firewall tiene OPNsense instalado y ninguna configuración, el NAS funciona en el banco de pruebas sin usuarios ni carpetas compartidas, y el switch y los puntos de acceso están elegidos pero sin comprar. El repositorio contiene la documentación, anonimizada, y las herramientas que la comprueban.

## El diseño

```mermaid
flowchart TD
    M["Módem del operador"] -.-> F["Firewall OPNsense, por configurar"]
    F -.-> S["Switch de capa 2 (previsto)"]
    F -.-> D["Zona expuesta (previsto)"]
    S -.-> A["Puntos de acceso (previsto)"]
    S -.-> N["NAS TrueNAS, en el banco"]
    S -.-> P["Servidor Proxmox (previsto)"]
    A -.-> W["Casa, IoT e invitados (previsto)"]
    P -.-> Z["Wazuh y DNS interno (previsto)"]
```

Todas las conexiones aparecen punteadas porque ninguno de esos cables está en servicio.

Las redes separadas son seis y cada una reúne equipos del mismo nivel de confianza: casa, servicios, dispositivos inteligentes, invitados, laboratorio y gestión. El paso de una a otra ocurre en un único punto, el firewall, que lo niega todo y abre puerto por puerto. Por eso el switch es de capa 2: uno capaz de enrutar habría creado un segundo lugar donde decidir, que habría que mantener alineado con el primero. El diseño tiene un límite declarado, porque dos equipos de la misma red se hablan a través del switch y el firewall no los ve.

## El firewall no puede ir delante

La idea inicial era conectar el firewall directamente al terminal de la fibra. Una prueba hecha por un proveedor no consiguió tráfico, y en febrero de 2026 la asistencia confirmó que en esa línea no es posible; el módem no tiene modo bridge. La explicación más probable, nunca demostrada, es que el terminal solo reconozca la dirección de hardware del módem.

El firewall queda entonces detrás, con dos traducciones de direcciones en cascada. De ahí sale una consecuencia menos evidente: el wifi del módem quedaría en el lado equivocado. Los puntos de acceso conectados tras el switch sirven para devolver los dispositivos inalámbricos a las mismas reglas; sin ellos la separación solo valdría para quien usa cable.

## Decisiones que cambiaron de rumbo

Hay 52 decisiones registradas, con las alternativas descartadas, y varias corrigen a las anteriores. OPNsense ganó a pfSense por licencia y apertura del desarrollo, y a un Linux filtrado a mano por el trabajo de ajuste y actualización que habría exigido. El coste del PC que lo aloja, en cambio, se había estimado con el precio mayorista de la energía, menos de la mitad del que llega en la factura. Rehecha la cuenta, la máquina se quedó apagada: no tenía nada conectado.

De ahí salió una comparación con alternativas en la nube y con aparatos de pocos vatios. Una pareja de servicios que parecía suficiente cayó por un detalle, porque sus dos clientes no pueden estar activos a la vez en un teléfono. La preferencia actual es el PC que ya existe, encendido por horario, si su BIOS sabe arrancarlo solo. Queda un conflicto: de noche el servidor, siempre encendido, se quedaría sin Internet.

También los discos cambiaron de sitio. Los dos NVMe iban destinados al NAS, donde una red de 1 Gbit los habría desaprovechado; pasaron al servidor, que tendrá que sostener máquinas virtuales e índices de Wazuh. El NAS trabaja con dos SSD SATA recuperados, en un espejo ZFS de 213 GiB, y un tercer disco más débil solo para el arranque: si falla se reinstala, y la configuración ya se ha exportado y comprobado tres veces.

## Lo que enseñó el banco de pruebas

El NAS sale de ordenadores retirados. La primera pareja de memorias superó cuatro pasadas de Memtest86+ y dio un error en la quinta, a las 3 horas y 46 minutos: una comprobación de una hora la habría dado por buena. Probados uno a uno, tres de los cuatro módulos fallaron. El cuarto funcionó unas veintidós horas sin errores, así que el NAS tiene 8 GB en lugar de los 16 previstos.

## Una documentación que se comprueba

Los documentos son 185, nacidos de la conversión de un archivo Word y escritos a mano desde entonces. La comparación entre el original y el resultado encontró 1.591 párrafos de 1.591, pero al hacerla apareció un defecto: el conversor vaciaba siete secciones y su informe las daba por conservadas. Desde entonces una herramienta verifica que se pueda llegar a cada página y que no haya enlaces rotos.

Otro control busca datos reales antes de cada publicación. Una vez dio el visto bueno a un archivo que había que detener, porque nadie le había dicho aún qué valores buscar. El archivo no llegó a salir y la lista se completó.

## Próximos pasos

Primero los discos y los usuarios del NAS, después el firewall y la prueba de velocidad, el switch y los puntos de acceso, y por último el servidor. Las pruebas de aceptación están escritas y ninguna se ha ejecutado. Entre ellas hay un intento de llegar al NAS desde la red de dispositivos inteligentes, que debe fallar, y una restauración completa del NAS en otra máquina.
