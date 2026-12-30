# lettore-doc

Pipeline que convierte documentación local en un archivo privado de Obsidian y pruebas anónimas de competencias.

- **Repositorio**: [alesop95/lettore-doc](https://github.com/alesop95/lettore-doc)
- **Tecnologías**: Python, PowerShell, spaCy, python-docx, graphify, Obsidian
- **Periodo**: 05/2026 - en curso

Un pipeline local que lee carpetas de documentación técnica en .docx, .txt y .md y obtiene de ellas dos productos separados: un archivo privado de Obsidian, con una nota por documento y enlaces entre las notas, y un conjunto de evidencias anónimas sobre las competencias que esos documentos demuestran. El primero no sale de la máquina. El segundo alimentó el sitio público de competencias hasta 2026; desde el 10 de diciembre ese sitio se genera a partir de un mapa escrito a mano y la exportación se niega a arrancar.

## Dos recorridos desde los mismos documentos

```mermaid
flowchart TD
    D["Documentos locales"] --> P["Lectura en tres niveles de detalle"]
    P --> E["Extracción de entidades"]
    E --> G["Grafo ponderado entre documentos"]
    G --> V["Archivo privado de Obsidian"]
    D --> S["Selección manual y preparación"]
    S --> K["graphify: grafo de conceptos"]
    K --> C["Clasificación en páginas de competencia"]
    C --> H["Revisión humana"]
    H --> F["Filtro de datos sensibles"]
    F --> X["Exportación, solo en simulación desde diciembre"]
```

Una carpeta de cien documentos de empresa supera el millón de tokens, así que ningún modelo la recibe entera. La lectura avanza por grados: primero los títulos y la jerarquía de cada archivo, después el principio y el final de las secciones y, por último, el texto completo de la única sección que hace falta. Los títulos se reconocen por el estilo de Word o por la numeración escrita a mano, que en muchos documentos italianos es la única pista.

El criterio que decidió el stack es dejar al modelo de lenguaje solo el paso en el que hay que entender el texto. Lectura, entidades, grafo, clasificación y escritura de páginas son scripts de Python con estados intermedios en JSON, que se corrigen a mano y se relanzan sin gastar tokens. En el recorrido hacia el sitio, el único paso interactivo es graphify, dentro de Claude Code.

## De dónde salen los enlaces

Las entidades se extraen con expresiones regulares ajustadas al italiano administrativo: siglas, razones sociales, códigos de proyecto, referencias normativas. Para los nombres propios interviene spaCy con el modelo italiano `it_core_news_lg`; si falta, se recurre a reglas más toscas y un aviso lo indica.

El peso de una arista entre dos documentos suma cinco señales. Las entidades compartidas valen 0,40, las referencias explícitas 0,30, y carpeta, fecha y título 0,10 cada una. Por debajo de 0,15 el enlace no aparece, y cada nota muestra ocho como máximo. Cada arista lleva una etiqueta, desde «hace referencia explícita» hasta «relación débil», para que el lector distinga una remisión escrita en el texto de un parecido estadístico. Una nueva ejecución compara las huellas de los archivos y procesa solo los que han cambiado.

## Dónde falla la clasificación

Un concepto acaba en la página de competencia que cubre la mayor parte de sus palabras. Es una regla pobre pero inspeccionable, y fue esa inspección la que reveló el defecto: cuando dos páginas empataban, ganaba la primera en el orden del menú. Ahora el script marca «por verificar» los casos con una ventaja inferior a 0,05 y los decididos por una sola palabra, e indica también la segunda candidata. Probado en un ciclo real, marcó diez casos de treinta y uno, y entre esos diez estaban los cinco errores corregidos después a mano.

Dos correcciones más ambiciosas se midieron y se desecharon. Ponderar las palabras por rareza arreglaba dos errores de seis e introducía uno nuevo; un diccionario italiano-inglés convertía los casos sin respuesta en respuestas equivocadas y seguras.

Otro error llegó hasta el sitio. Cuarenta y cuatro evidencias tenían exactamente el mismo texto, porque el extracto se tomaba del principio del documento y no del punto donde aparecía el concepto. Desde finales de julio de 2026 se busca el párrafo con más palabras del concepto, que encuentra anclaje en el 87 % de los casos frente al 11 % de la búsqueda exacta.

## La frontera con lo público

Un único script puede escribir en el repositorio del sitio, y lo hace después de sustituir empresas, personas, direcciones y nombres de máquina por marcadores. En julio la comparación previa al commit mostró que los nombres de archivo esquivaban la sustitución, y aquella publicación se anuló. Desde agosto un control recorre los archivos actuales, los cambios pendientes y el historial git del repositorio público, y un hook lo ejecuta en cada commit.

Cada evidencia lleva un identificador calculado a partir del concepto y la página, de modo que repetir la exportación no crea duplicados. Ese mismo mecanismo impedía corregir un texto ya publicado, y hicieron falta comandos explícitos para actualizar, mover y retirar.

## Estado

A finales de julio de 2026 el sitio tenía ocho dominios, treinta y una páginas y 239 evidencias, que subieron a 284 el 4 de agosto. El último ciclo, sobre diecinueve apuntes de estudio, se preparó en septiembre y se detuvo antes de graphify. En diciembre se apagó la exportación: los textos públicos se escriben y se releen a mano. Siguen disponibles el archivo privado y la simulación de la clasificación.

No hay pruebas automáticas del pipeline: hasta ahora los cambios se han verificado relanzando los scripts sobre corpus ya procesados. Los embeddings para clasificar se quedaron en una hipótesis.
