# Channel Estimation and Equalization for MIMO Systems

**Periodo**: 2017/2018

**Rol**: autor, durante el máster en Ingeniería de Telecomunicaciones

**Contexto**: primer trabajo de una asignatura de procesamiento de señales en el Politecnico di Milano, curso académico 2017/2018, entregado en enero de 2018

**Tecnologías**: MATLAB

## El problema

Un sistema MIMO tiene varias antenas tanto en el transmisor como en el receptor, y cada antena receptora capta la suma de todo lo transmitido. Con tres antenas por lado hay nueve caminos que estimar. Para ello se envía una secuencia que el receptor ya conoce, aquí bloques repetidos de veinte muestras, y el canal se deduce al comparar lo que llega con lo que salió. El ruido lo complica, porque está correlacionado entre las tres líneas.

```mermaid
flowchart TD
  T["Secuencias conocidas, bloques de 20 muestras"] --> C["Canal 3x3 simulado"]
  R["Ruido correlacionado entre líneas"] --> C
  C --> Y["Señales recibidas"]
  Y --> S["Estimación del canal por máxima verosimilitud"]
  Y --> D["Recuperación de señales con canal conocido: ML y MMSE"]
  S --> E["Error cuadrático medio"]
  D --> E
  L["Cota de Cramér-Rao"] --> E
```

## Estimar el canal

Los nueve coeficientes se colocan en un único vector y el problema sigue siendo lineal. El producto de Kronecker mantiene compactas las matrices resultantes, tanto en los cálculos a mano como en el código. Cada simulación se repite hasta ochocientas veces, y el error cuadrático medio se compara con la cota de Cramér-Rao, el menor error que puede alcanzar un estimador insesgado.

El caso más instructivo es el del canal con memoria, en el que cada camino pasa de uno a cinco coeficientes, 45 en total. El informe da dos soluciones. La primera aprovecha la periodicidad de las secuencias y trata el primer y el último bloque como si fueran iguales a los centrales: hay mucho menos que calcular, pero el error queda unas tres veces por encima de la cota. La segunda lo plantea todo como una sola convolución, cuesta más y en las simulaciones alcanza la cota.

## Recuperar las señales

La última parte da la vuelta a la pregunta: el canal se conoce y lo que se busca son las señales transmitidas. Comparé la máxima verosimilitud (ML) con el estimador de mínimo error cuadrático medio (MMSE), que además conoce la estadística de la señal. Cuando domina el ruido, ese conocimiento reduce el error; cuando la señal es fuerte, los dos métodos dan el mismo resultado.

Es un trabajo solo de simulación, sin medidas sobre un canal real. Las fórmulas, las gráficas y el código están en el [PDF completo](https://drive.proton.me/urls/X17ZP29GR4#zwkFN_Cx9ipD), en inglés.
