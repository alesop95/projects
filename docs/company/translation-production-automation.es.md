# Automatizaciones para la producción lingüística

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2024 - en curso

**Rol**: Head of IT, desarrollador de scripts, responsable de encargo del nuevo destino de la copia de seguridad en un NAS

**Tecnologías**: PowerShell, AutoHotkey, Programador de tareas de Windows, Python, spaCy, NLTK, openpyxl, recurso compartido de red

## Antes y después de la traducción

Un sitio web descargado, un PDF, un XML exportado de otro programa: el material que llega para traducir rara vez está listo para la herramienta de traducción, y las herramientas del oficio no siempre aceptan órdenes de un programa. Estas automatizaciones trabajan en los dos extremos. Un grupo de scripts en Python prepara los textos y los recompone después de la traducción; un segundo grupo, en PowerShell y AutoHotkey, exporta las memorias de traducción para la copia de seguridad.

```mermaid
flowchart TD
    A["Tarea programada de Windows"] --> P["Script de PowerShell"]
    P --> D["Carpeta con la fecha"]
    P --> X["Archivo de configuración: nueva ruta"]
    P --> K["AutoHotkey"]
    P --> R["Registro y conservación en días"]
    K --> E["Exportador del proveedor"]
    X --> E
    E --> D
    D -.-> N["NAS de la empresa: previsto"]
```

## El esqueleto con marcadores

La colección reúne unos veinte scripts, escritos entre octubre de 2024 y septiembre de 2025 para proyectos concretos, y es un trabajo de equipo. De mi parte son la extracción de texto de HTML, PDF, XML, Word y Excel, las conversiones y el flujo del esqueleto, que es la pieza más interesante.

El problema es devolver un archivo idéntico al original en todo salvo en las frases. El script extrae el texto y deja en su lugar un marcador numerado: el resultado es un esqueleto, que nadie toca, y una lista de frases para traducir. Terminada la traducción, cada frase vuelve a su número. El riesgo es que por el camino se pierda o se parta una línea, porque a partir de ese punto todas las frases acabarían en el lugar equivocado, en un archivo que se abre sin errores. Por eso el flujo cuenta los elementos antes y después, y los dos números tienen que coincidir.

Los demás scripts resuelven molestias menores: dividir un Excel demasiado grande, reducir por muestreo una memoria de traducción, encontrar las líneas que superan la longitud admitida. Uno extrae n-gramas con spaCy y NLTK, para ver qué expresiones se repiten en un texto y acordar la terminología antes de empezar.

## Manejar un programa que no está pensado para eso

Las memorias de traducción están en el servidor compartido de la herramienta CAT, y el programa del proveedor para exportarlas solo tiene interfaz gráfica. En noviembre de 2025 construí la automatización alrededor de ese programa. El script de PowerShell crea la carpeta con la fecha, reescribe la ruta de destino en el archivo de configuración del trabajo y luego cede el paso a AutoHotkey, que pulsa los botones en lugar de una persona. El script lleva además un registro, que rota cuando crece, y elimina las copias que superan los días de conservación fijados.

Manejar una ventana es la menos sólida de las soluciones imaginables: basta una actualización que mueva un botón. La elegí porque el exportador no ofrece una interfaz programable, y procuré reducir la parte frágil. Todo lo que se puede hacer fuera de la ventana, es decir, carpetas, rutas, registro y limpieza, lo hace PowerShell; a AutoHotkey le queda lanzar la exportación. Una prueba aparte comprueba los requisitos antes de programar la tarea.

El verdadero tropiezo fue el archivo de configuración. Había escrito la primera versión suponiendo su estructura, y la real era distinta: la parte que reescribe la ruta se adaptó después de abrirlo y leerlo. En total son cuatro archivos, unas mil trescientas líneas.

## Estado en diciembre de 2026

El flujo de exportación se construyó y ahora hay que llevarlo a un destino nuevo, un NAS de la empresa con acceso restringido y transporte cifrado, del que soy el responsable del encargo. El código de la nueva exportación todavía no está integrado. Los scripts de preparación sirvieron en los proyectos de 2024 y 2025 y ya no se desarrollan.
