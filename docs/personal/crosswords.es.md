# crosswords

Constructor de crucigramas al estilo italiano que funciona en el navegador, sin servidor.

- **Repositorio**: [alesop95/crosswords](https://github.com/alesop95/crosswords)
- **Tecnologías**: TypeScript, Vite, Web Worker
- **Periodo**: 07/2026, finalizado

Un programa para construir crucigramas al estilo italiano que funciona por completo en el navegador: se dibuja la cuadrícula, se rellena, se escriben las definiciones y se imprimen el crucigrama y su solución. Está en línea en [alesop95.github.io/crosswords](https://alesop95.github.io/crosswords/), no tiene servidor y no envía a ninguna parte lo que se escribe. Lo hice entre el 4 y el 14 de julio de 2026; la versión 1 está cerrada.

## Rellenar una cuadrícula es un problema de restricciones

Cada tramo de casillas blancas es una variable, sus valores posibles son las palabras del diccionario con esa longitud, y cada cruce obliga a dos palabras a compartir letra. Las letras escritas a mano son fijas. Una cuadrícula de prueba de 13x13 tiene 60 palabras por encontrar, todas distintas, en un diccionario de 349.027 entradas.

La representación decide la velocidad. Para cada longitud, posición y letra hay una máscara de bits que indica qué palabras llevan ahí esa letra. «Palabras de cuatro letras con S en tercer lugar» se convierte en un AND entre máscaras, 32 palabras por operación.

```mermaid
flowchart TD
  G["Cuadrícula con letras fijas"] --> P["Una variable por palabra"]
  D["Diccionario en máscaras de bits"] --> P
  P --> A["Consistencia de arcos"]
  A -->|"dominio vacío"| X["Sin solución"]
  A --> V["Palabra con menos candidatos"]
  V -->|"todas asignadas"| R["Cuadrícula completa"]
  V --> C["Candidato que deja más opciones"]
  C --> F["Propagación por los cruces"]
  F -->|"coherente"| V
  F -->|"dominio vacío"| B["Deshace y prueba el siguiente"]
  B --> C
  B -->|"demasiados retrocesos"| N["Reinicia con otra semilla"]
  N --> P
```

La búsqueda empieza siempre por la palabra con menos candidatos, donde un error se descubre antes. Entre ellos elige el que deja más posibilidades a los cruces, con una pequeña ventaja para las palabras frecuentes y algo de azar. Después de cada elección la restricción se propaga: las letras aún posibles en una palabra recortan los candidatos de las que la cruzan, y estas los de las siguientes, hasta que nada cambia.

```ts
for (let c = 0; c < 26; c++) {
  const letterBits = index.byPosLetter[arc.pos][c].clone().andInPlace(variable.domain);
  if (!letterBits.isEmpty()) mask.orInPlace(otherIndex.byPosLetter[arc.otherPos][c]);
}
```

Este último paso es caro, y lo añadí cuando comprobar solo los cruces directos no bastaba para una cuadrícula de prueba con cinco columnas enteras contiguas. Volví a medirlo el 30 de diciembre de 2026 con la de 13x13, diez semillas distintas y cuarenta segundos cada una. Con la propagación completa termina nueve veces de diez, en 435 pasos de búsqueda como máximo; sin ella, seis de diez y nunca en menos de 55.000 pasos. Por encima de 4.000 candidatos se omite, porque una palabra tan libre admite casi cualquier letra y el cálculo no descartaría nada.

Si una búsqueda se atasca conviene empezar de nuevo: el primer intento se rinde tras 250 retrocesos y los siguientes duplican el límite. Al agotarse el tiempo queda el mejor relleno encontrado.

## Decisiones

Consideré `ingrid_core`, un motor en Rust que se compila a WebAssembly. Las cuadrículas italianas tienen muchas casillas negras y, por tanto, palabras más cortas y problemas más pequeños, y el cálculo de las letras posibles lo necesitaba en TypeScript de todos modos: mientras se dibuja, una casilla se pone roja si no cabe ninguna letra y naranja si quedan dos o menos. El motor está detrás de un protocolo de mensajes, así que cambiarlo no afectaría a la interfaz.

Se ejecuta en un Web Worker, pero la búsqueda es síncrona y no puede escuchar un mensaje de parada. El botón de detener mata el worker y arranca otro; el relleno parcial se pierde.

No hay framework: lo difícil de la interfaz es una cuadrícula SVG con cursor y teclado, que había que escribir a mano en cualquier caso. El formato es uno solo, ipuz, para los archivos y para el guardado automático.

## El diccionario dio más trabajo del previsto

No encontré una lista italiana con puntuaciones pensada para crucigramas, así que la genera un script a partir de Morph-it!, para las formas flexionadas, y de las frecuencias de itWaC. Al probarla apareció CONSIDERASSER: Morph-it! incluye los truncamientos poéticos de los verbos, y la frecuencia del lema los empujaba hacia arriba. Excluir las formas verbales acabadas en consonante eliminó unas 46.000 entradas. FACENDOGLIELA («haciéndosela») heredaba toda la puntuación del verbo «hacer» y ahora paga una penalización por los pronombres añadidos.

Otro fallo solo se veía en el navegador. El servidor de desarrollo entrega el archivo `.gz` ya descomprimido y GitHub Pages no; ahora el programa mira los dos primeros bytes y decide.

## Pruebas y límites

68 pruebas en ocho archivos se ejecutan antes de cada publicación, y una exige que la cuadrícula de 13x13 se rellene en menos de cinco segundos con al menos cuatro semillas de cinco. La interfaz no tiene pruebas automáticas.

El resolvedor sabe distinguir «no la he encontrado» de «no existe», pero lo cuenta mal: si la demostración de que es imposible llega después de colocar al menos una palabra, el mensaje habla de relleno parcial. Lo descubrí con una cuadrícula de 2x2. Las cuadrículas americanas y el formato `.puz` siguen siendo ideas. El repositorio contiene también un estudio de las normas italianas sobre derechos de autor y remuneración para quien vende crucigramas a revistas, con los puntos dudosos marcados: es una investigación, no un dictamen.
