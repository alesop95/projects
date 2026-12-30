# telegram-bot

Prototipo de bot de Telegram en Python con SQLite en local y PostgreSQL en la nube.

- **Repositorio**: [alesop95/telegram-bot](https://github.com/alesop95/telegram-bot)
- **Tecnologías**: Python, API de bots de Telegram
- **Periodo**: 09/2025, en pausa

Un prototipo de bot de Telegram en Python, pensado para tener sin suscripción algunas comodidades de Telegram Premium: mensajes con botones, textos reutilizables, preferencias por usuario. El código es de septiembre de 2025 y entró en git en junio de 2026, sin más cambios desde entonces. Tal como está escrito hoy no arranca, ni en local ni en su versión para la nube: esta página cuenta el diseño y los errores que lo detienen.

## Dos arranques, los mismos comandos

```mermaid
flowchart TD
    T["Telegram"] --> L["main.py: local"]
    T --> C["main_cloud.py: nube"]
    L --> H["BotHandlers: comandos y botones"]
    C --> H
    C --> F["FastAPI: estado y métricas"]
    H -->|"llamadas directas"| S[("SQLite")]
    H -->|"falta await"| P[("PostgreSQL")]
```

La biblioteca es python-telegram-bot 20.7. El entorno se elige con el archivo que se arranca y no con una variable leída a mitad de camino: `main.py` abre un archivo SQLite y no pide nada más, mientras que `main_cloud.py` exige PostgreSQL, publica una comprobación de estado con FastAPI y cuenta peticiones y tiempos con Prometheus. El precio es la duplicación, porque los cinco manejadores de fotos, vídeos, audios, documentos y stickers están copiados en ambos archivos.

Hay ocho comandos registrados, todos en `BotHandlers`, que recibe el gestor de la base de datos en el constructor. El esquema tiene cinco tablas: usuarios, ajustes, plantillas de mensajes, mensajes programados y estadísticas. En PostgreSQL esas tablas ganan columnas JSONB, borrado en cascada y un índice parcial que solo cubre los mensajes pendientes de envío.

## Dónde se rompe la versión en la nube

Los dos gestores de base de datos tienen métodos con el mismo nombre y la documentación habla de una interfaz única. No lo es: el de SQLite es síncrono y el de PostgreSQL está hecho de corrutinas. Los comandos llaman a ambos sin `await`, así que con PostgreSQL la escritura no arranca y la lectura devuelve una corrutina en lugar de los ajustes. El envoltorio que mide los tiempos tiene el mismo fallo: está declarado `async` y nadie lo espera, de modo que a la biblioteca le llega una corrutina donde hacía falta una función.

Otros dos errores afectan también al arranque local. El código usa `filters.DOCUMENT` y `filters.STICKER`, nombres que no existen en la 20.7, y llama con `await` a un método síncrono, `run_polling`, desde un bucle de eventos que ya está en marcha. Son conclusiones sacadas de leer el código junto al fuente de la biblioteca, sin ejecutar el bot.

## Siete pruebas que nunca han arrancado

Las pruebas existen, son siete y todas cubren el gestor de PostgreSQL. El flujo de GitHub Actions las lanza contra una base de datos real en un contenedor, y solo si pasan construye la imagen Docker y despliega en Railway y Render. De las 65 ejecuciones registradas entre junio y diciembre de 2026 ninguna está en verde. El registro de la última dice por qué: Python no encuentra el paquete `src` y pytest abandona al recopilar. Al lado cae siempre también el control de seguridad, atado a una versión retirada de una acción de GitHub. El bloqueo cumplió su función: los pasos de despliegue constan como omitidos en las 65.

Además, una de las pruebas pasaría de todos modos. Comprueba que la limpieza de datos antiguos no toque los recientes, pero la consulta de limpieza lleva un `COUNT` dentro de `RETURNING`, que PostgreSQL rechaza, y el método captura la excepción y la anota en el registro. Los datos recientes siguen ahí porque no se borra nada.

## Qué hay de verdad detrás de los menús

La elección entre cinco temas se guarda, pero ningún mensaje cambia de aspecto: la función que aplica el estilo está en `formatters.py`, un módulo que nadie más importa. Para crear una plantilla el bot sugiere el comando `/save_template`, que no está registrado. Los mensajes programados tienen su tabla y un intérprete de fechas, y falta quien los envíe. Redis figura entre las dependencias y en el archivo de Docker Compose sin una sola línea que lo use.

## Por dónde retomarlo

El orden viene dado: lograr que las pruebas encuentren `src`, hacer asíncrono también el lado de SQLite para que los comandos tengan un único contrato, corregir filtros y arranque, y después añadir una prueba sobre al menos un comando. Hasta ese punto no tiene sentido hablar de despliegue. El proyecto está parado.
