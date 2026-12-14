# Benchmark de modelos de lenguaje locales en GPU, con whitepaper

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2026 - en pausa desde principios de noviembre de 2026

**Rol**: IT Manager, I+D, responsable y autor principal de la fase actual

**Tecnologías**: Python, LaTeX, Node.js, Ollama, NVIDIA CUDA, Linux, Windows, TLS con autoridad de certificación interna, pytest

## Contexto

Para decidir si servir modelos de lenguaje en local en lugar de por API, y cómo hacerlo, hacía falta una medición reproducible de lo que una GPU de gama de consumo soporta de verdad, no las cifras declaradas por los fabricantes.

## Qué se hizo

Un banco de pruebas para modelos de lenguaje de código abierto en una GPU de gama de consumo de 16 GB, con un diseño experimental escrito antes de las mediciones y un whitepaper en LaTeX, con suplemento y catálogo de resultados. El benchmark histórico anterior lo realicé con un colaborador; los desarrollos de esta fase son míos. Cada prueba conserva configuración, fuentes y huellas de los archivos, de modo que una medición pueda repetirse y verificarse.

En esta fase construí la cadena documental local, el seguimiento de los registros con ausencias y abandonos, un planificador de experimentos, un backend de acceso a los documentos con identidad firmada y permisos aplicados en el servidor, el enlace TLS con una autoridad de certificación interna hacia un entorno de prueba separado, y un panel de evaluadores internos y externos con recogida seudónima. La política de pruebas está aprobada y vinculada al runtime. El whitepaper está en la versión 4.8, con 61 citas y un catálogo de 414 entradas. La estación científica se migró a una máquina virtual Linux conservando historia y materiales, con 3.594 huellas de archivo verificadas; la sede de trabajo principal queda por consolidar.

## Resultado

Las mediciones de carga son pocas y deben leerse por lo que son. Hay una prueba térmica de inferencia secuencial, que completó 22 solicitudes sin ralentizaciones térmicas muestreadas, y hay una observación de mediados de octubre de la GPU, compartida con otro servicio, en la que 90 sondas del asistente se ejecutaron sin offload en la GPU: no es una medición del banco y el estrés no está cualificado. No se ha iniciado una campaña de mediciones con carga concurrente y esa carga no está cualificada. Las 17 pruebas del panel están en verde en Linux, y los tres documentos, de 18, 43 y 47 páginas, se recompilan sin referencias sin resolver. El proyecto está en pausa, no concluido: el último commit es del 2 de noviembre y el siguiente paso documentado es un backend de prueba reproducible.
