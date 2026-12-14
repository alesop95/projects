# Backend de integración para un servicio de traducción

**Sector**: pyme de servicios a empresas

**Periodo**: 11/2025 - en curso

**Rol**: IT Manager, creación del repositorio, revisión de seguridad, autenticación de los endpoints y correcciones en el cálculo de los créditos

**Tecnologías**: Python, FastAPI, SQLite como almacén del estado de los proyectos, parsing de informes Excel y de archivos bilingües XLIFF, firma HMAC de los webhooks, pytest, integración con un sistema de gestión de proyectos de traducción de terceros, un motor de traducción automática basado en inteligencia artificial y un mecanismo de respaldo configurable para los segmentos no devueltos

## Contexto

El servicio de traducción dirigido a los clientes se apoya en un sistema de gestión de proyectos de terceros para asignar el trabajo y en un motor de traducción automática para el primer borrador. Los dos sistemas no se comunican de forma nativa en el flujo que necesita la empresa: hacía falta una capa de integración que conectara el portal de clientes con ambos, calculara los presupuestos y cubriera los casos en que el motor principal no devuelve una traducción.

## Qué se hizo

Un backend REST en Python/FastAPI que conecta el portal de clientes con el sistema de gestión de proyectos y con el motor de traducción. El flujo se divide en tres llamadas independientes. La primera crea un proyecto de solo análisis, lee su informe y calcula el presupuesto en créditos; la segunda crea el proyecto de traducción propiamente dicho; la tercera inicia en segundo plano la exportación de los archivos bilingües, hace traducir al motor de IA solo los segmentos que faltan, recurre a un mecanismo de respaldo configurable para los que el motor no devuelve, reimporta los archivos y cierra las tareas, dejando la revisión al project manager cuando el cliente ha elegido servicios adicionales. Para esos proyectos la finalización es diferida: llega de un webhook firmado y de una comprobación periódica que sobrevive a los reinicios del servicio.

El backend es un trabajo de equipo. Mi contribución: creación del repositorio, revisión de seguridad y limpieza, corrección del cálculo de los créditos, autenticación de los endpoints y verificación de los webhooks.
## Resultado

El paso entre portal, gestión de proyectos y motor de traducción es automático desde el presupuesto hasta la entrega del primer borrador, con intervención humana solo donde el servicio lo prevé, es decir, la revisión de los proyectos con servicios adicionales. La suite de pruebas del servicio contaba 164 pruebas en verde el 13 de agosto de 2026 (21 archivos de prueba, llamadas externas simuladas); el 2 de diciembre de 2026, en una rama de desarrollo, contaba 1570.
