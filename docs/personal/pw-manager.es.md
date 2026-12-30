# pw-manager

Gestor de contraseñas autoalojado en Vaultwarden, con TLS y DNS dinámico.

- **Repositorio**: [alesop95/pw-manager](https://github.com/alesop95/pw-manager)
- **Tecnologías**: Vaultwarden, Caddy, Docker Compose, deSEC (DNS dinamico)
- **Periodo**: 06/2026, en pausa

Un gestor de contraseñas alojado por cuenta propia, para no confiar la bóveda a un proveedor. El servidor es Vaultwarden, que funciona con las aplicaciones de Bitwarden ya existentes, así que no hubo que escribir ningún cliente. El stack se diseñó y se puso en servicio en junio de 2026 en una máquina virtual del plan gratuito de Oracle Cloud. Desde entonces el repositorio ha recibido casi únicamente actualizaciones de las herramientas de proyecto.

## Tres contenedores, tareas separadas

Docker Compose arranca tres servicios. Caddy es el único expuesto: termina el TLS, obtiene y renueva los certificados por sí mismo y reenvía las peticiones a Vaultwarden por la red interna. Vaultwarden guarda la bóveda cifrada en una base de datos SQLite. El tercer contenedor es un bucle de `curl` que cada cinco minutos comunica la dirección de la máquina al DNS dinámico de deSEC.

```mermaid
flowchart TD
  C["Clientes Bitwarden"] -->|"HTTPS"| P["Caddy"]
  P -->|"red interna"| V["Vaultwarden"]
  V --> D[("SQLite, bóveda cifrada")]
  U["Actualización del DNS"] --> S["deSEC"]
  E["Ente Auth"] -.->|"código TOTP"| C
  D --> B["Copia coherente"]
  B --> A["Cifrado con age"]
  A -->|"rclone"| O["Almacenamiento de objetos"]
```

El DNS iba a pasar por DuckDNS, que durante la instalación no respondía; sin un registro al día, tampoco se podía emitir el certificado. El cambio a deSEC resolvió las dos cosas. También la máquina es un plan B, porque las instancias ARM gratuitas estaban agotadas. La x86 que se obtuvo en su lugar tiene menos recursos, y los registros de los contenedores se limitan a tres archivos de 10 MB cada uno para no llenarle el disco.

## El segundo factor está fuera de la bóveda

Vaultwarden también podría generar los códigos TOTP. Guardarlos ahí habría juntado contraseñas y segundo factor en un mismo sitio, así que los códigos están en Ente Auth, una aplicación independiente. El servidor nunca ve la contraseña maestra: la clave que abre la bóveda se deriva en el dispositivo y lo que llega al servidor ya va cifrado.

## Se copia solo lo que no se puede rehacer

Una imagen completa de la máquina no habría cabido en el espacio gratuito, y tampoco hacía falta: la configuración y los contenedores se reconstruyen desde el repositorio, la base de datos no. `vw-backup.sh` hace una copia coherente con el comando `.backup` de SQLite, sin parar el servicio, la cifra con age, la sube con rclone y borra las copias que superan la antigüedad configurada. La máquina solo tiene la clave pública, con la que puede cifrar pero no descifrar. Para escribir en el almacenamiento de objetos usa la identidad que la nube asigna a la instancia, de modo que en el disco no quedan credenciales. Por el mismo motivo se descartó MEGA, que las habría exigido.

## El proyecto es público, la instancia no

El archivo Compose y el Caddyfile leen sus valores de variables de entorno, los scripts de un archivo de configuración, y el repositorio contiene solo la plantilla de cada uno. Un detalle obligó a corregir: `.gitignore` protege de los commits, pero no de copiar la carpeta a un disco externo, así que la clave de acceso a la máquina se sacó del proyecto.

## Qué se ha probado

No hay pruebas automáticas. En junio se comprobaron a mano la restauración de la base de datos desde una copia descargada y descifrada, la recuperación del acceso a la máquina y el arranque de los contenedores tras un reinicio. `status.sh` resume en una pantalla contenedores, disco, caducidad del certificado, DNS y últimas copias, pero hay que lanzarlo a mano. El registro de decisiones pide repetir la restauración de forma periódica, y después de la primera no consta ninguna más.
