# retrogame-mod-pok-dev

Investigación y código para trasladar datos de juego entre consolas y generaciones.

- **Repositorio**: [alesop95/retrogame-mod-pok-dev](https://github.com/alesop95/retrogame-mod-pok-dev)
- **Tecnologías**: Python, C# con PKHeX.Core, formatos de guardado de las generaciones 1-3
- **Periodo**: 08/2026 - en curso

Código y procedimientos para leer, corregir y trasladar partidas guardadas de Pokémon, desde un cartucho de Esmeralda hasta Pokémon HOME. El repositorio es público y reúne once subproyectos. El que está activo tiene una fecha límite que no depende de mí: Pokémon Bank, el único paso de los juegos de 3DS a HOME, cierra el 26 de febrero de 2027.

## Un formato que castiga los errores

Una partida de tercera generación es una flash de 128 KiB con dos copias alternas, cada una de catorce secciones de 4096 bytes. Dentro, cada Pokémon ocupa 80 bytes, 48 de ellos cifrados y repartidos en cuatro bloques que pueden aparecer en 24 órdenes distintos. El valor de personalidad decide el orden y, junto con el ID del entrenador, hace de clave. Si la suma de verificación no cuadra, el juego convierte al Pokémon en un Huevo Malo.

La biblioteca `pokebridge` lee y escribe estos formatos de la primera a la tercera generación usando solo la biblioteca estándar de Python. Los offsets salen de los desensamblados del grupo pret, porque las enciclopedias fallan justo donde más caro sale: una describe la suma de verificación del Pokémon como suma de bytes, cuando el juego suma palabras de 16 bits.

Para escribir un registro en el almacenamiento hay que saber además que los datos lógicos están repartidos entre secciones. La biblioteca parte el bloque, recalcula las sumas de las secciones tocadas y devuelve bytes. Guardar el archivo es cosa de quien la llama.

## Dos caminos que acaban en una relectura

```mermaid
flowchart TD
  C["Cartucho de GBA"] --> L["Dos lecturas, mismo SHA-256"]
  L --> P["Script de corrección en Python"]
  P --> D["Comparación byte a byte"]
  D --> W["Escritura y relectura"]
  R["Peticiones en JSON"] --> G["Generador en C# sobre PKHeX.Core"]
  G --> V["Dictamen de legalidad"]
  V --> F["Relectura de los archivos escritos"]
  F --> S["Copia de una partida de 3DS"]
  S --> B["Pokémon Bank"]
  B --> H["Pokémon HOME"]
```

El primer camino es para los cartuchos reales. El lector GBxCart RW extrae la partida dos veces, en dos discos, y solo se sigue si las huellas coinciden. Después de escribir se vuelve a leer el cartucho y se compara el archivo entero.

El segundo produce los ejemplares que faltan en la colección: distribuciones cerradas hace años, intercambios dentro del juego, encuentros que sin Bank ya no tendrán forma de llegar a HOME. Son ejemplares generados, no capturados. Al principio había un generador en Python por cada tipo de encuentro, y cada dictamen de PKHeX descubría una regla que se había pasado por alto. Desde septiembre de 2026 Python decide qué hace falta y la biblioteca de PKHeX lo construye y lo juzga. El primer lote hecho así tuvo 355 ejemplares válidos de 355. El precio es la reproducibilidad: la biblioteca usa un generador aleatorio cuya semilla no se puede fijar, así que se conservan los archivos con su huella.

## Las pruebas en verde que no probaban nada

El lector del almacenamiento de sexta generación aplicaba la permutación de los bloques al revés. Las pruebas pasaban. Lectura y escritura tenían el mismo fallo, así que una deshacía la otra, y la suma de verificación no depende del orden de los bloques. El defecto apareció al contar: el lector encontraba cerca de un 10% menos de ejemplares que los que listaba PKHeX, en los tres archivos probados. Desde entonces cada lector tiene al menos un control cuyo valor esperado viene de fuera.

Con el juez pasa lo mismo. En los juegos de GameCube la biblioteca daba por bueno el objeto en memoria, pero mi programa escribía sus bytes en un formato distinto del previsto: 143 archivos válidos según PKHeX e ilegibles para `pokebridge`. El dictamen habla del objeto, por eso el archivo siempre se vuelve a leer.

## La mochila de Esmeralda

Un código de Action Replay había llenado de Poké Balls el bolsillo de objetos clave a partir de la decimotercera posición. Arreglarlo con más códigos habría sido adivinar direcciones de memoria en una partida de 788 horas. Compré el lector y corregí el archivo. En Esmeralda las cantidades de la mochila van en XOR con una clave de 32 bits y las del PC no: un número absurdo en la mochila es normal, en el PC es un daño.

La corrección se escribió y se comprobó en el juego en septiembre. En noviembre vi que faltaba el Monedero: el bolsillo se había reconstruido sin compararlo con las marcas de objetos recibidos, que están en la misma partida. El archivo corregido está listo y todavía no se ha escrito.

## En qué punto está

El 22 de diciembre de 2026 HOME tenía 8644 ejemplares de 9000 plazas. Hay tres lotes listos a la espera de espacio; otros dos no caben y la decisión sigue abierta. El paso de Bank a HOME no se puede observar, solo se comprueba el total, y dos veces subió menos de lo previsto porque algunas formas no se pueden transferir.

`pokebridge` tiene 206 pruebas, ejecutadas de nuevo el 29 de diciembre de 2026. Alrededor hay 144 programas en Python y 40 proyectos en C# en la carpeta de herramientas, y 169 decisiones registradas. Del puente sobre hardware original entre Game Boy y Game Boy Advance existen la biblioteca y el estudio del cable Link; el transporte no, y de las cuatro vías posibles no se ha elegido ninguna. El intercambio inalámbrico con Nintendo Switch se quedó en la investigación. El cambio de pila de los cartuchos de Game Boy está documentado y sin hacer, y dos de ellos ya habían perdido la partida.
