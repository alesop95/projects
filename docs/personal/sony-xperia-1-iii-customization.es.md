# sony-xperia-1-III-customization

Runbooks y scripts para un Sony Xperia 1 III con LineageOS.

- **Repositorio**: [alesop95/sony-xperia-1-III-customization](https://github.com/alesop95/sony-xperia-1-III-customization)
- **Tecnologías**: LineageOS 22.2, Android, ADB e fastboot, PowerShell, Python (NumPy)
- **Periodo**: 2025, en pausa

Procedimientos y pequeñas herramientas para modificar un Sony Xperia 1 III que ya funciona con LineageOS 22.2, es decir, Android 15, y con el bootloader desbloqueado. El punto de partida son 201 páginas de apuntes en Word, que un script convierte en 43 archivos Markdown repartidos en cuatro áreas: software, audio, foto y vídeo, juegos emulados. Es sobre todo preparación: el recovery alternativo, la copia completa y el acceso root están escritos paso a paso, pero no se han ejecutado.

## Poder volver antes de avanzar

El teléfono guarda dos copias de las particiones de sistema, A y B, y usa una cada vez. El procedimiento parte de ahí: la copia que funciona no se toca, el recovery TWRP va en la otra y, si algo no arranca, un comando de `fastboot` devuelve a la buena.

```mermaid
flowchart TD
  L["LineageOS en el slot activo"] --> P["Preflight de solo lectura"]
  P --> G{"¿Bootloader y slot conocidos?"}
  G -->|"no"| S["Se para"]
  G -.->|"previsto"| I["Imágenes de arranque de la ROM"]
  I -.-> T["TWRP en el slot pasivo"]
  T -.-> Q{"¿Arranca TWRP?"}
  Q -.->|"no"| R["Vuelta al slot bueno"]
  Q -.->|"sí"| N["Copia completa"]
  N -.-> M["Root con Magisk"]
```

El preflight existe en PowerShell y en shell. Consulta el teléfono con `adb` y `fastboot`, indica si el bootloader está desbloqueado y qué slot está activo, guarda la lista completa de variables y no escribe nada en el dispositivo. Los comandos que sí escriben quedan fuera de los scripts y se teclean a mano.

Los apuntes proponían guardar la partición de arranque con `fastboot dump`. El runbook lo descarta, porque `fastboot` no lee las particiones de forma fiable, y toma las imágenes de la ROM de la misma versión. Al releerlo en diciembre de 2026 apareció una contradicción: si el root no se activa, la alternativa escribe la imagen modificada en los dos slots, y entonces ya no queda ninguno bueno. Hay que corregirlo antes de usarlo.

## La cámara

Es la parte que se probó de verdad, en 2025. Con un port de Google Camera la cámara frontal no iba bien y no se podía cambiar entre los tres objetivos, ni siquiera tras varias configuraciones XML. Ese camino se conserva como archivo. El runbook actual usa las aplicaciones de Sony, con un script que instala ocho paquetes en el orden de sus dependencias y resume los resultados. Falta comprobar si todas funcionan en LineageOS.

## ¿Un archivo de 24 bits y 96 kHz lo es de verdad?

La cabecera de un archivo de audio puede declarar cualquier formato. `spectral-audit.py` mira las muestras: toma dos minutos del centro de la pista, estima el espectro medio con el método de Welch y busca la frecuencia por debajo de la cual está el 99,9 % de la energía. Un archivo de 96 kHz que se queda en torno a los 22 kHz viene probablemente de un CD remuestreado. Un OR entre todas las muestras indica si los últimos ocho bits de un archivo de 24 están siempre a cero, o sea, si la profundidad está inflada. Un segundo script hace la comprobación más gruesa: compara tamaño y duración con lo que cabe esperar del formato.

El umbral del 99,9 % tiene un límite que la documentación solo recoge en parte. La música lleva poca energía arriba: en un cálculo sobre un espectro modelo que cae 9 dB por octava a partir de 1 kHz, con contenido real hasta 48 kHz, el valor queda en unos 17 kHz y el script avisaría de una falsificación. Por eso el veredicto es una sospecha que se contrasta con el espectrograma, que el propio script dibuja. Ninguna de las dos herramientas se ha probado todavía con pistas reales.

## Qué falta

El proyecto está parado. Quedan por decidir el conversor de audio externo y los auriculares, y con ellos el runbook de audio; además hay que corregir la alternativa para el root y ejecutar todo esto en el teléfono. Para los juegos de 3DS hay un procedimiento y una configuración lista; para Switch, solo apuntes. Los scripts no tienen pruebas automáticas.
