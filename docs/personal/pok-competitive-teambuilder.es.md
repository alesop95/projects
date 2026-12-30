# pok--competitive-teambuilder

Generador de equipos competitivos con reglas deterministas, en TypeScript.

- **Repositorio**: [alesop95/pok--competitive-teambuilder](https://github.com/alesop95/pok--competitive-teambuilder)
- **Tecnologías**: Node.js 20, TypeScript, @smogon/calc, Fastify, Vite, Vitest
- **Periodo**: 06/2026, en pausa

A partir de la lista de Pokémon permitidos en una temporada de Pokémon Champions, este programa propone equipos de seis para combates dobles, con objetos, movimientos, estadísticas y una explicación de sus puntos débiles. No simula partidas: aplica reglas explícitas y un cálculo de daño real. Está escrito en TypeScript, es público y tiene licencia MIT. El código es de junio de 2026 y el trabajo está parado desde entonces, salvo el diseño de un segundo modo.

## El recorrido de un equipo

```mermaid
flowchart TD
  S["Lista y legalidad en JSON"] --> T["Roles por estadísticas, habilidades y movimientos"]
  D["Datos y reglas de Showdown"] --> T
  M["Amenazas de la temporada en YAML"] --> V["Puntuación de fuerza"]
  T --> V
  D --> V
  V --> G["Núcleo por arquetipo y relleno"]
  G --> B["Sets completos y control de legalidad"]
  B --> R["Explicación en texto"]
  R --> C["Línea de comandos"]
  R --> F["Servidor Fastify"]
  R --> W["Navegador con Vite"]
```

Los roles se asignan con reglas que cualquiera puede leer: un Pokémon con velocidad base de hasta 60 y un ataque de al menos 100, por ejemplo, encaja en equipos de Espacio Raro. El generador toma el Pokémon más fuerte para cada rol del arquetipo y llena los huecos de uno en uno, procurando no acumular la misma debilidad en tres miembros.

La idea inicial era usar Python. Se cambió a TypeScript antes de empezar porque los datos, la tabla de tipos y la calculadora de daño de Pokémon Showdown ya son paquetes npm: desde Python cada llamada habría pasado por un proceso de Node.

## Cinco equipos con el mismo Pikachu

El primer generador premiaba a quien tenía más roles y más resistencias. Salieron Pikachu, Raichu, Slowbro y Ariados en las cinco propuestas. Los datos eran correctos; lo que fallaba era el criterio de elección.

Ahora cada candidato recibe una puntuación de fuerza antes de entrar en juego. El 40% es el daño medio que hace a las 17 amenazas de la temporada, calculado con `@smogon/calc`; el resto valora cobertura defensiva, aguante, suma de estadísticas y velocidad. Un atacante frágil como Pyroar seguía quedando demasiado arriba, y por eso el aguante y la velocidad entraron en la fórmula más tarde. Quien ya ha salido en una propuesta pierde puntos en la siguiente.

Los pesos están elegidos a mano. Nadie los ha ajustado con resultados de torneos, así que la puntuación ordena las propuestas y no dice cuántas partidas ganarían.

## El mismo motor sin servidor

Hacía falta un sitio gratuito para la aplicación. Un servidor gratuito se duerme y pierde los archivos en cada despliegue, de modo que el motor se trasladó al navegador. El único obstáculo era la lectura de los archivos de temporada desde el disco: ahora pasa por una interfaz de tres métodos, que en Node usa el sistema de archivos y en el navegador `fetch` e IndexedDB.

```ts
export interface DataSource {
  readText(relPath: string): Promise<string>;
  writeText(relPath: string, content: string): Promise<void>;
  list(relDir: string): Promise<string[]>;
}
```

La prueba de viabilidad midió tres equipos en unos 650 milisegundos y un paquete de 1,9 MB comprimidos, casi todo datos del juego. La interfaz se quedó en HTML y TypeScript sin React, porque cuatro páginas que ya funcionaban no justificaban reescribirlas. El flujo de publicación en GitHub Pages existe, pero el 30 de diciembre de 2026 el sitio no estaba activo.

## Unas reglas que nadie había escrito todavía

La comunidad de Showdown mantiene un módulo para Champions, pero a 30 de junio de 2026 no tenía ninguno para el reglamento de esa temporada, el M-B, vigente hasta el 2 de septiembre. La lista de los 208 Pokémon permitidos, en 283 formas, y los objetos legales salen por eso de Serebii con dos scripts, y hay que repasarla a mano. Las amenazas vienen de las estadísticas de uso de junio. Cambiar de temporada supone regenerar los archivos JSON y YAML; el motor no cambia.

También difieren las unidades. Champions reparte 66 puntos de estadística, con 32 como máximo en cada una, mientras que Showdown usa 510 con un tope de 252. Un único par de funciones convierte en los dos sentidos, tanto para el cálculo de daño como para importar y exportar equipos. La conversión redondea a múltiplos de ocho, y un resto de 4 puntos en un equipo importado pasa a ser 8.

## Qué falta

Las 40 pruebas de Vitest cubren roles, cálculo, legalidad, sets, generación e importación; en la última ejecución registrada, del 30 de junio de 2026, pasaban todas. La publicación automática compila el sitio, pero no las ejecuta.

Al puntuar un Pokémon por separado el daño se calcula sin clima, y nunca se tiene en cuenta la reducción de los movimientos que golpean a dos objetivos. Algunas Megaevoluciones recientes no están en los datos de origen y no se pueden proponer. Una explicación redactada por un modelo de lenguaje está prevista y no existe: hoy el texto se compone con reglas. El modo Construir, en el que se monta el equipo a mano y el motor sugiere los huecos, tiene un documento de diseño y ninguna línea de código.
