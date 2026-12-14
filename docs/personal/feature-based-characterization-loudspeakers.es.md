# feature-based_characterization_loudspeakers

Tesis de máster: predecir la percepción de un altavoz solo a partir de medidas objetivas.

- **Repositorio**: [alesop95/feature-based_characterization_loudspeakers](https://github.com/alesop95/feature-based_characterization_loudspeakers)
- **Tecnologías**: MATLAB (GUIDE, Statistics and Machine Learning Toolbox), Reaper con OSC, Python (SciPy)
- **Periodo**: 01/2020 - 02/2020, finalizado

Trabajo experimental de la tesis de máster en Ingeniería de Telecomunicaciones que intenta predecir la percepción de un altavoz a partir solo de mediciones objetivas; el intento predictivo resultó inadecuado por la muestra restringida de altavoces y de resultados de las pruebas de escucha, y el trabajo queda como metodología y base experimental. Quince oyentes valoraron cuatro woofers y cuatro tweeters en sonoridad percibida, balance tímbrico y preferencia en una sala de escucha controlada, con la conmutación entre los altavoces controlada en Reaper mediante OSC y una interfaz de prueba escrita en MATLAB. En paralelo, se extraen trece descriptores espectrales (entre ellos centroide, rolloff, kurtosis y entropía) de la respuesta en frecuencia anecoica y de las mediciones de distorsión de cada driver.

Las valoraciones se agregan con una ponderación por correlación basada en STATIS, que reduce el peso de los evaluadores incoherentes. Para cada atributo se comparan regresión lineal, regresión stepwise y support vector regression polinómica, con selección de características ReliefF y evaluación sobre RMSE y R². El ANOVA de una y dos vías, en MATLAB y en Python, verifica si las diferencias percibidas son significativas. La parte principal del trabajo, es decir la interfaz de prueba, la gestión de las mediciones y la estadística, está en MATLAB.
