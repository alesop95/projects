# spanish-learning

Tutoría de español construida sobre Claude Code y una base de conocimiento local.

- **Repositorio**: [alesop95/spanish-learning](https://github.com/alesop95/spanish-learning)
- **Tecnologías**: Claude Code, Python, base de conocimiento local; previsto: Anki
- **Periodo**: 07/2026, en pausa

Un tutor de español con un solo alumno, que soy yo. No hay aplicación: hay tres agentes de Claude Code, tres comandos, dos scripts en Python y un catálogo de fuentes. Lo monté el 6 y el 7 de julio de 2026 y sigue parado en la primera de las once unidades previstas.

## Tres agentes con tres oficios distintos

Un modelo de lenguaje ya sabe español, y justo por eso puede explicar cualquier cosa sin decir de dónde la saca. Aquí el tutor no puede enseñar de memoria. Pide los extractos a `kb-retriever`, que solo tiene herramientas de lectura y debe avisar cuando los libros no cubren la pregunta, y con ellos prepara la lección, citando la entrada de `SOURCES.md` de la que proceden. Al terminar la unidad le pasa el turno a `examiner`, que pide producir algo, nunca elegir entre opciones, y espera la respuesta antes de explicar.

`examiner` distingue además dos clases de error. A quien no recuerda una palabra le conviene repasarla; quien la recuerda y la usa en mal momento necesita más práctica, y otra tarjeta no le sirve. Sin esa comprobación una unidad no puede darse por completada.

```mermaid
flowchart TD
  S["Alumno"] -->|"/learn"| T["Agente tutor"]
  T --> K["Agente kb-retriever"]
  T --> E["Agente examiner"]
  T --> F["Catálogo SOURCES.md<br/>SESSION-LOG.md"]
  K --> C["Caché Markdown con índice"]
  L["Libros y documentos, fuera de git"] --> D["doc-ingest.py"]
  D --> C
  E -->|"pregunta y corrección"| S
  E -.-> A["Anki, previsto"]
```

Los tres agentes y los comandos vienen de un paquete de mi plantilla para proyectos con agentes. Lo propio de este proyecto es el catálogo de fuentes, la obligación de citarlo, el registro de sesiones con su duración real y el mazo para Anki.

## Los libros se leen una sola vez

`doc-ingest.py` convierte PDF, documentos y hojas de cálculo a Markdown en el propio ordenador, sin llamar a ningún modelo, y guarda una huella SHA-256 de cada archivo para no volver a convertir los que no han cambiado. El agente abre primero el índice y después solo la sección que necesita. Estudié una recuperación semántica con vectores y grafo, `knowledge-mcp`, y la aplacé: para once libros digitales suponía mantener un entorno más, y con el índice bastaba. Uno de los volúmenes era un escaneado y salía vacío; si se extraen menos de 200 caracteres, el script recurre al OCR de Tesseract en inglés y español.

El repositorio es público y los libros tienen derechos de autor, así que en git solo entra el catálogo con títulos, autores y ediciones. Tampoco está el mazo compilado: está el script que lo genera, con la lista de falsos amigos dentro.

Ese mazo lo escribí porque en AnkiWeb no encontré ninguno para quien parte del italiano. Tiene 18 falsos amigos, como `burro`, que en italiano es la mantequilla, y `guardar`, que un italiano confunde con mirar, y 4 interferencias gramaticales. No todas las tarjetas son buenas: `aula` y `presunto` significan casi lo mismo en las dos lenguas, y `squadra` no existe en español. Hay que sustituirlas antes de usarlo.

## La primera lección

Saludos y presentaciones, en una sesión de 10-15 minutos, con extractos de tres libros de la colección. La comprobación encontró tres errores, todos de aplicación: la gramática era correcta, pero la fórmula estaba en el punto equivocado de la conversación. La segunda vuelta planteó otra situación, por la mañana y en registro formal, para ver que no estuviera repitiendo la respuesta recién corregida. Superada esa, la unidad quedó cerrada.

Es la única prueba de que el ciclo funciona, y abarca una persona y una unidad.

## Lo que falta

Anki nunca llegó a conectarse: el servidor MCP está configurado, pero la aplicación y su complemento no están instalados. Sin ellos, el ritmo del repaso lo decide el alumno y la repetición espaciada se queda en el papel. La unidad de falsos amigos está preparada y sin impartir.

Hay además una avería que encontré al releer el proyecto en diciembre de 2026. En octubre actualicé `doc-ingest.py` desde la plantilla sin traer el módulo que gestiona la caché, y desde entonces el script se detiene en el primer archivo. La caché de julio tampoco está ya en el disco: para retomarlo hay que recuperar antes ese módulo y volver a generarla.
