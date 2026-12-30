# local-audio-transcriptor

Transcripción local de audio y vídeo a texto consultable, con WhisperX.

- **Repositorio**: [alesop95/local-audio-transcriptor](https://github.com/alesop95/local-audio-transcriptor)
- **Tecnologías**: Python, WhisperX (faster-whisper), yt-dlp, ffmpeg, pyannote, SQLite FTS5, argos-translate, Gradio, Ollama
- **Periodo**: 06/2026 - 10/2026, en pausa

Una herramienta de línea de comandos, con una interfaz Gradio opcional, que convierte audio, vídeo y listas de YouTube en texto con tiempos, y después lo indexa para poder consultarlo. El reconocimiento de voz corre siempre en el ordenador que ejecuta el comando. La red hace falta para descargar de YouTube, para obtener los modelos la primera vez y, si se quiere, para enviar el texto a un modelo de lenguaje alojado en otro sitio.

## El recorrido de una grabación

```mermaid
flowchart TD
    L["Archivo o carpeta local"] --> N["Fuente normalizada"]
    Y["YouTube con yt-dlp"] --> N
    N --> F["ffmpeg: audio en memoria a 16 kHz"]
    F --> W["WhisperX: texto y alineación"]
    W --> D["Hablantes con pyannote, si se pide"]
    D --> O["Archivos txt, srt, vtt, json"]
    O --> I["Índice SQLite FTS5 con tiempos"]
    O --> T["Traducción con argos-translate"]
    O --> S["Resumen y síntesis conjunta"]
    I --> Q["Preguntas con cita del minuto"]
    Q --> M["Modelo de lenguaje local o en red"]
    S --> M
```

El audio decodificado no toca el disco: ffmpeg lo envía por una tubería y el programa lo lee como un array en memoria. ffmpeg llega con un paquete de Python, así que no hay que instalarlo aparte. WhisperX se importa solo cuando se necesita y vive en un extra separado, de modo que la búsqueda, los resúmenes y las pruebas funcionan también en una máquina sin PyTorch. Si para un idioma falta el modelo de alineación, quedan los tiempos de los segmentos en lugar de los de cada palabra. Distinguir a los hablantes requiere un token de Hugging Face.

## Responder citando el minuto

La pregunta se convierte en una búsqueda FTS5 sobre los términos significativos, los doce mejores pasajes van al modelo y las instrucciones le obligan a citar fuente e instante. La búsqueda es léxica: quien pregunta con palabras distintas de las pronunciadas puede no dar con el pasaje, y los embeddings están por hacer.

Para el modelo de lenguaje el código espera una dirección compatible con la API de OpenAI, y el valor por defecto apunta a Ollama en la misma máquina. Existe también una vía directa a la API nativa de Ollama, añadida porque algunas versiones ignoran el tamaño del contexto en la capa compatible y truncan los textos largos sin avisar. El resumen de un solo archivo tiene además su propio tope: a partir de 48.000 caracteres el texto se corta. La síntesis de una lista trabaja en dos pasadas y reutiliza los resúmenes ya escritos.

## Las mediciones que eligieron el modelo

En octubre de 2026 la herramienta se probó con unas 80 horas de clases grabadas, duración estimada en parte por el tamaño de los archivos. La comparación usa una muestra de cinco minutos, en CPU y con el idioma fijado en italiano.

| Modelo y detector de voz | Tiempo para 5 minutos |
|---|---|
| `small`, pyannote | 120 s |
| `medium`, pyannote | 195 s |
| `medium`, Silero | 152 s |

Se eligió `medium` con Silero: separa mejor las frases y recupera el arranque del audio, que en las otras dos pruebas era inventado. A cambio conserva las vacilaciones del habla. La muestra engañaba sobre la duración total, porque cargar el modelo ocupaba la mitad de la prueba. Una clase entera de 10.002 segundos necesitó 2.079 segundos con `small`, 4,8 veces más rápido que el tiempo real, y la estimación para todo el material con `medium` bajó a unas 21 horas. Sigue siendo una extrapolación.

Fijar el idioma tiene un riesgo, anotado en el README a propósito de una lista en inglés con el título en italiano: imponer el idioma equivocado lleva a Whisper a repeticiones sin sentido.

## Un servidor lento por el motivo equivocado

Los resúmenes iban a una segunda máquina con tarjeta gráfica, que producía 1,91 palabras por segundo. Una primera decisión los había pasado a un modelo local de 2,81 palabras por segundo. El registro del servicio mostró después la causa: tras un reinicio, Ollama había arrancado antes que los controladores de la tarjeta, había buscado la GPU una sola vez y llevaba cinco días trabajando con el procesador. Cuando se hizo esperar al servicio, el mismo modelo con el mismo texto pasó a 43,99 palabras por segundo y la carga bajó de 105,89 a 3,99 segundos. La decisión se revirtió ese mismo día y ahora cada medición anota si el cálculo fue en GPU o en CPU. Al redactar la corrección, el arranque en frío de la máquina estaba aún por probar.

## Lotes largos que se interrumpen

Para las carpetas grandes hay un script de PowerShell que retoma el trabajo donde se quedó. Al principio daba por hecho cualquier vídeo con un archivo de texto al lado, incluso escrito a medias. Ahora exige texto, subtítulos y un último subtítulo más allá del 97 % de la duración; lo que no pasa se rehace. El mismo examen autoriza, si se pide, el borrado del vídeo.

La prueba con archivos reales encontró un defecto que la lectura del código no mostraba. ffprobe escribe «300.012000» y Windows en italiano lee el punto como separador de millares: la duración se convertía en trescientos millones de segundos y ningún vídeo contaba como completo.

## Estado

El código de la aplicación no cambia desde julio de 2026; en octubre llegaron el script para lotes y dos controles, uno de los cuales impide que el habla transcrita entre en el repositorio. Las seis pruebas, ejecutadas por GitHub Actions en Linux y Windows, cubren formatos, búsqueda y estadísticas. El reconocimiento de voz no tiene pruebas automáticas. Faltan la búsqueda semántica, la exportación a PDF y EPUB y el modo servidor.
