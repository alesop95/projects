# feature-based_characterization_loudspeakers

Tesis de máster: predecir la percepción de un altavoz solo a partir de medidas objetivas.

- **Repositorio**: [alesop95/feature-based_characterization_loudspeakers](https://github.com/alesop95/feature-based_characterization_loudspeakers)
- **Tecnologías**: MATLAB (GUIDE, Statistics and Machine Learning Toolbox), Reaper con OSC, Python (SciPy)
- **Periodo**: 01/2020 - 05/2020, finalizado

Tesis de máster en Ingeniería de telecomunicaciones en el Politecnico di Milano, especialidad Sound Engineering and Musical Acoustics, curso 2019-2020. La pregunta: ¿se puede estimar cómo suena un altavoz a partir de sus medidas, sin una prueba de escucha? Con los datos que reuní, la respuesta es no. El trabajo vale por el método y por la explicación de ese no. El texto de la tesis y el código están en el repositorio.

## La prueba de escucha

Quince personas, trece con experiencia de escucha y dos estudiantes de secundaria, valoraron cuatro woofers y, en una sesión aparte, cuatro tweeters. Los altavoces sonaban de uno en uno, en cajas cerradas idénticas ocultas tras cortinas acústicamente transparentes, en una sala tratada con una reverberación de entre 0,15 y 0,2 segundos. Tres canciones y tres preguntas: volumen percibido, equilibrio tímbrico y preferencia. En total, 36 valoraciones por sesión en una media hora.

La interfaz está escrita en MATLAB y hace tres cosas: decide qué suena, pide la nota y la guarda. Envía el audio a la tarjeta y, por OSC en un puerto UDP local, silencia en Reaper todas las pistas menos la del altavoz que toca. Reaper está en medio porque cada pista lleva su propia ecualización: todos los woofers tienen el mismo corte en 4 kHz, pues de lo contrario se habría juzgado el ancho de banda y no el altavoz. Los niveles están igualados a 75 dB(A) con ruido rosa, y las canciones entre sí en LUFS.

```mermaid
flowchart TD
  G["Interfaz MATLAB"] -->|"audio"| S["Tarjeta de sonido, loopback"]
  G -->|"OSC, mute"| R["Reaper: 4 pistas ecualizadas"]
  S --> R
  R --> A["4 altavoces ocultos"]
  A --> P["15 oyentes"]
  P -->|"notas"| Y["Notas por atributo"]
  A -->|"barrido en REW"| M["Respuesta en eje y distorsión"]
  M --> X["13 descriptores y parámetros del altavoz"]
  Y --> L["Media ponderada por oyente"]
  X --> F["Regresiones y PLS"]
  L --> F
```

El control deslizante no muestra números, porque quien escucha tiende a pararse en las marcas. La nota es absoluta, un sonido y una pregunta cada vez: comparar varios altavoces a la vez habría sido más fácil para los oyentes, pero cada nota habría dependido de sus vecinos.

El orden de presentación es un compromiso. Un cuadrado latino equilibrado pide tantas personas como pruebas, y había 36 pruebas para 15 oyentes. Usé un cuadrado cíclico de 36x36 y extraje quince filas: cada uno empieza en un punto distinto, pero dentro de la secuencia cada prueba sigue siempre a la misma, así que la influencia de una escucha sobre la siguiente no queda compensada.

## De las curvas a los números

Cada altavoz se midió en la sala con un barrido logarítmico. De la respuesta en eje y de la distorsión armónica salen trece descriptores: centroide, rolloff, curtosis, entropía, planitud y otros tomados del análisis musical, aplicados aquí a una curva de respuesta en lugar de a una canción. Algunos son vectores por bandas, y con los parámetros electromecánicos se llega a 59 columnas para los woofers y 31 para los tweeters.

Las notas de los quince se funden en una por atributo, con menos peso para quien se aleja de la media del grupo. En el repositorio hay también una variante STATIS, escrita y no usada en el modelo final.

## Por qué no predice

Cincuenta y nueve columnas y cuatro altavoces. Repetir las filas para las tres canciones da doce observaciones, pero las distintas siguen siendo cuatro. El reparto 70/30 entre entrenamiento y prueba se ve bien en el código:

```matlab
Y_3WAY_WOOF_TRAIN = Y_3WAY_WOOF(:,attr,train_indexes);
Y_3WAY_WOOF_TEST = Y_3WAY_WOOF(:,attr,test_indexes);
switch attr
    case 1
        X_train = X1;
        X_test = X1;
```

Se reparten los oyentes, mientras que los altavoces son los mismos en ambos lados. El modelo nunca se prueba con un altavoz que no haya visto, y ni siquiera así funciona. La regresión lineal, la stepwise y la SVR polinómica, con cinco descriptores elegidos por ReliefF, dan un R² negativo en la prueba: peor que responder siempre con la media. La PLS sobre el volumen percibido llega a 0,63 en el entrenamiento y vuelve a ser negativa en la prueba.

Para ver qué habría cambiado con más altavoces, mantuve las notas reales y puse en lugar de las medidas doce filas de números aleatorios. Las métricas mejoran bastante y los coeficientes siguen sin ser significativos. Con tan pocos puntos, ni siquiera un buen R² habría demostrado algo.

Las notas tampoco daban mucho de sí. El ANOVA de una vía confirma que los oyentes difieren entre ellos, pero la correlación de cada oyente con la media del grupo se queda, según la pregunta, entre 0,08 y 0,28 de promedio, y las preferencias medias de los cuatro woofers entre 0,46 y 0,49 en una escala de cero a uno. Casi todos dijeron que juzgar en términos absolutos un altavoz suelto les resultaba poco natural.

## La comparación con un modelo publicado

Sin posibilidad de más escuchas, amplié las medidas: 35 woofers, con la respuesta completa reconstruida uniendo el campo lejano medido y las bajas frecuencias calculadas a partir de los parámetros lineales. A esas curvas les apliqué un modelo de preferencia ya validado en la literatura, aunque pensado para cajas completas, bajando el límite superior de sus bandas a unos 3,5 kHz. El modelo pone en primer lugar el woofer de gama más alta; mis oyentes lo habían puesto el último. Al retirar las cortinas, casi la mitad dijo que el favorito tenía que ser ese, sin duda.

La tesis estima lo que haría falta: unas 860 notas por atributo, es decir, 14 altavoces con cuatro canciones y los mismos oyentes.

## Qué se puede repetir

Las medidas y las notas originales no están en el repositorio, así que el código se puede leer pero los resultados no se pueden regenerar. La regresión completa está para los woofers; el script de los tweeters se detiene tras cargar los datos.
