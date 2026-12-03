# Benchmark de modelos de lenguaje locales en GPU, con whitepaper

**Sector**: empresa de servicios lingüísticos y traducción profesional

**Periodo**: 10/2026 - 11/2026

**Rol**: IT Manager, I+D

**Tecnologías**: Python, LaTeX, NVIDIA CUDA, Linux, Windows

## Contexto

Para decidir si servir modelos de lenguaje en local en lugar de vía API, y cómo, hacía falta una medida reproducible de lo que una GPU de gama de consumo soporta de verdad, no las cifras declaradas por los fabricantes.

## Qué se hizo

Un banco de pruebas para modelos de lenguaje de código abierto en una GPU NVIDIA de 16 GB, con un diseño experimental escrito antes de las mediciones, pruebas de carga y pruebas térmicas supervisadas, y un whitepaper en LaTeX con suplemento y catálogo de resultados. Cada prueba conserva configuración, fuentes y huellas de los archivos, para que una medida se pueda repetir y verificar; el paso del puesto de Windows a una máquina virtual Linux conservó toda la historia de las pruebas.

## Resultado

Una prueba térmica de inferencia secuencial completó 22 peticiones con picos de 76 °C en la GPU y 83 °C en la CPU, sin ralentizaciones térmicas muestreadas; la migración a Linux conservó 3.594 huellas de archivos, con los 17 controles del panel en verde y los tres documentos, de 18, 43 y 47 páginas, recompilados sin referencias sin resolver. El proyecto está en pausa tras esta fase.
