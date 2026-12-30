# analog-to-digital-VHS-converter

Cadena documentada para digitalizar cintas VHS en un máster de conservación.

- **Repositorio**: [alesop95/analog-to-digital-VHS-converter](https://github.com/alesop95/analog-to-digital-VHS-converter)
- **Tecnologías**: OBS Studio, StarTech SVID2USB232, Topaz Video AI (previsto)
- **Periodo**: 06/2026, en pausa

Una cadena para pasar cintas VHS a archivo, con la documentación necesaria para repetirla siempre igual. En el repositorio no hay ningún programa: están las decisiones sobre el hardware, la configuración de OBS Studio, el formato del máster y las averías ya encontradas. La cadena funciona, pero hasta ahora solo ha producido una captura de prueba.

## De la cinta al archivo

```mermaid
flowchart TD
  V["Reproductor de vídeo Daewoo ST220, PAL"] -- "compuesto y audio" --> A["Adaptador pasivo de SCART a RCA"]
  A --> S["StarTech SVID2USB232, chip EM28xx"]
  S -- "USB: vídeo y audio" --> O["OBS Studio"]
  O -- "solo escucha" --> F["Focusrite Scarlett 2i4"]
  O -. "previsto" .-> M["Máster AVI: MJPEG y PCM"]
  M -. "previsto" .-> T["Topaz Video AI"]
  M -. "previsto" .-> C["Copia comprimida de entrega"]
  T -.-> C
```

Un fotograma PAL contiene dos campos tomados con veinte milisegundos de diferencia, así que una cinta lleva 50 instantes por segundo y no 25. Muchos adaptadores USB de unos diez euros capturan solo uno, y ningún programa puede reconstruir el otro. Por eso la tarjeta se eligió con un único requisito: que dejara pasar los dos.

El techo de calidad lo pone el reproductor. El ST220 mezcla luminancia y color antes de la salida SCART, y ningún cable puede volver a separarlos; para tener una señal mejor haría falta un aparato con salida S-Video.

## El formato del máster

El máster está previsto a 720x576 y 25 fotogramas entrelazados por segundo, sin desentrelazar: AVI con vídeo MJPEG a unos 30 Mbps, color 4:2:2 y audio PCM a 48 kHz y 16 bits. MJPEG comprime con pérdida, pero trata cada fotograma por separado. Los códecs como H.264 ahorran espacio prediciendo un fotograma a partir de otros, y el ruido de una cinta, que cambia sin parar, es justo lo que peor se predice. Dos horas ocupan unos 28-30 GB.

La copia para ver se obtiene después, igual que el escalado con Topaz Video AI. Una red neuronal añade detalles verosímiles que no estaban en la cinta, así que su resultado no puede sustituir al original.

## Drivers y averías

El CD que acompaña a la tarjeta no sirve en Windows 11: sus drivers no incluyen el identificador de ese dispositivo y la instalación falla sin avisar. En la web del fabricante hay dos. Instalé el BDA, que está firmado; el otro, de tipo Twain, obligaría a desactivar la comprobación de firmas en cada reinicio de Windows.

Cuando se pierden fotogramas, lo primero que se mira es la carga del procesador. Si es alta, se reduce la vista previa de OBS; si es baja, el problema está en la cinta o en los cabezales, y se empieza por una cinta limpiadora. Si la señal sigue inestable hace falta un corrector de base de tiempos, que no tengo.

## Estado

La captura de prueba, en H.264 y MP4, confirmó conexiones, driver y fuentes en OBS. El primer máster todavía está por grabar, y la comprobación principal será la de los campos: OBS redimensiona la imagen si el lienzo y la salida tienen alturas distintas, y un redimensionado vertical los mezcla. No hay pruebas automáticas. Después de cada captura se revisan a mano la duración, el peso esperado de unos 3,95 MB por segundo y la sincronía al principio, a la mitad y al final. El trabajo está parado desde junio de 2026; también quedan por decidir los parámetros de Topaz y el formato de la copia final.
