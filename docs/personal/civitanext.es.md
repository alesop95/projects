# civitanext

Plataforma web de participación cívica para los jóvenes de una ciudad.

- **Repositorio**: privado, no consultable
- **Tecnologías**: Next.js 16, React 19, TypeScript, Prisma 7, PostgreSQL, Auth.js
- **Periodo**: 07/2026 - en curso

Plataforma web de participación cívica para los jóvenes de Civitanova Marche: eventos con RSVP, foro, propuestas con votación y cola de aprobación, cuestionarios cívicos, encuestas, perfil con carné digital, mapa de la ciudad, espacios cívicos, línea de tiempo, revista de prensa, mentoría, galería y archivo de documentos, webinars, notificaciones push y un panel de administración con estadísticas y gestión de socios. Nace de un prototipo de diseño de alta fidelidad, conservado como referencia, y está reconstruida en Next.js 16 con Prisma 7 sobre PostgreSQL y Auth.js (credenciales y Google).

Estado: las funcionalidades previstas están implementadas y en gran parte verificadas en el navegador, incluidas las medidas de protección (límites de frecuencia, validación de entradas, moderación, eliminación de la cuenta según el RGPD). La suite cuenta 353 tests (Vitest para la lógica, Playwright end-to-end sobre un Postgres real) y la CI arranca la app también en el runtime de Cloudflare Workers. La aplicación todavía no está en producción: la plataforma está elegida para el staging (Cloudflare Workers y PostgreSQL en Neon), pero el primer despliegue de staging no se ha ejecutado y quedan por configurar los secretos y las cuentas de los servicios externos.
