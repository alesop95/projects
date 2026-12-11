# Scenia®: portal SaaS multilingüe para un servicio de traducción

!!! tip "Producto público y marca registrada"
    Scenia® está en producción en [scenia.it](https://scenia.it/) y es una marca registrada de la empresa: a diferencia de los demás proyectos de esta sección, el nombre del producto y la dirección pública no están anonimizados. Solo permanece genérica la información interna (integraciones con terceros, procesos) que no aparece ya en el sitio público.

**Sector**: empresa de servicios lingüísticos y traducción profesional

**Periodo**: 10/2024 - en curso

**Rol**: IT Manager del proyecto; desde 2026 también desarrollo, seguridad, despliegue y decisiones de arquitectura

**Tecnologías**: Next.js (App Router), React, TypeScript strict, Prisma sobre MariaDB, Zod, JWT en cookies httpOnly, Tailwind CSS, MJML y SMTP para los correos transaccionales, subida de archivos en streaming, Jest, pnpm workspace, Node.js, PM2, Nginx y systemd en VPS; un backend Python FastAPI separado para el análisis y la estimación

## Contexto

El servicio de traducción para clientes necesitaba un portal SaaS propio: el cliente sube los documentos, recibe una estimación en créditos, inicia el encargo y sigue su estado sin pasar por una solicitud manual. El portal se comunica con el sistema de gestión de proyectos de traducción, con un backend de análisis y estimación y con el ERP de la empresa.

## Cómo está hecho

El portal es un producto de equipo. La estructura de la aplicación es del resto del equipo, que escribe la mayor parte del código: una arquitectura por capas orientada al dominio, con el dominio independiente del framework (`core`), las implementaciones hacia la base de datos y los servicios externos (`infra`) y rutas mínimas que solo validan, autorizan y llaman a un servicio (`app`). Un único composition root monta los servicios en cada petición y crea de forma diferida las integraciones lentas. Las reglas de visibilidad de los datos están en la capa de servicio y no en las rutas, con cinco roles, del cliente al superadministrador. El concepto de "consumer" unifica clientes particulares, empresas y equipos, y la facturación funciona con dos tipos de créditos prepago.

## Mi contribución

Sigo el proyecto como IT Manager desde su inicio. Desde 2026 trabajo también en el código y en las decisiones de diseño, en cinco áreas.

**Integración con el ERP (2026-05 - 2026-07).** Amplié el esquema de puertos y adaptadores introducido para el ERP y tomé las decisiones de dominio que lo sostienen, cada una registrada como ADR: el cargo de los créditos al usuario con la factura a la empresa, el pedido de venta solo para los servicios premium y como borrador, la protección contra el doble inicio de un encargo y la anulación con reembolso, y la referencia del pedido registrada en las transacciones de crédito sin entidades nuevas. La integración nunca llegó a producción: tras retirarla del entorno de pruebas la suspendí con una decisión explícita, porque antes había que consolidar el modelo de facturación.

**Backend de estimación.** Fijé la regla de que el análisis preliminar de un proyecto se hace una sola vez sobre el original y no por cada idioma, con pruebas que comparan el cálculo con la hoja de lógica de la empresa. En el backend Python diseñé el control de acceso como un middleware global, para que cada petición entrante pase por un único punto, y separé los tokens de las llamadas, los callbacks y el avance, cada uno con su propio ámbito.

**Seguridad y mantenimiento en producción (2026-10 - hoy).** Trabajo sobre la seguridad y el mantenimiento en producción: controles de acceso, límites de frecuencia, actualización de las dependencias, despliegue repetible.

**Despliegue.** Un despliegue repetible, con sondas de solo lectura que comprueban el estado del servidor antes y después.

**Gobierno del proyecto.** Introduje el sistema de documentación con ADR, fichas técnicas y memoria versionada, adoptado luego por el equipo, y la ficha de obligaciones externas que relaciona el producto con el AI Act, ISO/IEC 42001 y NIS2.

## Resultado

Un portal de autoservicio en producción en [scenia.it](https://scenia.it/), con el que los clientes empresariales suben los documentos, reciben una estimación en créditos e inician el encargo. Hoy mi trabajo en el producto es sobre todo de seguridad, mantenimiento y despliegue; la integración con el ERP sigue suspendida.
