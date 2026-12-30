# Dispositivos no lineales en altavoces de guitarra

**Periodo**: 01/2021 - 05/2021

**Rol**: apoyo y estudio bibliográfico, no autor del examen

**Contexto**: proyecto para la asignatura [Multirate Digital Signal Processing and Adaptive Filter Banks](https://guide.univpm.it/af.php?af=113475) de la Università Politecnica delle Marche, curso académico 2020/2021

**Tecnologías**: MATLAB, C++

## De qué trataba

En un dispositivo no lineal la salida no crece en proporción a la entrada. En un altavoz de guitarra, donde la distorsión y el overdrive forman parte del sonido, una respuesta en frecuencia normal cuenta solo una parte del comportamiento, y el proyecto buscaba una descripción más completa.

El método combinaba una medida y un modelo. La medida usa un barrido exponencial, una señal que recorre las frecuencias de graves a agudos y con la que se puede separar la respuesta lineal de los armónicos que crea la distorsión. El modelo es la serie de Volterra, que añade a la respuesta al impulso un término por cada orden de no linealidad. Los algoritmos estaban escritos en MATLAB y C++.

## Qué hice yo

La investigación final y la memoria son de un compañero de curso, que fue quien se presentó al examen. Yo trabajé en el estudio bibliográfico y ayudé con la implementación, sin dirigir el proyecto. Por eso esta página describe el método y no recoge resultados.
