# e-scooter-diagnosys

Diagnóstico como usuario final de un defecto en garantía en las baterías de un patinete eléctrico.

- **Repositorio**: [alesop95/e-scooter-diagnosys](https://github.com/alesop95/e-scooter-diagnosys)
- **Tecnologías**: Python, RapidOCR, gráficos SVG, HTML a PDF con chrome-headless-shell
- **Periodo**: 07/2025 - en curso

Diagnóstico, como usuario final, de un defecto en garantía de las dos baterías extraíbles de un scooter eléctrico, realizado solo con las herramientas de un usuario: la app del fabricante, el salpicadero y un teléfono. Unos dieciséis meses de observaciones, divididos en cinco ventanas de registro entre julio de 2025 y noviembre de 2026, se convierten en series de datos comparables, razonadas sobre el número de serie de cada batería y no sobre la etiqueta de la app. La cuarta ventana funciona como experimento natural: la batería sospechosa se sustituye por una del servicio técnico, y los síntomas que permanecen indican que el defecto principal está en el vehículo y no en las baterías.

La parte repetitiva está automatizada en Python: un lector de capturas de la app con OCR local, que en la cuarta ventana reproduce la transcripción manual en el 94 por ciento de 885 valores y marca como inciertos casi todos los que falla, un catálogo de fotos y vídeos con hash y momento de captura, y un comando que regenera gráficos, tablas y documentos a partir de los datos con ocho controles de coherencia. El repositorio publica el método y el código; las fotos, los documentos entregados y los datos personales quedan fuera de git, y un control automático bloquea todo commit con un dato identificativo. El caso está abierto y el proyecto se sigue actualizando.
