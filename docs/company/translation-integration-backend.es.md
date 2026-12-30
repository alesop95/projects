# Backend de integración para un servicio de traducción

**Sector**: pyme de servicios a empresas

**Periodo**: 11/2025 - en curso

**Rol**: Head of IT, creación del repositorio, revisión de seguridad, autenticación de los endpoints y correcciones en el cálculo de los créditos

**Tecnologías**: Python, FastAPI, SQLite como almacén del estado de los proyectos, parsing de informes Excel y de archivos bilingües XLIFF, firma HMAC de los webhooks, pytest, integración con un sistema de gestión de proyectos de traducción de terceros, un motor de traducción automática basado en inteligencia artificial y un mecanismo de respaldo configurable para los segmentos no devueltos

## Dos sistemas que no se hablan

El servicio de traducción se apoya en un sistema de gestión de proyectos, que asigna el trabajo y guarda los archivos, y en un motor de traducción automática que produce el primer borrador. Son productos de terceros y ninguno conoce al otro, al menos no en el flujo que necesitaba la empresa. Este backend REST en Python y FastAPI está en medio: recibe las peticiones del portal de clientes, calcula el presupuesto en créditos, dirige ambos sistemas y resuelve el caso en que el motor deja segmentos sin traducir.

```mermaid
flowchart TD
    P["Portal de clientes"] --> A["1. Análisis y presupuesto en créditos"]
    P --> B["2. Creación del proyecto"]
    P --> C["3. Traducción en segundo plano"]
    A --> G["Sistema de gestión de proyectos"]
    B --> G
    C -->|"archivos bilingües"| G
    C --> M["Motor de traducción con IA"]
    M -->|"segmentos no devueltos"| F["Respaldo configurable"]
    G -->|"webhook firmado"| H["Finalización diferida"]
    V["Comprobación periódica"] --> H
    H --> S["Estado de los proyectos en SQLite"]
```

## Tres llamadas separadas

La primera llamada crea un proyecto de solo análisis, lee el informe Excel que resulta y lo convierte en un presupuesto. La segunda crea el proyecto de traducción propiamente dicho. La tercera inicia el trabajo. La división sigue lo que hace el cliente: entre el presupuesto y el inicio hay una decisión suya, que puede llegar un minuto después o no llegar nunca, y una llamada única tendría que quedarse esperándola.

La tercera es la única larga, así que se ejecuta en segundo plano. Exporta los archivos bilingües XLIFF y envía al motor solo los segmentos que siguen vacíos, porque los ya traducidos tienen un texto que no hay que volver a pagar ni sobrescribir. Los segmentos que el motor no devuelve pasan a un mecanismo de respaldo configurable. Después los archivos se reimportan y las tareas se cierran.

Si el cliente ha elegido servicios adicionales, el flujo se detiene antes: el borrador queda en manos del project manager para la revisión.

## Cuando el trabajo termina fuera del servicio

En los proyectos con revisión humana el backend no puede saber por sí mismo cuándo ha terminado el trabajo. Se entera por dos vías. La primera es un webhook del sistema de gestión de proyectos, firmado con HMAC, que el backend verifica antes de darle crédito. La segunda es una comprobación periódica que consulta el estado y continúa donde se quedó incluso después de un reinicio del servicio.

Las dos vías se cubren entre sí. El webhook llega enseguida pero puede perderse, por ejemplo si el servicio está parado en ese momento; la comprobación periódica llega tarde pero llega. Lo que hace posible continuar es el estado de los proyectos, que está en SQLite y no en la memoria del proceso.

## Mi parte

El backend es un trabajo de equipo. Yo creé el repositorio y me ocupé de su revisión de seguridad y de su limpieza. Corregí el cálculo de los créditos, que es el punto donde un error de lógica se convierte en una cifra equivocada en el presupuesto de alguien. Trabajé en la autenticación de los endpoints y en la verificación de los webhooks.

## Cómo se prueba

La suite está en pytest y simula las llamadas a los sistemas externos, de modo que se ejecuta sin red y sin consumir traducciones. Contaba 164 pruebas en verde el 13 de agosto de 2026, en 21 archivos; el 2 de diciembre, en una rama de desarrollo, contaba 1570. El segundo número describe esa rama y no la versión en servicio. El límite de las llamadas simuladas es conocido: demuestran que el backend reacciona bien a las respuestas previstas, mientras que un cambio en el comportamiento de un proveedor solo se ve probando contra el sistema real.

## Estado en diciembre de 2026

El paso entre portal, gestión de proyectos y motor es automático desde el presupuesto hasta el primer borrador. Las personas intervienen donde el servicio lo prevé, es decir, en la revisión de los proyectos con servicios adicionales. El desarrollo sigue en curso.
