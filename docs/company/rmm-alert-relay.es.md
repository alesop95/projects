# Reenvío de las alertas de una plataforma RMM a Telegram

**Sector**: pyme de servicios a empresas

**Periodo**: 07/2026 - en curso

**Rol**: Head of IT, diseñador y desarrollador, administrador de la plataforma

**Tecnologías**: Python, requests, OAuth2 con client credentials, API pública de una plataforma RMM, Telegram Bot API, unittest, Programador de tareas de Windows

## Una alerta en una consola la ve quien abre la consola

La plataforma RMM monitoriza los puestos de trabajo y reúne las alertas en su propia consola. Las graves tenían que llegar al equipo técnico por un canal que la gente ya tiene abierto, y ese canal era un grupo de Telegram.

## Preguntar en lugar de esperar la llamada

El camino más evidente sería un webhook: la plataforma llama a una dirección cada vez que nace una alerta. Pero esa dirección tiene que ser accesible desde Internet, y para recibir unos cuantos mensajes habría tenido que publicar un servicio, protegerlo y mantenerlo al día. Elegí el polling. El relay consulta a intervalos regulares la API de alertas activas, todas las conexiones salen desde dentro y fuera no hay nada escuchando. El precio es un retraso que como máximo equivale al intervalo entre dos ejecuciones.

Descarté también las herramientas no-code y los servicios de pago que conectan dos aplicaciones. Habrían hecho el mismo trabajo con un tercero en medio, que tendría las credenciales de la plataforma y vería pasar las alertas.

```mermaid
flowchart TD
    A["Ejecución programada"] --> B["Cliente de la plataforma, OAuth2"]
    B --> C["Alertas activas"]
    C --> D["Filtro por gravedad y organización"]
    D --> E{"¿Ya enviada?"}
    S["Estado local en archivo"] --> E
    E -->|"no"| F["Formato del mensaje"]
    F --> G["Grupo de Telegram del equipo"]
    G --> S
```

## Qué ocurre en una ejecución

La autenticación usa OAuth2 con client credentials y un ámbito limitado a la monitorización: con ese token se leen las alertas y no se da órdenes a ningún puesto. El relay se queda con los niveles de gravedad más altos y con las alertas de su propia organización.

El polling tiene un defecto que el webhook no tiene: una alerta que sigue activa reaparece en cada ejecución. Hace falta entonces una memoria, que es un archivo de estado local. La clave es el par formado por identificador y gravedad: solo con el identificador, una alerta que empeora se quedaría callada porque constaría como ya enviada. El mensaje es un HTML compacto que menciona a los responsables, de modo que la notificación llega también a quien ha silenciado el grupo.

Configuración, cliente de la plataforma, cliente de Telegram, estado, formato y orquestación están en módulos separados. Cambiar de canal supondría reescribir un cliente y el formato del mensaje.

## Pruebas y servicio

Las pruebas, una veintena, se ejecutan contra servicios externos simulados: se puede cambiar el código sin tocar la plataforma ni escribir en el grupo. Tienen un límite que conviene decir. Un servicio simulado responde como cree que responde el verdadero quien escribió la prueba, así que la última palabra la tiene siempre una alerta real que llega hasta el teléfono.

El relay está en servicio desde agosto de 2026 como tarea programada de Windows, con un procedimiento de reinicio documentado. Son unas 830 líneas entre código y pruebas. Más adelante añadí una verificación de conformidad con la ISO/IEC 27001 para el uso del proyecto.
