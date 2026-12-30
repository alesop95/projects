# harmony-book

Cadena tipográfica y de compilación de un libro de armonía.

- **Repositorio**: [alesop95/harmony-book](https://github.com/alesop95/harmony-book)
- **Tecnologías**: LuaLaTeX (memoir), LilyPond, biblatex y biber, TinyTeX, Python, SQLite FTS5, Ollama
- **Periodo**: 06/2026 - en curso

Un libro de armonía en proceso de escritura, y las herramientas construidas para escribirlo. El repositorio es público y contiene la composición tipográfica, la compilación, el método de investigación y algunos programas de teoría musical. El manuscrito no está, porque el libro se destina a la venta: capítulos, partituras, bibliografía y notas de lectura viven en carpetas que git ignora, y quien clona el repositorio compila un documento de prueba en lugar del libro.

## De la fuente al PDF

```mermaid
flowchart TD
    M["Capítulos .lytex"] --> K["Control de inclusiones y citas"]
    B["Bibliografía .bib"] --> K
    M --> LB["lilypond-book"]
    S["Partituras .ly"] --> LB
    LB --> L["LuaLaTeX, clase memoir"]
    B --> BB["biber"]
    L --> BB
    L --> I["Índice y glosario"]
    BB --> P["PDF"]
    I --> P
```

La primera idea era más amplia: Quarto y Pandoc para obtener PDF, EPUB y web de una misma fuente, con Docker y compilación en GitHub. Se aplazó porque añadía una capa entre el texto y la página justo cuando lo que había que controlar era la página. LuaLaTeX ganó a pdfLaTeX por las fuentes OpenType y la microtipografía; LilyPond, a MusiXTeX por la calidad de las partituras y la comodidad al escribirlas. Las fuentes se podrán reutilizar si algún día hace falta una edición web.

El entorno TeX es TinyTeX, instalado a partir de una lista de paquetes. Hay scripts para Windows y para Linux, pero la compilación solo se ha probado en Windows. Antes de compilar, un control recorre las inclusiones y avisa de citas sin entrada, claves duplicadas y capítulos escritos que nunca se añadieron al libro.

## Programas que cambiaron el texto

Dos scripts calculan afirmaciones del libro, y los dos cambiaron lo que dice el libro.

El primero cuenta los tritonos que contienen las escalas. La idea inicial era que la pareja de tritonos de una menor melódica bastaba para reconocerla. El recuento dice que no: Do y Fa sostenido menor melódica contienen la misma pareja, Fa-Si y Mib-La. El motivo cabe en una línea, porque un tritono divide la octava por la mitad y, trasladado un tritono, vuelve sobre sí mismo; ningún método basado solo en tritonos podrá distinguir una escala de la que está a seis semitonos. Con las menores armónicas es peor: cuatro escalas por cada pareja.

El segundo parte de una tonalidad mayor, convierte en dominantes los acordes de séptima alterando una sola nota y lee la escala resultante. En la primera versión exigía a toda dominante la quinta justa, como hacen los manuales. El libro sostiene que lo que hace a una dominante es el tritono entre tercera y séptima. Con esa definición también el séptimo grado se convierte en dominante con una sola alteración, y aparece la escala napolitana menor, un tema que hasta entonces estaba aparcado por falta de fuentes. De ahí la regla: el código usa las definiciones del libro, y un resultado extraño se trata primero como error del programa y después como hallazgo.

## Qué significa haber leído una fuente

Una paráfrasis de un estudioso, encontrada en un artículo ajeno, había acabado en las notas como si fueran palabras suyas. De ese error salen cuatro niveles: leída entera, leída en parte, verificada solo en sus datos bibliográficos, simplemente mencionada. Solo los dos primeros autorizan a citar el contenido; el último no da derecho ni a la entrada en la bibliografía.

```mermaid
flowchart TD
    C["Libros, en buena parte escaneados"] --> T{"¿El PDF tiene texto?"}
    T -->|"sí"| E["Extracción del texto"]
    T -->|"no"| V["Lectura de las páginas útiles"]
    T -->|"no"| O["OCR"]
    E --> N["Índice SQLite FTS5"]
    O --> N
    N --> G["Modelo local en GPU"]
    G --> A["Ficha automática, sin revisar"]
    A --> R["Cotejo con la página original"]
    V --> F["Fuente con nivel de verificación"]
    R --> F
```

Para buscar un tema en los primeros 29 libros bastó casi siempre con extraer el texto con `pdftotext`; seis obligaron a mirar las páginas. Cuando la tarea pasó a ser leer todo el corpus entró un modelo de lenguaje local. No aporta citas propias: indica el número de un fragmento y el programa copia de ahí el texto original, de modo que una cita inventada no pasa. La interpretación puede ser errónea, y ya ha ocurrido, por lo que las fichas automáticas nacen sin revisar.

El modelo se ejecuta en una máquina con GPU compartida, donde los textos no deben dejar rastro. Guardarlos en una carpeta en memoria parecía suficiente hasta que se tuvo en cuenta el swap, que escribe la memoria en disco. Ahora el servicio solo arranca si el swap y la suspensión quedan excluidos para su proceso, y el kernel, a través de Landlock, le niega escribir en el disco.

## Estado

El trabajo de octubre y noviembre de 2026 fue casi todo lectura. La secuencia acordada es terminar el corpus, ordenar el índice y después retomar la redacción pieza a pieza. El último punto de reanudación es del 12 de noviembre, con una fuente todavía abierta; desde entonces el repositorio solo ha recibido mantenimiento. Cuánto ha avanzado el texto no se ve desde aquí, y es intencionado.
