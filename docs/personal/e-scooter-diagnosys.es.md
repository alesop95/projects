# e-scooter-diagnosys

Diagnóstico como usuario final de un defecto en garantía en las baterías de un scooter eléctrico.

- **Repositorio**: [alesop95/e-scooter-diagnosys](https://github.com/alesop95/e-scooter-diagnosys)
- **Tecnologías**: Python, RapidOCR, openpyxl, gráficos SVG, HTML a PDF con chrome-headless-shell
- **Periodo**: 07/2025 - en curso

Una moto eléctrica tipo scooter con dos baterías extraíbles, en garantía, presenta tres síntomas a la vez: las baterías se descargan de forma desigual, la app pierde a ratos la lectura de una de ellas y la carga baja con el vehículo parado. La primera hipótesis fue una batería defectuosa. Este proyecto reúne los datos para saber si la avería está en una batería o en el vehículo, con lo que tiene a mano un usuario: la app del fabricante, el cuadro de instrumentos y un teléfono.

## Las observaciones

Las ventanas de observación son cinco, entre julio de 2025 y noviembre de 2026. No cubren dieciséis meses seguidos: dos caen en el verano de 2025, tres entre finales de julio y noviembre de 2026, y en medio quedan pocas lecturas sueltas. La primera reúne 81 trayectos y 467 km; la última, 213 sesiones de lectura.

El razonamiento sigue el número de serie de cada batería y no las letras A y B de la app, porque una misma batería ha cambiado de alojamiento. En agosto de 2026 la batería sospechosa se sustituyó por una del servicio técnico que nunca se había montado en este vehículo. Es la prueba más útil de todo el trabajo: un defecto de la batería se habría ido con ella.

```mermaid
flowchart TD
    S["Tres síntomas: desequilibrio, lecturas perdidas, caídas en reposo"] --> Q{"¿Batería o vehículo?"}
    Q --> C["Consumo en marcha y autonomía"]
    Q --> X["Sustitución de la batería sospechosa"]
    Q --> F["Paradas con el cuentakilómetros quieto"]
    C --> C1["Estables: celdas sin signos de degradación"]
    X --> X1["Los síntomas siguen con la batería nueva"]
    F --> F1["Las dos baterías pierden carga juntas"]
    C1 --> V["Hipótesis: causa en el vehículo"]
    X1 --> V
    F1 --> V
    V -.-> D["Confirmación con la herramienta oficial, prevista"]
```

Los resultados numéricos, con sus límites, se publicarán cuando el caso esté cerrado.

## De las capturas a los documentos

```mermaid
flowchart TD
    A["Capturas de la app"] --> B["Catálogo con hash e instante"]
    B --> C["OCR local, RapidOCR"]
    C --> D{"¿Valor plausible?"}
    D -->|"sí"| E["Borrador de lecturas"]
    D -->|"no"| F["Recorte para mirar a mano"]
    F --> E
    E --> G["Transcripción verificada"]
    G --> H["Estadística y gráficos"]
    G --> I["Hoja de cálculo"]
    H --> J["Documentos PDF"]
    H -.-> K["Página web, prevista"]
```

Todas las capturas tienen la misma resolución y la app coloca cada dato en la misma franja, así que el lector busca la etiqueta y toma el valor de su línea. Si el detector de texto se salta una cifra aislada, ese recuadro pasa directamente al reconocedor. Probado en la cuarta ventana frente a la transcripción manual, leyó igual 834 valores de 885; 20 eran distintos, casi todos marcados como dudosos, y 31 quedaron sin leer. En el lote de la quinta, 988 imágenes, los campos por revisar fueron unos cincuenta.

Las seis pruebas estadísticas están en una hoja de Excel como fórmulas nativas, escritas con openpyxl, de modo que quien la recibe puede rehacer las cuentas celda por celda. Los documentos para el taller dicen lo mismo sin jerga. Un comando regenera todo a partir de los datos y termina con ocho controles, entre ellos las huellas de los archivos originales. Otro control nació de un error: una versión resumida se había quedado en cinco páginas y había perdido pruebas y peticiones, sin que ningún archivo estuviera mal por sí solo.

## Estado

El caso sigue abierto. Que la causa esté en el vehículo es una hipótesis mientras no la verifique la herramienta de diagnóstico oficial, y no se ha establecido qué componente es. El método y el código son públicos; capturas, lecturas y documentos quedan fuera del repositorio.
