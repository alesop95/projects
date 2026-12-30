# rodrainaudio-reverse-eng

Informe de ingeniería inversa de hardware de un amplificador de auriculares con DAC USB.

- **Repositorio**: [alesop95/rodrainaudio-reverse-eng](https://github.com/alesop95/rodrainaudio-reverse-eng)
- **Tecnologías**: LaTeX, análisis de hardware de un DAC ES9023
- **Periodo**: 12/2025 - 06/2026, en pausa

Estudio de un amplificador de auriculares barato, vendido con la marca «Rod Rain audio», al que alguien ha añadido una placa DAC USB. No hay esquema eléctrico ni documentación del vendedor: el camino de la señal se ha reconstruido a partir de fotografías del interior, hojas de datos, mediciones publicadas por terceros y el comportamiento bajo Windows 11. El resultado es un informe en LaTeX de 20 páginas. Todavía no se ha hecho ninguna medición eléctrica sobre el aparato, y ese límite decide qué puede afirmar el documento.

## Del puerto USB a los auriculares

```mermaid
flowchart TD
    U["USB-B"] --> R["Receptor USB-I2S, clase SA9023 (por confirmar)"]
    Q["Oscilador de 12 MHz"] --> R
    R -->|"I2S"| D["DAC ES9023, 2 Vrms"]
    D --> F["Filtro RC"]
    F --> V["Potenciómetro"]
    V --> A["Etapa de auriculares con componentes discretos"]
    A --> C["Dos salidas de auriculares"]
    I["RCA IN"] -.->|"paso directo, hipótesis"| O["RCA OUT"]
    F -.->|"por verificar"| O
```

Tres cosas se leen directamente en las fotos: la inscripción ES9023-DAC en la placa azul, los 12 MHz grabados en el oscilador y los dos secundarios de 12 V y 625 mA del toroide, unos 15 VA. La referencia del receptor no se lee, así que SA9023 es el nombre del chip que suele acompañar al ES9023 y sigue marcado como pendiente de confirmar.

El chasis recuerda al Beyerdynamic A1. El de fábrica, sin embargo, tiene una sola salida de auriculares y dos entradas RCA; aquí las salidas de auriculares son dos, con una entrada y una salida RCA, y el transformador es pequeño para esa categoría. El documento lo trata como un aparato inspirado en el A1 y usa los datos del original como referencia de familia.

## El error que cambiaba la respuesta

Un borrador anterior atribuía a la etapa de auriculares una impedancia de salida de alrededor de 1 ohmio y, en consecuencia, recomendaba auriculares planares de baja impedancia. Las mediciones independientes del A1 dan unos 100 ohmios. Si el aparato ha heredado esa resistencia, el consejo se invierte, porque entre amplificador y auricular se forma un divisor de tensión.

| Auricular | Nivel perdido con 100 ohmios | Potencia con 100 ohmios | Potencia con 1 ohmio |
|---|---|---|---|
| 32 ohmios | 12,3 dB | 46 mW | 734 mW |
| 300 ohmios | 2,5 dB | 47 mW | 83 mW |
| 600 ohmios | 1,3 dB | 31 mW | 42 mW |

Son valores calculados para 5 Vrms antes del divisor. Un auricular de 32 ohmios pierde tres cuartas partes de la tensión; uno de 600 apenas lo nota, y con 31 mW y una sensibilidad de 96 dB por milivatio llega igualmente a 110 dB. También cuenta la forma de la curva: el pico de impedancia en la resonancia sube los graves unos 0,9 dB en un HD 600 y 0,25 dB en un DT 880 de 600 ohmios.

De ahí la recomendación del DT 880 de 600 ohmios. Con 100 ohmios es el menos coloreado de los comparados, y con 1 ohmio sigue siendo una buena elección: el consejo se sostiene aunque la hipótesis falle.

La misma revisión corrigió otros puntos. El ES9023 aparecía como dispositivo USB, cuando recibe I2S y necesita un receptor delante; la ganancia máxima pasa de 12 a 18 dB; y en la parte teórica la frecuencia de Nyquist se asociaba a una vuelta completa de la frecuencia digital en lugar de a media.

## Dos mediciones para cerrar

Cada conclusión del registro lleva un estado, documentada o por verificar, y las abiertas incluyen la prueba que las resuelve. La primera es un tono de 1 kHz medido en la salida de auriculares sin carga y después sobre una resistencia conocida: de la relación entre las dos tensiones sale la impedancia de salida. La segunda se refiere a los conectores traseros. Se envía el mismo tono por USB y se mira si aparece en RCA OUT; luego se conecta una fuente a RCA IN y se apaga el aparato. Si la señal sigue pasando, la salida es un simple paso directo de la entrada, como en el A1.

El documento incluye también una netlist SPICE con la impedancia de salida, la ganancia y el auricular como parámetros, lista para comparar los dos escenarios, y la propuesta de un selector para escuchar un lector de CD por los auriculares. Ninguna de las dos ha pasado del papel: en el repositorio no hay resultados de simulación y la modificación no se ha montado.

## Estado

Parado desde junio de 2026 a la espera de esas dos mediciones, que piden un multímetro y una resistencia. Desde entonces el repositorio solo ha recibido mantenimiento. El PDF se compila con TinyTeX a partir de una lista de paquetes versionada, con scripts para Windows y Linux.
