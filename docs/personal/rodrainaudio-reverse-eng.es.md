# rodrainaudio-reverse-eng

Informe de ingeniería inversa de hardware de un amplificador de auriculares con DAC USB.

- **Repositorio**: [alesop95/rodrainaudio-reverse-eng](https://github.com/alesop95/rodrainaudio-reverse-eng)
- **Tecnologías**: LaTeX, análisis de hardware de un DAC ES9023
- **Periodo**: 12/2025 - 06/2026, en pausa

Un informe técnico en LaTeX de ingeniería inversa de hardware sobre un amplificador de auriculares económico de marca "Rod Rain audio", un rebrand con un módulo DAC USB integrado. El chasis parece inspirado en el amplificador de auriculares Beyerdynamic A1, por verificar, mientras que la ruta del DAC combina un receptor USB-I2S de la clase SA9023 (sigla por confirmar) con un chip DAC ESS ES9023, reconstruida a partir de hojas de datos, la inspección visual de la placa y el comportamiento observado bajo Windows 11.

El documento separa lo observado o documentado de lo que sigue siendo hipótesis, y una sección corrige cuatro suposiciones erróneas de un borrador anterior, entre ellas haber tratado el ES9023 como un dispositivo USB en lugar de un DAC de entrada I2S alimentado por un receptor USB separado, y una estimación equivocada de la impedancia de salida y la ganancia del amplificador (el valor corregido, unos 100 ohmios, es una hipótesis obtenida de mediciones de terceros sobre el A1, aún no medida en el dispositivo). Termina con procedimientos de medición para las preguntas aún abiertas y un modelo SPICE paramétrico.
