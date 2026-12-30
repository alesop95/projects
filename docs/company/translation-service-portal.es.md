# Scenia®: portal SaaS multilingüe para un servicio de traducción

!!! tip "Producto público y marca registrada"
    Scenia® está en producción en [scenia.it](https://scenia.it/) y es una marca registrada de la empresa: a diferencia de los demás proyectos de esta sección, el nombre del producto y la dirección pública no están anonimizados. Solo permanece genérica la información interna (integraciones con terceros, procesos) que no aparece ya en el sitio público.

**Sector**: empresa de servicios lingüísticos y traducción profesional

**Periodo**: 10/2024 - en curso

**Rol**: Head of IT del proyecto; desde 2026 también desarrollo, seguridad, despliegue y decisiones de arquitectura

**Tecnologías**: Next.js (App Router), React, TypeScript strict, Prisma sobre MariaDB, Zod, JWT en cookies httpOnly, Tailwind CSS, MJML y SMTP para los correos transaccionales, subida de archivos en streaming, Jest, pnpm workspace, Node.js, PM2, Nginx y systemd en VPS; un backend Python FastAPI separado para el análisis y la estimación

## El recorrido de un encargo

Antes del portal, el cliente tenía que enviar una solicitud manual. Ahora sube los documentos, recibe una estimación en créditos, inicia el encargo y sigue su estado desde la misma interfaz. Detrás de esa secuencia el portal habla con otros sistemas: el que gestiona los proyectos de traducción y un backend Python que hace el análisis y la estimación. Una tercera conexión, con el ERP de la empresa, se diseñó y después se suspendió.

```mermaid
flowchart TD
    C["Cliente en el navegador"] --> R["Rutas: validan y autorizan"]
    R --> S["Servicios: roles y visibilidad de datos"]
    A["Composition root, uno por petición"] --> S
    S --> D["core: dominio sin framework"]
    S --> I["infra: implementaciones"]
    I --> M["MariaDB vía Prisma"]
    I --> T["Gestión de proyectos de traducción"]
    I --> E["Backend Python de estimación"]
    I -.-> G["ERP: suspendido"]
```

## Cómo está hecho

El portal es un producto de equipo, y la arquitectura por capas que se describe aquí es la del equipo. El dominio vive en `core` y no conoce Next.js; las implementaciones para la base de datos y los servicios externos están en `infra`; las rutas de `app` validan la entrada, autorizan y llaman a un servicio. Un único composition root monta los servicios en cada petición y crea las integraciones lentas solo cuando algo las usa, de modo que una página que lee de la base de datos no espera a que responda un sistema externo.

Hay cinco roles, del cliente al superadministrador, y las reglas sobre quién ve qué están en la capa de servicio. El lugar importa: al mismo dato se llega desde varias rutas, y una regla repetida en cada una acaba divergiendo. Clientes particulares, empresas y equipos se reducen a un solo concepto, el «consumer», que posee créditos prepago de dos tipos. El código de facturación trabaja así con una entidad y no con tres casos.

## La integración con el ERP, diseñada y suspendida

Entre mayo y julio de 2026 extendí al ERP el esquema de puertos y adaptadores que ya existía y fijé las reglas de dominio, cada una registrada en un ADR. Los créditos se descuentan al usuario que inicia el encargo, mientras que la factura va a su empresa. El pedido de venta se crea solo para los servicios premium, y se crea como borrador. Una protección impide iniciar dos veces el mismo encargo, y la anulación devuelve los créditos. La referencia del pedido se guarda en las transacciones de crédito que ya existían, sin una entidad nueva que mantener alineada.

Ese código nunca llegó a producción. Se retiró del entorno de pruebas y decidí mantenerlo suspendido hasta que se consolide el modelo de facturación: conectar un ERP a unas reglas que todavía cambian obliga a reescribir la integración con cada cambio.

## La estimación y el acceso al backend

El análisis preliminar de un proyecto trabaja sobre el documento original, que es el mismo para todos los idiomas de destino. Por eso fijé la regla de hacerlo una sola vez por proyecto y la vinculé a pruebas que comparan el resultado con la hoja de lógica que se usa en la empresa. La hoja es la referencia; el código tiene que dar los mismos números.

En el backend Python diseñé el control de acceso como un middleware global. Una ruta que se añada mañana queda cubierta sin que su autor tenga que acordarse, algo que un control declarado ruta por ruta no ofrece. Los tokens son distintos para las llamadas del portal, para los callbacks y para las actualizaciones de avance, cada uno con su propio ámbito.

## Operación, despliegue y documentación

El portal funciona en un VPS con Nginx, PM2 y systemd. Desde octubre de 2026 me ocupo de su mantenimiento en producción: controles de acceso, límites de frecuencia, actualización de dependencias. El despliegue sigue un procedimiento repetible, con sondas de solo lectura que registran el estado del servidor antes y después; como no escriben nada, también se pueden lanzar sin un despliegue en curso.

Introduje en el proyecto un sistema de documentación versionado junto al código, formado por ADR, fichas técnicas y memoria de trabajo. Incluye una ficha de obligaciones externas que relaciona partes del producto con el AI Act, ISO/IEC 42001 y NIS2.

## Estado en diciembre de 2026

El portal está en producción en [scenia.it](https://scenia.it/). Mi trabajo se centra sobre todo en seguridad, mantenimiento y despliegue. La integración con el ERP sigue suspendida, sin fecha para retomarla.
