# Análisis de impacto e integraciones en el ERP de la empresa

**Sector**: pyme de servicios a empresas

**Periodo**: 05/2025 - en curso

**Rol**: IT Manager, referente técnico ante el proveedor de desarrollo, analista de código y desarrollador de la integración

**Tecnologías**: ERP de código abierto (Python, XML-RPC, JSON-RPC (estudio)), Node.js, Express, React con Vite, TypeScript, Docker Compose, PostgreSQL, Git, SIP y WebRTC (estudio)

## Contexto

El ERP de la empresa está personalizado por un proveedor externo de desarrollo y se evalúa una actualización. La instancia y su entorno son del proveedor; a mí me corresponde entender qué hace el código de las personalizaciones antes de tocarlo, conectar al ERP los demás sistemas de la empresa y orientar al proveedor con peticiones precisas.

## Qué se hizo

Construí un método repetible para el análisis de impacto del código de la instancia: herramientas propias descargan el código desde fuentes versionadas, cartografían cada aparición de un término con un enlace permanente a archivo, línea y commit que la introdujo, y generan páginas con secciones por niveles, es decir, datos, lógica, seguridad e interfaz. Las herramientas trabajan en solo lectura por defecto, y cada prueba pasa antes por un entorno de test, con el paso a producción solo bajo petición explícita. Entre finales de noviembre y el 11 de diciembre de 2026 llevé a cabo una serie de búsquedas, entre ellas personalizaciones contables y de facturación, secuencias de fin de año y efectos del nuevo texto refundido del IVA y de la facturación electrónica sobre los flujos de la empresa. Las páginas no contienen nombres de personas, de clientes ni del proveedor, de modo que se pueden compartir con él.

Desarrollé la integración de un portal SaaS de traducción con el ERP: un pequeño servicio Node.js con Express y un front-end React en TypeScript que lee del ERP contactos y productos, valida los datos y crea los pedidos de venta, con dos endpoints, uno para los metadatos y otro para la creación. La decisión, tomada en una reunión de marzo de 2026, es usar las API estándar con un usuario dedicado, sin controladores personalizados, para mantenerse dentro del modelo de seguridad del ERP. El código es un prototipo declarado no apto para producción. La recomendación es pasar a JSON-RPC.

También evalué la integración con la telefonía en la nube, comparando dos escenarios (SIP y WebRTC, y un troncal SIP con la centralita del proveedor), y estudié cómo llevar alertas e inventarios de una plataforma RMM a los tickets del ERP. Con el proveedor gestioné presupuestos, el detalle de los trabajos, tickets de alineación de la instancia de prueba y los documentos de análisis de los flujos.

## Resultado

Los cambios en la instancia se evalúan sobre un mapa del código con referencias verificables en lugar de recurrir a la memoria, y el proveedor recibe análisis que puede utilizar. La integración con el portal es un prototipo, el trabajo sobre telefonía y sobre la plataforma RMM está a nivel de estudio, y la actualización del ERP sigue en evaluación.
