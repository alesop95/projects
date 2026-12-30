# legal-consultant

Servidor MCP local para investigar el derecho italiano desde Claude Desktop.

- **Repositorio**: [alesop95/legal-consultant](https://github.com/alesop95/legal-consultant)
- **Tecnologías**: Python, servidor MCP, SQLite FTS5 (BM25), Claude Desktop, API Open Data de Normattiva
- **Periodo**: 06/2026 - en curso

Un servidor MCP (Model Context Protocol, el protocolo con el que una aplicación ofrece herramientas a un modelo de lenguaje) en Python que pone la legislación italiana a disposición de Claude Desktop como fuente consultable, con acto y artículo citables. El razonamiento se queda en la suscripción que ya se paga, la búsqueda corre sobre un índice SQLite local y al modelo solo le llegan la pregunta y los extractos encontrados. Es una herramienta informativa, sin valor de dictamen jurídico; el objetivo declarado es presentarla a despachos de abogados.

## Del texto legal a la cita

```mermaid
flowchart TD
    A["Clon de italia-corpus"] --> P["Parser: una unidad por artículo"]
    B["API Open Data de Normattiva"] --> S["Suplemento local: leyes, códigos, textos únicos"]
    S --> P
    P --> I["Índice SQLite FTS5"]
    I --> R["BM25 ponderado y reordenación"]
    R --> M["Servidor MCP: tres herramientas"]
    M <--> C["Claude Desktop"]
    T["Tarea programada de las 6:00"] --> A
    T --> B
    V["Control de completitud"] --> I
    V --> B
```

El servidor habla por stdio y expone `cerca_normativa` (buscar), `leggi_atto` (leer un acto) e `info_corpus`. Las descripciones de las herramientas piden al modelo que busque antes de responder y que cite artículo y URN; el prompt adjunto le prohíbe la web y le hace declarar cuándo falta una norma en el corpus. En la primera prueba `info_corpus` contaba las filas del índice en cada llamada y, dentro de Claude Desktop y con la caché fría, tardaba más de cuatro minutos. Ahora lee las estadísticas que se guardan en un archivo al terminar la indexación.

La alternativa descartada era una interfaz propia con la API de pago por uso. Habría costado dinero por pregunta; aquí el precio son los límites de uso del plan y un control menor sobre las instrucciones de sistema.

## Un índice sin embeddings

La unidad indexada es el artículo, y los anexos numerados forman unidades propias: sin esa regla, las dieciocho disposiciones transitorias de la Constitución se habrían citado como artículo 139. Medido en octubre de 2026, el índice contiene 997.660 unidades de 193.109 actos distintos y ocupa 3,23 GB. Guarda una segunda copia del texto porque la necesitan tanto el extracto resaltado como la lectura del artículo completo; quitarla lo dejaría en unos 1,2 GB, a costa de perder `snippet()`.

La búsqueda es BM25 a secas. Los embeddings de BGE-M3 se descartaron porque calcularlos en CPU para más de 280.000 actos era demasiado para el ordenador de un usuario corriente. A cambio hay que guiar la fórmula: la rúbrica del artículo pesa 12, el título del acto 3, el número y el texto 1. Las palabras vacías italianas se quitan de la consulta, porque «concorso di persone nel reato» (participación en el delito) coincidía con 455.831 filas si se dejaban las preposiciones.

Una segunda pasada reordena una muestra amplia y favorece las rúbricas que cubren la pregunta y los códigos generales.

```python
oversample = max(limit * 50, 400) if dedup else limit
...
rows = sorted(
    rows,
    key=lambda r: r["score"]
    + _rubrica_bonus(r["rubrica"] or "", query_tokens)
    + _CODICE_GENERALE_BONUS.get(r["urn"], 0.0),
)
```

El mínimo de 400 filas viene de un error detectado al usar el servidor en vivo. La usura, artículo 644 del código penal, quedaba en el puesto 77 de 472 resultados brutos; la muestra crecía con el número de resultados pedidos y, al pedir uno solo, se quedaba en 50 filas. El benchmark pedía siempre ocho y no podía notarlo.

## Cuánto encuentra, y con qué preguntas

La medición es un script con 26 preguntas, cada una con el acto y el artículo esperados, ejecutado sobre el índice real y solo con actos no derogados.

| Configuración | Primer resultado | Primeros 5 | Primeros 8 |
|---|---|---|---|
| BM25 uniforme | no registrado | 13/26 | 15/26 |
| Columnas ponderadas | 10/26 | 15/26 | 19/26 |
| Pesos, palabras vacías y reordenación | 14/26 | 19/26 | 19/26 |

El perímetro es estrecho: doce respuestas esperadas están en el código civil, nueve en el penal y las otras cinco en procedimiento civil, consumo y medio ambiente. Las cifras no cambiaron al añadir las leyes ordinarias recuperadas, así que indican que nada empeoró y callan sobre lo bien que se encuentran esas leyes. Siete de las 26 preguntas quedan fuera de los ocho primeros. El artículo 110 del código penal dice «concorrono» y quien busca escribe «concorso»; el artículo 2087 del código civil, sobre seguridad en el trabajo, salía en el puesto 458. En el uso real el daño se reduce, porque el modelo suele conocer el número del artículo y lo abre con `leggi_atto`. Una búsqueda híbrida con embeddings es el camino anotado, todavía por construir.

## El hueco que ocultaba la cobertura total

En julio de 2026 otro proyecto que usaba el servidor notó que faltaba la ley 194 de 1978, sobre el aborto. Al preguntar por la interrupción del embarazo, la búsqueda daba cuatro normas sobre el tema, incluido el artículo que modifica esa ley, y nunca la ley. La cobertura global marcaba un 92,9 %, pero faltaban 9.313 de las 13.730 leyes ordinarias no derogadas, 1.584 de los 1.636 decretos-ley y la Constitución: italia-corpus replica las colecciones predefinidas de Normattiva, que no los incluyen.

Los huecos se rellenan después, desde la API oficial, con exportaciones asíncronas en Akoma Ntoso en lotes de 400 actos como máximo y media hora por noche, porque el servicio rechaza a quien consulta demasiado a menudo. Descargar los actos uno a uno habría supuesto unas 22.000 peticiones. A mediados de diciembre el suplemento tenía 2.951 archivos, de modo que la recuperación sigue en marcha.

El control de completitud compara ahora los recuentos por tipo de acto con los de la fuente y comprueba una lista de actos centinela. Un examen por materia sobre la compraventa de viviendas revisó diecisiete actos: faltaban tres, dos se recuperaron y la ley 448/1998, que la fuente no devuelve, sigue declarada como ausente. En diciembre entraron los textos únicos del IVA y del impuesto sobre la renta, de los que solo estaba el decreto de aprobación.

## Estado

El instalador para Windows trabaja sin privilegios de administrador y registra la actualización diaria, pero solo se ha ejecutado en la máquina de desarrollo. Las 32 pruebas cubren el parser, el índice, la actualización y el cliente de la fuente. «Vigente» en los resultados significa fuera de la colección de actos derogados, y conviene comprobarlo en Normattiva antes de usarlo. La jurisprudencia no ha pasado de un estudio de viabilidad: la Corte de Casación queda excluida por una prohibición escrita de quien gestiona la base de datos, la Corte Constitucional está aplazada.
