# telegram-drive-secure

Personalización de Telegram-Drive, app de escritorio que guarda archivos en Telegram.

- **Repositorio**: [alesop95/telegram-drive-secure](https://github.com/alesop95/telegram-drive-secure)
- **Tecnologías**: Tauri, Rust, React (código de terceros)
- **Periodo**: 07/2026, en pausa

Una copia personal de [Telegram-Drive](https://github.com/caamer20/Telegram-Drive), una aplicación de escritorio de código abierto de otro autor que usa una cuenta de Telegram como almacén de archivos. La idea era cifrar los archivos en el ordenador antes de enviarlos, de modo que a Telegram solo llegaran bloques ilegibles. Todo el código de la aplicación es del autor original. De este proyecto son la importación, el modelo de amenazas, el diseño del cifrado y una primera lectura de la configuración. El cifrado no se ha escrito: hoy el programa se comporta como el original.

## Dónde tendría que entrar el cifrado

En la versión importada, la 1.9.7, el original tiene una interfaz en React y un núcleo en Rust unidos por Tauri, unas 12.400 líneas de Rust y 16.700 de TypeScript. Las carpetas del usuario son canales privados y el transporte pasa por Grammers, un cliente en Rust para el protocolo de Telegram.

```mermaid
flowchart TD
    F["Archivo local"] --> G["Subida con Grammers"]
    U["Archivo de una dirección web"] --> G
    A["API REST local"] --> G
    X["Cifrado por bloques (previsto)"] -.-> G
    G --> T["Telegram: canales como carpetas"]
    T --> L["Lecturas por bloques"]
    Y["Descifrado (previsto)"] -.-> L
    L --> S["Streaming local"]
    L --> D["Descargas, vistas previas, archivos comprimidos"]
```

El documento de diseño sitúa el cifrado «en el camino previo a la subida», en singular. El código tiene tres: el archivo que elige el usuario, el que se toma de una dirección web y el que recibe la API REST, cada uno con su propia llamada a Grammers. Las lecturas por bloques son nueve, repartidas entre descargas, streaming, transcodificación, archivos comprimidos y metadatos de vídeo. Antes del módulo criptográfico hace falta, por tanto, un paso único: basta olvidar una rama para enviar un archivo en claro.

El streaming es el caso más delicado. El servidor local alinea las peticiones a 512 KB, porque de lo contrario Telegram puede devolver datos desplazados, y luego recorta los bytes sobrantes. Cada bloque cifrado lleva además una etiqueta de autenticación: las posiciones en el archivo cifrado dejan de coincidir con las del original y hay que rehacer ese cálculo.

## El diseño de las claves

De la passphrase se obtiene una clave maestra con Argon2id, que encarece los intentos por fuerza bruta. Cada archivo tiene después su propia clave aleatoria, envuelta por la maestra, y el contenido se cifra por bloques con un algoritmo autenticado de la familia XChaCha-Poly1305; AES-256-GCM sigue abierto como alternativa. Los nombres y la estructura de carpetas van en un índice cifrado, porque el nombre de un archivo ya cuenta mucho. Quien pierde la passphrase y la clave de recuperación pierde los datos.

El documento también declara lo que queda sin cubrir: un ordenador comprometido mientras el almacén está abierto expone las claves en memoria.

Al releerlo, hay un punto que no cuadra. La ventaja prometida es cambiar la passphrase volviendo a envolver solo las claves de los archivos. Sin embargo, el formato coloca la clave envuelta en la cabecera de cada archivo subido, así que el cambio obligaría a subirlos todos otra vez. O las claves envueltas viven en el índice, o la clave maestra tiene que ser aleatoria y estar protegida a su vez por la passphrase.

## Por qué me detuve ahí

En julio de 2026 la máquina de desarrollo no tenía compilador de Rust. La primera fase exige vectores de prueba y un ciclo completo de cifrado y descifrado, y el código importado no contiene pruebas. Escribir criptografía sin poder compilarla habría dado archivos con aspecto de terminados y sin ningún valor, así que la decisión registrada fue aplazarla y trabajar en lo que se podía comprobar leyendo.

Desde la importación han cambiado tres líneas de la aplicación: el identificador, el nombre del producto y el título de la ventana. La actualización automática sigue apuntando a las versiones del autor original, con su clave de firma: una compilación hecha desde aquí se actualizaría y volvería a ser el original. También hay que quitar los recuadros publicitarios. Las notas del proyecto buscaban AdMob y no encontraron nada; la interfaz de escritorio carga los de otra red.

## Importación y licencia

El código entró con una importación limpia y no con un fork de GitHub, para tenerlo en el repositorio que ya contenía el documento de diseño. El precio fue perder la historia del original; `NOTICE.md` registra el autor, el commit de partida y las exclusiones.

La versión importada declaraba la licencia MIT en el README sin incluir un archivo de licencia. En diciembre de 2026 el original añadió ese archivo, y la elección es GPL-3.0. Entretanto ha llegado a la versión 4.7. Retomar el trabajo significaría partir de ahí, con los términos nuevos, y no del código de julio. El proyecto está parado.
