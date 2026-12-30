# harmonic-tension-vst3

Plugin VST3 que convierte la tensión armónica del MIDI en control de luces.

- **Repositorio**: [alesop95/harmonic-tension-vst3](https://github.com/alesop95/harmonic-tension-vst3)
- **Tecnologías**: C++, JUCE, VST3
- **Periodo**: 03/2019 - 08/2019, finalizado

Un plugin VST3 que escucha el MIDI que se toca en el escenario, mide cuánto se está moviendo la armonía y envía el resultado a las luces. Está escrito en C++ con JUCE y es un proyecto de estudiantes, hecho con otro estudiante que es coautor del documento técnico. Se probó en directo el 9 y el 10 de agosto de 2019 en Festivalle, festival de música electrónica en el Valle de los Templos, en Sicilia ([vídeo de la demo](https://www.youtube.com/watch?v=wB-U9s4ASQo), [documento sobre el modelo](https://drive.proton.me/urls/KHMJ76J6RR#cSM_oJpX6Ky4)). Se quedó en prototipo.

## La armonía como distancia

Para gobernar una luz hace falta un número, y la tensión armónica se suele describir con palabras. El Spiral Array Model de Elaine Chew la hace medible: coloca los nombres de las notas en una hélice por orden de quintas, un cuarto de vuelta por paso, y en ese espacio lo que suena afín queda cerca. Los acordes y las tonalidades son medias ponderadas de los puntos que los forman y caen dentro de la hélice. Las notas tocadas tienen a su vez un baricentro, el centro de efecto.

Al arrancar, el plugin construye 35 nombres de nota, de Fa doble bemol a Si doble sostenido, y a partir de ellos 25 tonalidades mayores y 25 menores. De ahí saca tres medidas: el diámetro de la nube, es decir, la distancia máxima entre las notas de un acorde; el desplazamiento del centro de efecto entre un grupo de notas y el siguiente; y la distancia entre el centro de efecto y la tonalidad de la pieza, el *tensile strain*.

## De la nota al dimmer

```mermaid
flowchart TD
  D["Pistas MIDI en la DAW"] --> V["Plugin VST3"]
  V --> N["Nombre de la nota: enarmónico más cercano"]
  N --> G["Grupos de ataques, umbral 50 ms"]
  G --> C["Centro de efecto, media móvil"]
  C --> N
  C --> T["Desplazamiento y diámetro"]
  C --> K["Tonalidad y tensile strain"]
  K --> E["Ventana del plugin"]
  T --> X["Control Change, canal 8"]
  X --> P["Puerto virtual loopMIDI"]
  P --> M["MadMapper"]
  M --> L["LED del escenario"]
```

El MIDI plantea un problema desde el principio: la tecla 66 es Fa sostenido o Sol bemol, y en la hélice son dos puntos alejados. El plugin elige el nombre más cercano al centro de efecto del momento, de modo que lo ya tocado decide cómo se lee la nota nueva, sin tener que conocer antes la tonalidad.

El centro de efecto se actualiza cada dos grupos de ataques con una media exponencial: el 4 % viene de las notas nuevas y el resto, de la historia. El valor para las luces junta diámetro y desplazamiento, suavizados otra vez con el valor anterior, mientras que el *tensile strain* solo se ve en la ventana del plugin:

```cpp
valueToSend = int(zeta*(100.0 + 6*cloudDiameter + 150*harmTension)
            + (1-zeta)*(100.0 + 6*cloudDiameter_prev + 150*harmTension_prev));
if (valueToSend > 127)
    valueToSend = 127;
```

La base es 100 sobre 127, así que la luz nunca se apaga y la armonía la mueve en la parte alta del recorrido. El plugin sale en MIDI y no en un protocolo de iluminación, con lo que la asignación a los LED se queda en MadMapper, que está hecho para eso. Los puertos virtuales sirven para salir de la DAW.

## Lo que no funcionó

La tonalidad automática. En el modelo original cada nota pesa según su duración sobre un tiempo que avanza de forma regular, mientras que el plugin despierta con cada Note On: cuenta los ataques e ignora duraciones y silencios. En los nombres de las notas el error no se nota. En las tonalidades sí, porque están en una hélice más interna y, por tanto, más cerca unas de otras. En la captura del documento, con la sonata op. 31 n.º 3 de Beethoven en Mi bemol mayor, el plugin estima Fa menor. La estimación converge solo al cabo de mucho tiempo, y se decidió que la tonalidad se eligiera a mano en un menú. La automática sigue en pantalla como orientación.

El código, releído hoy, tiene otros límites. Abre los puertos MIDI dentro de `processBlock`, o sea, en el hilo de audio y en cada bloque, cuando habría que abrirlos una sola vez durante la preparación. El diámetro se calcula antes de añadir la nota recién llegada y el bucle se salta además la última de la lista: con una tríada de Do mayor recibida en un solo bloque el resultado es cero en lugar de 1,79, y el término solo aparece a partir de la cuarta nota. El cambio de patrones de luz que cita el documento está comentado en el repositorio: solo queda activo el brillo.

## Estado

Son unas 1.270 líneas en cuatro archivos, y la clase principal lleva todavía el nombre que generó JUCE. Faltan tests automáticos y el archivo de proyecto de JUCE, así que el plugin no se puede compilar solo con el repositorio. Los nombres de los puertos loopMIDI están escritos en el código, lo que lo ata a Windows y a aquella configuración. La prueba que existe es el escenario: dos noches, un vídeo y ninguna medida de latencia.
