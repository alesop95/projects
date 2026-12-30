# holiday-template

Plantilla de app web para planificar un viaje en pareja, sincronizada con Firebase.

- **Repositorio**: [alesop95/holiday-template](https://github.com/alesop95/holiday-template)
- **Tecnologías**: JavaScript (módulos ES), Firebase Firestore y Hosting, Leaflet, Python, FastAPI
- **Periodo**: 06/2026 - en curso

Una app web para organizar un viaje entre dos: itinerario, mapa, restaurantes, lista de la maleta y gastos compartidos, con el estado sincronizado entre los dos móviles. La hice para uso privado y con una condición de partida, coste cero. Contiene dos viajes del verano de 2026 y, al lado, cuatro servicios en Python que buscan vuelos, alojamientos y cosas que ver.

## Un viaje es una carpeta

La parte visible es JavaScript en módulos ES nativos, sin framework ni paso de compilación. El código común no contiene nada de un viaje concreto: lee de `trip.config.js` las etapas, los puntos del mapa, la moneda y el identificador del viaje.

La primera idea era una rama de Git por viaje, descartada porque cada una habría escondido las demás. En su lugar, cada viaje tiene su carpeta en `trips/`, con una copia del código común y un sitio propio en Firebase Hosting. Copiar es una duplicación buscada: una corrección hay que llevarla a mano a cada carpeta, pero publicar un viaje no puede romper otro. El sitio propio llegó después, cuando me di cuenta de que el segundo viaje habría sobrescrito el primero en la misma dirección. El proyecto de Firebase sigue siendo uno solo, con los datos separados por identificador, así que un viaje nuevo no obliga a crear otro.

```mermaid
flowchart TD
  T["trip.config.js: contenido del viaje"] --> S["Página web, módulos ES"]
  S <--> F["Firestore: marcas, notas, gastos"]
  F <--> S2["Segundo móvil"]
  S --> O["OSRM: orden de las etapas"]
  S --> P["trip-planner"]
  P --> V["flight-search"]
  P --> A["stay-search"]
  P --> I["poi-search"]
  V --> GF["Google Flights"]
  A --> AB["Airbnb"]
  I --> OSM["Overpass, OpenStreetMap"]
```

En Firestore está solo lo que cambia durante el viaje. Al principio, con la primera apertura también se guardaba allí el itinerario, y cualquier corrección posterior en el archivo quedaba invisible hasta que alguien borraba los documentos a mano. Pasó varias veces. Ahora el contenido se lee siempre del archivo.

## Fuentes que desaparecen

Los tres servicios de búsqueda tienen la misma estructura: un adaptador por fuente, un esquema común de salida y una caché en memoria que dura cinco minutos para los vuelos, diez para los alojamientos y una hora para los lugares. Hizo falta pronto. El adaptador de Amadeus ya estaba escrito cuando descubrí que el portal gratuito cerraría el 17 de julio de 2026, y el de Kiwi Tequila acabó igual una semana más tarde. Borré los dos antes de que hicieran una sola búsqueda real, sin tocar lo demás. Hoy hay una fuente por servicio, y en vuelos y alojamientos se lee desde la web, porque no existe una API abierta.

El cuarto servicio, `trip-planner`, llama a los otros tres en paralelo. Si uno no responde, devuelve igualmente los otros dos resultados e indica el error aparte. Guardar un resultado es tarea del navegador: hacerlo desde el servidor habría exigido custodiar una clave de servicio de Firebase, y así los cuatro servicios siguen sin secretos y sin datos personales.

Las bibliotecas también dieron sorpresas. En la de Airbnb, las funciones públicas buscaban los resultados en el punto equivocado de la respuesta y el precio total era siempre cero, de modo que el adaptador llama a las funciones internas y toma la última línea del desglose de precios.

## Cien segundos para despertar

La primera prueba desde la página publicada falló enseguida, porque una página HTTPS no puede llamar a un servicio HTTP en el ordenador de casa. De ahí la publicación en Render, en el plan gratuito, que duerme un servicio tras unos quince minutos. Una búsqueda que en local tardaba pocos segundos tardaba en Render entre 32 y 56, y con el límite de 30 segundos la primera prueba completa devolvió tres errores. Con los cuatro servicios dormidos, el peor caso se estimaba en unos cien segundos.

Hicieron falta tres intentos. Un reintento a los 6 segundos no bastaba, dos que sumaban 28 tampoco, tres a los 15, 30 y 45 segundos sí. La corrección más útil fue otra: al abrir la pestaña de búsqueda, la página ya despierta los servicios, y el tiempo que se pasa eligiendo fechas y aeropuertos cubre buena parte de la espera. El retraso sigue ahí, y es lo que se paga por el coste cero.

## Pruebas y estado

Los servicios tienen 65 tests, ejecutados de nuevo el 29 de diciembre de 2026 y todos en verde. Usan respuestas falsas con la forma de las reales, así que no dicen si una fuente ha cambiado de formato desde entonces. La interfaz no tiene tests automáticos.

La última función añadida es del 7 de agosto de 2026: imprimir cualquier pestaña en PDF con el diálogo del navegador en lugar de una biblioteca. Terminado el viaje para el que hacía falta, el trabajo se detuvo. Quedan abiertas dos cosas. Hay que comprobar las búsquedas de vuelos en el servicio publicado. Y las ediciones simultáneas pueden chocar: las marcas de la maleta se actualizan una a una, mientras que gastos y tareas se reescriben enteros, y si dos personas los cambian en el mismo instante gana la última. La app se abre en el navegador y sin conexión no funciona.
