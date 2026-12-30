# Cumplimentación asistida de cuestionarios de seguridad y privacidad y base documental de la empresa

**Sector**: pyme de servicios a empresas

**Periodo**: 08/2026 - en curso

**Rol**: Head of IT, creador y único desarrollador

**Tecnologías**: Python, openpyxl, python-docx, pypdf, pytest, TF-IDF en Python puro, modelo de embeddings bge-m3 y modelo de lenguaje local en GPU, JSON y JSONL, PowerShell y Bash

## Las mismas preguntas, escritas cada vez de otra manera

En la cualificación de proveedores llegan cuestionarios en Excel, checklists en Word sobre el tratamiento de datos, nombramientos, formularios de notificación de brechas. Las preguntas se parecen de un documento a otro pero la formulación cambia, y dos respuestas distintas a la misma pregunta son peores que una respuesta lenta. Cada respuesta tiene que ser coherente con las ya dadas y con lo que la empresa hace de verdad.

## Del documento recibido al borrador

```mermaid
flowchart TD
    A["Documento recibido, Excel o Word"] --> B["Reconocimiento de la estructura"]
    B --> C["Búsqueda en la base de respuestas"]
    K["Pares pregunta-respuesta"] --> C
    C --> D["Borrador en el archivo original"]
    P["Corpus de documentos de la empresa"] --> Q["Filtro de confidencialidad"]
    Q --> R["Lectura local e índice semántico"]
    R --> S["Pruebas con cita literal"]
    D --> V["Revisión humana"]
    S --> V
    V --> K
```

La pipeline reconoce por sí misma la estructura del archivo, busca las respuestas en una base de pares pregunta-respuesta y escribe un borrador dentro del documento original, del que se conservan formato, estilos y celdas. Las respuestas validadas por quien revisa vuelven a la base, que así crece solo con texto aprobado.

La correspondencia entre preguntas es un TF-IDF escrito en Python puro: da más peso a las palabras raras, de modo que «subencargado» cuenta y «empresa» casi nada. A diferencia de un modelo de lenguaje, ante la misma pregunta da siempre el mismo resultado, y cuando propone una respuesta equivocada se ve qué palabras lo llevaron hasta ahí. Las dependencias de ejecución son tres, las bibliotecas que leen y escriben los formatos ofimáticos.

## El número de la pregunta no es una dirección

En las checklists de Word las preguntas están numeradas, y el número parece la clave natural a la que enganchar la respuesta. Pero si la numeración da un salto, de 11 a 13, todas las respuestas siguientes se desplazan un puesto. El documento sigue ordenado y verosímil, no aparece ningún error, y cada respuesta queda bajo la pregunta equivocada. Por eso la respuesta se asocia a la posición en la tabla, y el número visible no se tiene en cuenta.

## Las pruebas junto a las respuestas

Desde noviembre el proyecto es un sistema documental más amplio. Una afirmación declarada a un cliente debe remontarse a lo que la sostiene, así que añadí un corpus de documentos técnicos y organizativos, unos 5.600 a 19 de noviembre de 2026. Un filtro de confidencialidad oculta primero los datos sensibles, y después un modelo de lenguaje lee el corpus en local, en GPU, y bge-m3 lo indexa por significado.

Junto a cada respuesta el revisor encuentra las pruebas sacadas del corpus. Cada una lleva una cita, que debe encontrarse palabra por palabra en el documento de origen. Es un control que un programa sabe hacer comparando cadenas, y detecta el defecto típico de un modelo de lenguaje, la cita verosímil que nadie escribió nunca. Los dos motores quedan así cada uno en su sitio: el léxico propone respuestas ya aprobadas, el semántico encuentra documentos, y la decisión es de quien revisa.

Por último, un generador convierte un contenido en un documento maquetado con el estilo de la empresa, exportable a Word y a PDF.

## El código a un lado, los datos al otro

El repositorio contiene solo el sistema. La base de conocimiento y los documentos recibidos están fuera, en una raíz declarada en la configuración local, y controles automáticos verifican que ningún contenido ajeno y ningún dato de la empresa entre en los archivos versionados. De ahí que las pruebas en pytest se ejecuten sobre documentos inventados. Construirlos lleva algo de trabajo, pero un caso difícil, como el salto de numeración, se escribe a propósito en lugar de esperar a que ocurra.

## Estado

La rama de Excel está en uso. La rama de Word se ha probado con una checklist real, y la daré por cerrada cuando la revisión humana de ese resultado esté completa. Lo que la herramienta entrega es un borrador, y el paso siguiente es la revisión de una persona.
