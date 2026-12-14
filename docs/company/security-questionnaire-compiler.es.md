# Cumplimentación asistida de cuestionarios de seguridad y privacidad y base documental de la empresa

**Sector**: pyme de servicios a empresas

**Periodo**: 08/2026 - en curso

**Rol**: IT Manager, creador y único desarrollador

**Tecnologías**: Python, openpyxl, python-docx, pypdf, pytest, TF-IDF en Python puro, modelo de embeddings bge-m3 y modelo de lenguaje local en GPU, JSON y JSONL, PowerShell y Bash

## Contexto

En la cualificación de proveedores, los clientes envían cuestionarios de seguridad y privacidad y documentos contractuales para cumplimentar: cuestionarios en Excel, checklists en Word sobre el tratamiento de datos por cuenta del cliente, nombramientos, formularios de notificación de brechas. Las preguntas se repiten de un cliente a otro con formulaciones distintas, y cada respuesta debe darse de forma coherente con las ya facilitadas y con la postura de seguridad real de la empresa.

## Qué se hizo

Un pipeline en Python que reconoce por sí solo la estructura del documento recibido, Excel o Word, busca las respuestas en una base de conocimiento de pares pregunta-respuesta y produce un borrador cumplimentado que conserva el formato, los estilos y las celdas del archivo original; las respuestas validadas vuelven luego a la base de conocimiento. El motor de correspondencia entre preguntas está escrito en Python puro, y las dependencias de ejecución se reducen a las tres librerías para leer y escribir los formatos de oficina. En la rama Word la respuesta se asocia a la posición en la tabla y no al número visible de la pregunta, porque tras un salto de numeración todas las respuestas se desplazarían un lugar sin ningún error visible.

Desde noviembre el proyecto se ha convertido en un sistema documental más amplio que el cumplimentador. Añadí un corpus de los documentos técnicos y organizativos de la empresa, unos 5.600 documentos a 19 de noviembre de 2026, leído en local con un modelo en GPU (lectura aún en curso a 20 de noviembre) e indexado con una búsqueda semántica: junto a cada respuesta el revisor encuentra las pruebas extraídas del corpus, con la cita que debe reencontrarse literalmente en el documento de origen, porque una afirmación declarada a un cliente debe remontarse a lo que la sostiene. El corpus pasa antes por un filtro de confidencialidad que oculta los datos sensibles. Añadí un generador que lleva un contenido a un documento maquetado con el estilo de la empresa, exportable a Word y a PDF.

Código y datos están separados por construcción: el repositorio contiene solo la maquinaria, mientras la base de conocimiento y los documentos de los clientes viven fuera, en una raíz declarada en la configuración local, y controles automáticos verifican que ningún contenido de un cliente ni ningún dato del perímetro de la empresa entre en los archivos versionados. Las pruebas se ejecutan sobre documentos inventados.

## Resultado

La cumplimentación de un cuestionario parte de un borrador coherente con las respuestas ya dadas y acompañado de pruebas, en lugar de una hoja en blanco. La rama Excel está en uso. Una checklist Word real se ha tratado con la estructura reconocida y 29 respuestas entregadas; la revisión humana completa de ese resultado es la comprobación que aún falta antes de dar por cerrada la rama Word. El proyecto es mío desde su ideación.
