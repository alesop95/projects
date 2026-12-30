# app-cross-training

App móvil Flutter para programar entrenamientos de cross-training.

- **Repositorio**: privado, no consultable
- **Tecnologías**: Flutter, Dart
- **Periodo**: 06/2026, en pausa

Una app Flutter que construye programas de cross-training combinando ejercicios de halterofilia, gimnasia y locomoción sin volver a proponer la misma combinación. La idea y el material de partida son de un entrenador: una presentación de PowerPoint y una hoja de Excel con macros. Mi trabajo consistió en sacar de ahí diez documentos de especificación, tres datasets JSON y un scaffold en Dart. El proyecto está parado desde julio de 2026 y la app nunca se ha compilado, porque Flutter no estaba instalado en la máquina donde la escribí.

## De la hoja de Excel a una clase Dart

La hoja se había hecho para otra cosa, sortear emparejamientos de cantantes, pero el mecanismo era el que hacía falta. Cada candidato lleva una marca de admisibilidad, las combinaciones válidas reciben un índice de 1 a N y en cada ronda `RANDBETWEEN` elige dentro de un intervalo que se acorta en uno mientras el índice extraído sale del montón. Es una variante de Fisher-Yates escrita con fórmulas.

En `CombinationGenerator` se llega a lo mismo con una baraja mezclada y un cursor: se mezcla una vez, se reparte en orden y solo se vuelve a mezclar cuando se acaban las cartas. Las barajas son tres, una por tamaño, porque el ciclo alterna días de uno, dos y tres ejercicios: el primero para técnica y fuerza, el segundo para parejas por rondas, el tercero para circuitos largos. La semilla del generador aleatorio se puede pasar desde fuera, así que un programa se regenera idéntico y los tests dan siempre el mismo resultado.

```mermaid
flowchart TD
  C["Catálogo: 40 ejercicios"] -.->|"previsto"| F["Filtro: material, nivel, familias"]
  D["Datos de ejemplo: 10 ejercicios"] --> F
  F --> S["Muestreo, máx. 200 por baraja"]
  S --> M1["Baraja de 1"]
  S --> M2["Baraja de 2"]
  S --> M3["Baraja de 3"]
  M1 --> G["Día 1, 2, 3, 1, 2, 3..."]
  M2 --> G
  M3 --> G
  G --> R["Ciclo de combinaciones"]
  W["Asistente de 5 pasos"] -.->|"previsto"| F
  R -.->|"previsto"| P["Pantalla Programa"]
```

El orden cuenta, porque en las especificaciones pesas-gimnasia-carrera y gimnasia-pesas-carrera son dos entrenamientos distintos. Con 40 ejercicios hay 59.280 ternas ordenadas, y generarlas todas para usar unas decenas no tenía sentido: el código extrae como máximo 200 distintas por baraja, suficientes para un ciclo de 600 días. El punto débil es la baraja de uno: los 40 ejercicios sueltos se agotan el día 120, así que en una temporada de seis meses el día de técnica se repite.

## El modelo de datos

Cada ejercicio tiene un código estable (`P1`-`P18`, `G1`-`G18`, `L1`-`L4`) que hace de clave en todas partes: en las combinaciones, en los máximos del atleta, en los enlaces a los vídeos. El catálogo, las modalidades de entrenamiento y la tabla de repeticiones y porcentajes son archivos JSON versionados, separados de la lógica. En las especificaciones, la carga de un bloque se calcula a partir del máximo del atleta y del porcentaje que la tabla asigna a las repeticiones, por ejemplo el 85 % para cuatro o cinco.

```mermaid
erDiagram
  PROGRAMA_CICLO ||..|{ WORKOUT : "previsto"
  WORKOUT ||..|{ BLOQUE : "previsto"
  BLOQUE ||..|| COMBINACION : "previsto"
  COMBINACION }o--|{ EJERCICIO : "de 1 a 3, ordenados"
  BLOQUE }o..|| MODALIDAD : "previsto"
  ATLETA ||..|| MAXIMOS : "previsto"
  MAXIMOS }o..o{ EJERCICIO : "previsto, por código"
  EJERCICIO {
    string codigo
    string grupo
    string nivel
    list material
  }
```

Las líneas continuas son lo que existe en Dart. Las demás entidades están especificadas en los documentos, mientras que las pantallas muestran por ahora datos de demostración escritos en el código.

## Lo que se ve al releerlo

Al contrastar el código con el catálogo completo aparecen tres defectos que los datos de ejemplo esconden. El filtro exige todo el material que figura en un ejercicio, pero en el catálogo esa lista contiene alternativas: el peso muerto se hace con barra, mancuernas o kettlebell. Solo con la barra, de los doce ejercicios de halterofilia que la admiten pasa uno. El asistente escribe «Bilanciere» y el catálogo «bilanciere», así que la comparación fallaría de todos modos. Y al catálogo le falta el campo del nivel, que el filtro utiliza.

La separación entre dominio e interfaz también tiene un agujero. El generador debía ser Dart puro, pero importa la enumeración de las familias, que contiene los colores de las etiquetas y arrastra la biblioteca de widgets. El color tiene que pasar al tema.

Los tests son cuatro y cubren la alternancia de los días, la reproducibilidad con la misma semilla, el tamaño de las combinaciones y el filtro por nivel. Falta justo el de la propiedad que da sentido al proyecto, que nada se repita hasta agotar la baraja, y que la especificación incluía entre los tests mínimos.

## Estado

Hay unas 3.400 líneas de Dart en 36 archivos: diez pantallas, un temporizador Tabata de ocho rondas con veinte segundos de trabajo y diez de descanso, y cinco direcciones gráficas que se cambian desde la app porque colores, tipografías y formas están en tokens y las pantallas solo leen de ahí. Para llegar a un prototipo utilizable hacen falta, en este orden, la primera compilación con los tests, el catálogo cargado desde los JSON con el filtro corregido y el asistente conectado al generador. El módulo de la dieta de la Zona se quedó en especificación, porque falta la tabla de alimentos.
