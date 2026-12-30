# gesture_glove_harmonizer

App web que armoniza un teclado MIDI siguiendo el movimiento de la mano.

- **Repositorio**: [alesop95/gesture_glove_harmonizer](https://github.com/alesop95/gesture_glove_harmonizer)
- **Tecnologías**: JavaScript, Web Audio API, Web MIDI API, Web Bluetooth, Vue.js, Three.js, MATLAB
- **Periodo**: 03/2019 - 08/2019, finalizado

Con una mano se toca una nota en un teclado MIDI y con la otra, inclinándola, se elige qué notas añadir. Esa mano lleva un BBC micro:bit, una placa pequeña con acelerómetro que habla con el navegador por Bluetooth; el sonido lo genera la página web. Es un trabajo de grupo de 2019 para la asignatura Advanced Coding Tools and Methodologies del Politecnico di Milano, curso 2018/19, escrito años antes de los asistentes de IA para programar. El repositorio es mi copia y no distingue quién escribió cada parte; la conexión Bluetooth parte del código de un autor externo, citado en el README.

## Del gesto a la nota

```mermaid
flowchart TD
  B["micro:bit, acelerómetro"] -->|"Bluetooth LE"| R["Roll y pitch en grados"]
  R --> S["Umbral de 25 grados"]
  R --> M["Mano 3D en Three.js"]
  S --> V["Hasta dos voces añadidas"]
  T["Teclado MIDI"] --> N["Tecla pulsada"]
  N --> O["Un oscilador por parcial"]
  V --> O
  A["Muestras analizadas en MATLAB"] -->|"copiadas a mano"| P["Tablas de timbres"]
  P --> O
  O --> U["Envolvente, salida y espectro"]
```

Los tres ejes del acelerómetro se convierten en dos ángulos. Más allá de 25 grados a izquierda o derecha se enciende una voz; más allá de 25 hacia arriba o hacia abajo, otra. Desde los menús se asigna a cada una de las cuatro direcciones un intervalo, de la segunda menor a la octava, y un desplazamiento de una octava arriba o abajo. Cada tecla puede dar así tres sonidos: la nota y dos voces. El gesto se lee cuando la tecla baja: mover la mano después no cambia lo que ya está sonando. Sin guante, la página sigue siendo un sintetizador de teclado.

Del acelerómetro se usan solo los valores en bruto. Los botones de la placa habrían servido para apagar los gestos sin apagarlo todo, pero dos servicios Bluetooth a la vez agotaban la memoria del micro:bit.

## Un timbre es una lista de números

El sonido es síntesis aditiva: cada timbre es una lista de frecuencias relativas y amplitudes, y por cada parcial la Web Audio API crea un oscilador. Las listas salen de sonidos grabados. Un script de MATLAB toma un segundo de la muestra, calcula el espectro, descarta lo que queda por debajo de un umbral y en cada ventana conserva solo el pico más alto, porque dos picos cercanos habrían producido un batido. El umbral y el ancho de la ventana se ajustan a mano, instrumento por instrumento, buscando un compromiso entre el parecido con el sonido real y lo que el navegador puede reproducir.

El resultado va de cuatro parciales para el piano eléctrico a 48 para la trompeta. Entre los instrumentos están también, como experimento, las voces de dos de nosotros. A muchos timbres se les añade un poco de ruido rosa, porque la suma de senos por sí sola suena demasiado limpia.

El coste está en el número de osciladores. El código crea siempre el triple de los parciales, aunque no haya ninguna voz añadida: una sola nota de trompeta abre 144, dos tercios de ellos mudos. Crear solo los necesarios habría sido un cambio pequeño.

## Qué se ve en el código

Todo el JavaScript está en un archivo de 1.743 líneas, sin módulos ni pruebas automáticas. Los cuatro menús de las direcciones son el mismo bloque copiado cuatro veces, y el estado del audio, del Bluetooth y de la interfaz pasa por variables globales. Vue sirve para mantener alineados controles, etiquetas y dibujo de la envolvente.

## Estado

El código está parado desde el 31 de agosto de 2019. Hoy la página ya no arranca: carga Vue de la red sin indicar la versión, entretanto salió la 3 y el código, escrito para la 2, se detiene en la primera instrucción. En una copia de prueba con la versión 2 fijada, el 30 de diciembre de 2026, la interfaz vuelve, mano incluida; el teclado y el guante no se han vuelto a probar. La corrección en el repositorio está pendiente. La idea que quedó en el papel era hacer lo mismo con la voz del micrófono, cambiando su altura en tiempo real.
