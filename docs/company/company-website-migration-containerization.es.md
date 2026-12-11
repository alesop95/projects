# Sitio web de la empresa intrawelt.com: migración, reconstrucción y puesta en producción

**Sector**: empresa de servicios lingüísticos y traducción profesional

**Periodo**: 07/2026 - en curso

**Rol**: IT Manager y coautor: infraestructura, entornos, despliegue y seguridad; traducción del sitio en desarrollo

**Tecnologías**: Next.js, Payload CMS, PostgreSQL, TypeScript, Docker, Caddy, Proxmox VE, Microsoft Graph, Vitest, Playwright, WordPress (sitio de partida)

## Contexto

El sitio web de la empresa, [intrawelt.com](https://intrawelt.com/), funcionaba con WordPress en un alojamiento externo. La empresa decidió traerlo bajo su propio control y después reconstruirlo sobre un stack propio. Es un trabajo de equipo: el código de la aplicación es en gran parte del equipo de desarrollo, yo soy coautor y dirijo todo lo que está entre el código y la producción.

## Qué hice

**Migración.** Trasladé el sitio WordPress 1:1 del alojamiento externo a una máquina virtual interna, contenedorizado con servidor web, base de datos y proxy inverso separados. Esa copia queda en solo lectura como referencia para migrar los contenidos.

**Entornos y despliegue.** Tres ramas ligadas a tres máquinas: ramas de desarrollo por tema, staging como escaparate accesible solo desde la LAN y producción en un servidor cloud con Caddy delante y la imagen construida en la máquina de producción. Abrí y fusioné las pull requests de despliegue, incluida la de la puesta en producción, y después del lanzamiento fijé la regla de que cada corrección se desarrolla y se prueba en staging y llega a producción con una sola pull request.

**Seguridad.** Medí que el cortafuegos del sistema no protege los puertos publicados por Docker y limité la base de datos a la interfaz local, con la comprobación antes y después. Incorporé las actualizaciones de seguridad del stack (Next.js, React, sharp, Node) e hice la imagen reproducible fuera de la máquina de desarrollo, con un usuario sin privilegios y sin archivo de entorno dentro.

**Correo, datos y copias.** El correo de los formularios pasa por Microsoft Graph con un permiso limitado a un solo buzón y un certificado. La medición del tráfico no reconoce al visitante de una visita a otra, los datos recogidos se conservan doce meses (el boletín hasta la baja) y una copia nocturna se ejecuta en un contenedor dedicado hacia el almacenamiento de red.

**Traducción del sitio, en desarrollo.** Estoy construyendo la herramienta que exporta y reimporta los textos en XLIFF, guarda el estado de traducción en el CMS y protege los marcadores de los textos fijos del código.

**Método.** El repositorio trabaja con memoria versionada, registro de decisiones, pruebas automáticas (Vitest y Playwright, sobre una base de datos de prueba separada) y agentes de IA bajo reglas escritas, con commits y pushes siempre manuales. Las decisiones de infraestructura del sitio están en el proyecto de red que dirijo.

## Resultado

El nuevo sitio está en producción en intrawelt.com desde el 16/11/2026, con despliegues posteriores hasta la actualización de seguridad del 11/12/2026. Hoy se sirve en italiano; los demás idiomas y la herramienta de traducción llegarán después.
