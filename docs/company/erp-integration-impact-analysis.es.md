# Análisis de impacto e integraciones en el ERP de la empresa

**Sector**: pyme de servicios a empresas

**Periodo**: 05/2025 - en curso

**Rol**: Head of IT, referente técnico ante el proveedor de desarrollo, analista de código y desarrollador de la integración

**Tecnologías**: ERP de código abierto (Python, XML-RPC, JSON-RPC (estudio)), Node.js, Express, React con Vite, TypeScript, Docker Compose, PostgreSQL, Git, SIP y WebRTC (estudio)

## De quién es el código

El ERP de la empresa lo personaliza un proveedor externo de desarrollo, que también gestiona la instancia y su entorno. A mí me corresponde entender qué hace el código de las personalizaciones antes de que nadie lo toque, conectar al ERP los demás sistemas de la empresa y orientar al proveedor con peticiones precisas. Además se está evaluando una actualización, y cada personalización hay que localizarla y valorarla antes de decidir.

## Del término a la línea de código

Las preguntas sobre el ERP llegan casi siempre en forma de palabra: un campo, una regla, una opción que un usuario ve y otro no. En un ERP modular esa palabra puede aparecer en la definición del dato, en un método que lo recalcula, en una regla de acceso y en una vista, y quien se queda en el primer resultado subestima el cambio. Por eso las herramientas que escribí parten del término y buscan todas sus apariciones en el código fuente, descargado de fuentes versionadas.

```mermaid
flowchart TD
    A["Fuentes versionadas"] --> B["Copia de análisis en solo lectura"]
    Q["Término que se busca"] --> C["Mapa de apariciones"]
    B --> C
    C --> D["Archivo, línea y commit de origen"]
    D --> E["Página por niveles: datos, lógica, seguridad, interfaz"]
    E --> F["Petición al proveedor"]
    F --> G["Entorno de pruebas"]
    G -->|"solo bajo petición explícita"| H["Producción"]
```

Cada aparición lleva un enlace permanente al archivo, a la línea y al commit que la introdujo. Un enlace a la rama actual apuntaría a otra línea tras la primera actualización; anclado al commit, la referencia sigue siendo lo que leí. Las páginas no contienen nombres de personas, de clientes ni del proveedor, así que puedo compartirlas con él sin reescribirlas.

Entre finales de noviembre y el 11 de diciembre de 2026 apliqué el método a una serie de búsquedas: entre otras, las personalizaciones contables y de facturación, las secuencias de fin de año y los efectos del nuevo texto refundido italiano del IVA y de la facturación electrónica en los flujos de la empresa.

## El prototipo con el portal de traducción

La segunda línea de trabajo conecta al ERP un portal SaaS de traducción. Un front-end React en TypeScript habla con un pequeño servicio Node.js con Express, que expone dos endpoints: uno devuelve los metadatos, es decir, contactos y productos leídos del ERP, y el otro valida los datos recibidos y crea el pedido de venta.

La alternativa era añadir controladores personalizados dentro del ERP. En una reunión de marzo de 2026 se optó por las API estándar con un usuario dedicado: quien llama queda sujeto a los permisos que el ERP aplica a ese usuario, y no se suma código que mantener en cada actualización. El coste queda fuera, en un servicio más que hay que tener en marcha. El código es un prototipo, declarado no apto para producción. Hoy usa XML-RPC. La recomendación inicial era pasar a JSON-RPC, pero el fabricante ha anunciado la retirada de ambos protocolos: antes de retomar el prototipo hay que adoptar la interfaz que los sustituye.

## Los estudios y la relación con el proveedor

Para la telefonía en la nube comparé dos escenarios, SIP y WebRTC o un troncal SIP con la centralita del operador, y estudié cómo llevar alertas e inventarios de una plataforma RMM a los tickets del ERP. Son estudios, sin código. Con el proveedor de desarrollo gestioné presupuestos, el detalle de los trabajos, tickets de alineación de la instancia de pruebas y los documentos de análisis de los flujos.

## Estado en diciembre de 2026

El método de análisis está en uso. La integración con el portal se ha quedado en prototipo, la telefonía y la plataforma RMM en fase de estudio, y la actualización del ERP sigue en evaluación.
