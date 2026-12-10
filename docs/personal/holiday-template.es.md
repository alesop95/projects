# holiday-template

Plantilla de app web para planificar un viaje en pareja, sincronizada con Firebase.

- **Repositorio**: [alesop95/holiday-template](https://github.com/alesop95/holiday-template)
- **Tecnologías**: JavaScript (módulos ES), Firebase Firestore y Hosting, Leaflet, Python, FastAPI
- **Periodo**: 06/2026 - en curso

Plantilla para construir progressive web apps de planificación de viajes compartida entre dos personas. Un único shell HTML y JavaScript, dividido en módulos ES, gestiona el renderizado, el estado y la sincronización con Firebase y no se modifica nunca; cada viaje tiene su propia carpeta bajo `trips/` con un solo archivo de configuración para itinerario, restaurantes, marcadores del mapa y checklist. Todos los viajes comparten un proyecto de Firebase y se separan en Firestore mediante un identificador, así la checklist se sincroniza en tiempo real entre los dos dispositivos sin un backend por viaje. Cada pestaña se puede imprimir en PDF.

Junto al planificador hay cuatro servicios FastAPI, por ahora solo locales: búsqueda de vuelos (scraping de Google Flights), búsqueda de alojamiento, puntos de interés de OpenStreetMap y un servicio que los combina en una única respuesta, llamado por el shell desde una pestaña de planificación. Dos fuentes de datos de vuelos, Amadeus y Kiwi Tequila, se integraron y después se eliminaron cuando cerraron el acceso self-service. El trabajo está en curso: los servicios todavía no están publicados.
