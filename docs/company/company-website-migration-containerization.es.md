# Sitio web de la empresa intrawelt.com: migración, reconstrucción y puesta en producción

**Sector**: empresa de servicios lingüísticos y traducción profesional

**Periodo**: 07/2026 - en curso

**Rol**: Head of IT y coautor: infraestructura, entornos, despliegue y seguridad; traducción del sitio en desarrollo

**Tecnologías**: Next.js, Payload CMS, PostgreSQL, TypeScript, Docker, Caddy, Proxmox VE, Microsoft Graph, Vitest, Playwright, WordPress (sitio de partida)

## De un alojamiento externo a un stack propio

El sitio web de la empresa, [intrawelt.com](https://intrawelt.com/), funcionaba con WordPress en un alojamiento externo. La empresa decidió traerlo bajo su propio control y después reconstruirlo. Es un trabajo de equipo: el código de la aplicación, Next.js con Payload CMS, es en gran parte del equipo de desarrollo; yo soy coautor y dirijo lo que está entre el código y la producción.

El primer paso fue llevar el sitio WordPress tal como estaba a una máquina virtual interna, en contenedores separados para servidor web, base de datos y proxy inverso. Esa copia sirvió de referencia para migrar los contenidos: se podía comparar página por página sin depender del alojamiento que se estaba dejando.

## Tres ramas, tres máquinas

```mermaid
flowchart TD
    S["Ramas de desarrollo por tema"] --> T["Staging, solo LAN"]
    T -->|"una sola pull request"| M["Rama de producción"]
    M --> I["Imagen construida en producción"]
    I --> N["Next.js y Payload CMS"]
    C["Caddy"] --> N
    N --> D["PostgreSQL, solo interfaz local"]
    N --> G["Microsoft Graph, correo de formularios"]
    N --> B["Copia nocturna"]
```

El staging es un escaparate accesible solo desde la red local; la producción está en un servidor cloud, con Caddy delante. La imagen se construye directamente en la máquina de producción. Abrí y fusioné las pull requests de despliegue, incluida la de la puesta en producción. Después del lanzamiento fijé una regla: cada corrección se desarrolla y se prueba en staging y llega a producción con una sola pull request. Así la rama de producción cuenta qué salió y cuándo, sin commits intermedios que interpretar.

## Lo que Docker le hace al cortafuegos

Docker escribe por su cuenta las reglas de red de los puertos que publica, y esas reglas se evalúan antes que el cortafuegos del sistema. Un puerto que el cortafuegos da por cerrado puede, por tanto, responder. Lo medí en lugar de fiarme de la configuración, y limité la base de datos a la interfaz local, con la misma comprobación antes y después.

La imagen se construye también fuera de la máquina de desarrollo, se ejecuta con un usuario sin privilegios y no contiene archivos de entorno. Incorporé también actualizaciones de seguridad del stack: Next.js, React, sharp y Node.

## Correo, datos y copias

El correo de los formularios pasa por Microsoft Graph, autenticado con un certificado y con un permiso limitado a un solo buzón. El permiso predeterminado a nivel de aplicación valdría para todos los buzones de la organización, demasiado para un formulario de contacto. Hoy la medición del tráfico no reconoce al visitante de una visita a otra. Los datos recogidos se conservan doce meses, los del boletín hasta la baja, y la copia nocturna se ejecuta en un contenedor dedicado hacia el almacenamiento de red.

## La traducción, en desarrollo

Estoy construyendo la herramienta que exporta los textos del sitio en XLIFF, el formato de intercambio de los programas de traducción, y los vuelve a importar. El estado de traducción se queda en el CMS. Lo delicado son los textos fijos del código, que contienen marcadores: si una traducción altera uno la página se rompe, y la herramienta los protege.

## Método y estado en diciembre de 2026

El repositorio tiene memoria versionada, registro de decisiones y pruebas automáticas con Vitest y Playwright sobre una base de datos de prueba separada. Los agentes de IA trabajan bajo reglas escritas, con commits y pushes siempre manuales. Las decisiones de infraestructura están en el proyecto de red que dirijo.

El nuevo sitio está en producción desde el 16/11/2026, con otros despliegues hasta diciembre. Se sirve en italiano; los demás idiomas y la herramienta de traducción llegarán después.
