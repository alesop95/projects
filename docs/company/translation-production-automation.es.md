# Automatizaciones para la producción lingüística

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2024 - en curso

**Rol**: IT Manager, desarrollador de scripts, responsable de encargo del nuevo destino de la copia de seguridad en un NAS

**Tecnologías**: PowerShell, AutoHotkey, Programador de tareas de Windows, Python, spaCy, NLTK, openpyxl, recurso compartido de red

## Contexto

El trabajo de los project managers y de los traductores pasa por herramientas que no siempre ofrecen una interfaz programable, y por materiales que hay que preparar antes de la traducción: sitios web descargados, PDF, archivos XML, documentos Word y Excel. Parte de estas operaciones se repetía a mano en cada proyecto, y la copia de seguridad de las memorias de traducción se ha automatizado.

## Qué se hizo

Dos grupos de herramientas. El primero, de octubre de 2024 a septiembre de 2025, es una colección de unos veinte scripts en Python para preparar el material que se va a traducir: extracción de texto de HTML, PDF, XML, Word y Excel, división de archivos Excel grandes, reducción por muestreo de una memoria de traducción, extracción de n-gramas con spaCy y NLTK para detectar la terminología recurrente, control de líneas demasiado largas, y flujos que extraen el texto a un esqueleto con marcadores numerados y lo reinsertan después de la traducción, con recuentos de control antes y después. Los scripts de extracción y conversión y el flujo con el esqueleto son míos; una carpeta de scripts y parte de la documentación son de otros miembros del equipo.

El segundo, de noviembre de 2025, es la copia de seguridad diaria de las memorias de traducción desde el servidor compartido de la herramienta CAT: un script de PowerShell crea la carpeta con fecha, reescribe la ruta de destino en el archivo de configuración del trabajo, controla con AutoHotkey la herramienta de exportación del proveedor, que no tiene interfaz programable, escribe un registro con rotación, aplica una política de conservación en días y se ejecuta como tarea programada; una prueba de configuración verifica los requisitos antes de programarla. Son tres componentes de unas mil trescientas líneas, y tuve que adaptarlos a la estructura real del archivo de configuración de la herramienta, distinta de la que había supuesto al principio.

La copia de seguridad diaria automática de las memorias de traducción se realizó y el flujo se está llevando ahora a un nuevo destino de red: un NAS de la empresa con acceso restringido y cifrado del transporte. El código de la nueva exportación es de un colaborador y todavía no se ha integrado.

## Resultado

Las memorias de traducción tienen una copia de seguridad diaria automática con conservación controlada; llevar ese flujo a un destino nuevo es el trabajo abierto. Los scripts de preparación del material se usaron en los proyectos de 2024 y 2025 y hoy ya no se desarrollan.
