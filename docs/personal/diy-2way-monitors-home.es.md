# diy-2way-monitors-home

Diseño de dos monitores de estudio de dos vías para una sala no tratable.

- **Repositorio**: [alesop95/diy-2way-monitors-home](https://github.com/alesop95/diy-2way-monitors-home)
- **Tecnologías**: REW, Blender, GNU Octave (MATAA), VituixCAD, FreeCAD, Akabak 3 con Wine, CamillaDSP, Python, Ubuntu Studio
- **Periodo**: 06/2026 - en curso

Proyecto de una pareja de monitores de estudio activos de dos vías para un escritorio doméstico bajo un techo inclinado, con una pared cercana a la espalda, en una sala que no admite tratamiento acústico. Alrededor de los altavoces está el resto de la cadena: una máquina con Ubuntu Studio para diseñar y grabar, el crossover digital, las etapas de potencia. Hoy existen los modelos numéricos, tres cajas en CAD y el software de control, probado con archivos. Los altavoces no están construidos y no se ha hecho ninguna medición acústica. Todas las cifras de esta página salen de un cálculo o de una prueba en el banco virtual.

## Primero la sala, después el altavoz

Un monitor comercial se diseña neutro en campo libre y luego tiene que convivir con la sala de quien lo compra. Aquí la sala es una sola y se conoce, así que entra en el diseño como restricción. El criterio de éxito se fija en el punto de escucha: más o menos 2 dB de 60 Hz a unos 20 kHz, en el eje y hasta diez grados fuera de él.

```mermaid
flowchart TD
    M["Medición de la sala, REW (previsto)"] -.-> G["Modelo geométrico, Blender (previsto)"]
    G -.-> O["Modos y reverberación, Octave (previsto)"]
    D["Datos de los altavoces según el fabricante"] --> C["Modelo de graves y de crossover"]
    C --> B["Tres cajas en FreeCAD"]
    C --> E["Prueba en el motor CamillaDSP, con archivos"]
    O -.-> A["Sala y altavoz juntos, Akabak 3 (previsto)"]
    B -.-> A
    A -.-> P["Prototipo y medición final (previsto)"]
```

Ese es el orden sobre el papel. En la práctica la rama del altavoz ha avanzado y la de la sala sigue parada en el levantamiento geométrico, porque las comprobaciones físicas están suspendidas desde el 20 de noviembre de 2026. La colocación de las cajas y la corrección de los modos de la sala siguen, por tanto, sin datos.

## Por qué activos

La idea inicial era un crossover pasivo, más fácil de construir: un cable y ninguna alimentación dentro de la caja. Perdió por un motivo que viene de la sala. Si la medición final muestra una desviación, en un procesador se cambian coeficientes y en una red pasiva se desueldan componentes; además, un modo de baja frecuencia no se corrige con una red pasiva. La comparación escrita también advierte de que las dos fuentes técnicas consultadas, Linkwitz y Elliott, son abiertamente partidarias del diseño activo.

```mermaid
flowchart TD
    PC["PC Ubuntu con CamillaDSP"] --> S{"Un solo equipo a la vez"}
    CD["CD o fuente externa"] -.-> PI["Raspberry Pi con CamillaDSP (previsto)"]
    PI -.-> S
    S -.-> I["Interfaz UMC1820 (previsto)"]
    I -.-> FW["Etapa estéreo para los woofers (previsto)"]
    I -.-> FT["Etapa estéreo para los tweeters (previsto)"]
    FW -.-> W["Dos SB16PFCR25-8 (previsto)"]
    FT -.-> T["Dos SB26STCN-C000-4 (previsto)"]
```

La rama de la Raspberry Pi responde a un requisito posterior: los altavoces deben sonar también con el ordenador apagado. Una interfaz USB pertenece a un solo equipo a la vez, así que los dos caminos se alternan. Elegir las etapas por precio reabrió un punto que estaba cerrado: la cadena debía ser balanceada hasta los amplificadores, y los elegidos tienen entradas RCA. Cómo conectarlos sin arrastrar zumbido se decidirá midiendo la línea.

## Graves en once litros

La primera caja que se planteó tenía 300 mm de fondo. Girada treinta grados hacia el oyente ocupaba 375, sobre una repisa de 300. Las tres variantes siguientes parten del espacio disponible. La de referencia mide 220 × 190 × 430 mm, es de MDF de 18 mm y tiene 11,2 litros brutos.

En ese volumen el woofer elegido queda, a 60 Hz, 4,4 dB por debajo del nivel de referencia. Un paso alto a 35 Hz, que limita el recorrido del cono, resta otro decibelio. Para volver a -2 dB hacen falta 3,4 dB de ecualización, es decir, 2,2 veces la potencia a esa frecuencia. La corrección funciona con los valores nominales: si se varían un diez por ciento los parámetros del woofer, y entre 0,8 y 2,2 litros el volumen que ocupan los componentes, el resultado a 60 Hz va de -4,5 a +0,2 dB. Sin medir el altavoz real no se puede dar por alcanzado el objetivo.

El sistema bass-reflex se calculó en 108 escenarios. En 72 de ellos el conducto recto no cabe en una caja con tan poco fondo, y por ahora la referencia sigue siendo la caja cerrada.

## Lo que el banco desmintió

La suma de dos altavoces se calcula con números complejos, y el programa rechaza una curva sin fase. Sumar solo los módulos da una gráfica creíble justo cuando las dos vías se cancelan.

El control de volumen se había probado contra un motor falso que devolvía la configuración recién recibida. El de verdad añade valores por defecto y aplica los cambios de forma asíncrona: ahora el programa relee hasta que petición y estado coinciden. Más instructivo fue el caso del cierre brusco. Si el panel muere, CamillaDSP sigue sonando al nivel anterior; por eso, al reabrirse, el panel impone el silencio antes incluso de mostrar la interfaz. El arranque normal es en silencio y a -60 dB, y recuperar un reloj perdido no devuelve el volumen.

Un error costó tres decisiones seguidas. Una nota decía que Akabak 3 era de 64 bits, y sobre esa línea se diseñó el entorno Wine. El ejecutable es de 32 bits: bastaba un comando para saberlo.

## Herramientas y estado

REW, Blender, Octave con MATAA y FreeCAD funcionan de forma nativa. Akabak 3, VACS, VituixCAD y EASE Focus corren bajo Wine, porque una máquina virtual añadiría latencia a la cadena de audio y cambiaría el identificador al que está ligada la licencia de Akabak. Los cálculos y las pruebas están en Python, con 405 funciones de prueba en 42 archivos; el motor CamillaDSP se ejercita a 44,1 y 48 kHz con archivos en lugar de dispositivos. Las decisiones registradas son 74.

Faltan la medición de la sala, los altavoces, el corte de los paneles y el ajuste. Altavoces y etapas son candidatos: no hay ninguna compra autorizada. El trabajo actual se centra en la máquina de estudio, sus copias de seguridad y la documentación.
