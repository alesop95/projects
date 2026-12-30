# Portal de gestión de activos de TI y cumplimiento ISO/IEC 27001

**Sector**: pyme de servicios a empresas

**Periodo**: 06/2026 - en curso

**Rol**: Head of IT, product owner y desarrollador full-stack

**Tecnologías**: Node.js y Fastify, React y Vite, TypeScript strict, PostgreSQL con Drizzle ORM, Redis y BullMQ, Keycloak, Caddy, Zod, Vitest y Playwright, Docker

## Por qué una aplicación y no una hoja de cálculo

Aplicar la ISO/IEC 27001:2022 exige un inventario de activos de TI al día, un ciclo de vida trazable para cada uno, una gestión ordenada de incidentes y vulnerabilidades, revisiones periódicas y un vínculo con los controles de la norma. Todo eso cabe en una hoja de cálculo, pero la hoja guarda el último valor escrito y no quién lo cambió, cuándo ni desde cuál. Además, el vínculo con los controles sigue siendo un trabajo manual que hay que rehacer en cada revisión.

## Cómo está hecho

```mermaid
flowchart TD
    B["Navegador"] --> C["Caddy"]
    C --> W["Aplicación React"]
    C --> A["API Fastify"]
    W -->|"acceso"| K["Keycloak"]
    A -->|"comprueba la identidad"| K
    A --> P["PostgreSQL con Drizzle"]
    A --> Q["Colas BullMQ en Redis"]
    P --> R["Registro de auditoría con cadena de hashes"]
```

Diseñé y desarrollé el portal como product owner y desarrollador full-stack. Frontend y backend están en TypeScript en modo strict, pero los tipos de TypeScript desaparecen al compilar y no dicen nada sobre lo que llega por la red. Por eso el backend Fastify valida cada entrada en tiempo de ejecución, con Zod. Drizzle lleva la misma disciplina a la base de datos, con el esquema de PostgreSQL descrito en código tipado. La autenticación está fuera de la aplicación, en Keycloak, y el portal no gestiona contraseñas propias.

## Siete estados y un registro que solo crece

Cada activo recorre un ciclo de vida de siete estados, de planificado a eliminado, y cada transición queda registrada. Junto al inventario están los incidentes, las vulnerabilidades, el calendario de revisiones periódicas y el mapeo hacia los 93 controles del Anexo A.

El registro de auditoría solo admite añadidos. Cada entrada está ligada a la anterior por un hash, y la cadena está firmada. Quien modificara una fila antigua directamente en la base de datos rompería la cadena desde ese punto; la firma hace falta porque, sin ella, los hashes se podrían recalcular. Conviene tener clara la diferencia: el mecanismo hace detectable la alteración, no la impide.

Los flujos críticos tienen pruebas unitarias y de integración, y pruebas end-to-end con Playwright.

## Estado en diciembre de 2026

El portal es un piloto interno en la red de la empresa y no está expuesto al exterior. El objetivo es reducir el trabajo de preparación de las auditorías; el efecto aún no se ha medido.
