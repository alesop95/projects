# my-wedding-day

App web React y Firebase para organizar una boda real, de los invitados a la fiesta.

- **Repositorio**: privado, no consultable
- **Tecnologías**: React 18, TypeScript, Firebase (Firestore, Authentication, Cloud Functions, Hosting), Terraform, Playwright, GitHub Actions, Python
- **Periodo**: 04/2026 - en curso

Aplicación web que acompaña una boda real desde la invitación hasta la noche de la fiesta. Los invitados confirman si van, declaran alergias e intolerancias, proponen canciones y suben fotos. Desde el panel se gestionan invitados, mesas, menú, proveedores y presupuesto, mientras que el restaurante, la banda, el fotógrafo y quien prepara el aperitivo previo tienen cada uno su página. Es un proyecto individual: 1089 commits entre abril y diciembre de 2026. Funciona en el entorno de desarrollo y la producción está por publicar. El repositorio es privado porque trata datos de personas reales: esta página cuenta su diseño.

## Una aplicación sin servidor propio

```mermaid
flowchart TD
    I["Invitado"] --> SPA["App React y TypeScript"]
    P["Panel y páginas de proveedores"] --> SPA
    SPA -->|"credenciales"| FL["Funciones de acceso"]
    FL -->|"token con rol"| SPA
    SPA --> R["Reglas de Firestore"]
    R --> DB[("Firestore")]
    DB -->|"cada cambio"| T["Funciones trigger"]
    T -->|"copias reducidas"| DB
    T --> X["Spotify y traducción"]
    SPA -->|"fotos de los invitados"| GD["Google Drive"]
    SPA -->|"errores"| TS["Túnel de errores"]
    TS --> S["Sentry"]
```

El navegador habla directamente con Firestore, y las reglas de seguridad son el único guardián entre ambos: 746 líneas que deciden por rol y por campo. Lo que no puede estar en el navegador vive en Cloud Functions con Node 24, en una región europea: acceso, correos de confirmación, copias derivadas, asignación de mesas.

| Elección | Descartada | Motivo |
|---|---|---|
| Aplicación estática en Firebase Hosting | Next.js con renderizado en servidor, alojamiento en Render | el backend ya era Firebase y mantener otro servidor no aportaba nada |
| Enrutado escrito en `App.tsx` | React Router | pocas rutas, cinco de ellas cargadas solo por quien trabaja en el evento |
| Fotos del navegador a una carpeta compartida de Drive, con la cuenta del invitado y permiso limitado a los archivos creados por la app | Firebase Storage | el espacio lo ocupa quien sube la foto y no hay ninguna función en el recorrido |
| Firebase 10 | Firebase 12 | 77,66 kB comprimidos más en la primera carga, sin cerrar ningún aviso de seguridad en el navegador |

Jotai guarda el estado compartido, TanStack Query se ocupa de parte de las lecturas y fp-ts de los resultados que pueden fallar. El inglés se descarga solo si hace falta. En noviembre, al sacar de la primera carga lo que podía esperar, el paquete principal bajó de 540 a 483 kB comprimidos.

## De la dirección secreta al rol en el token

En la primera versión la dirección personal de la invitación era la credencial: entraba cualquiera que la recibiera reenviada. Hoy las credenciales las comprueba una función, que emite un token firmado con el rol y el código de la invitación. Qué invitación se lee lo decide el token, y una dirección que no le corresponde da error.

```mermaid
sequenceDiagram
    participant B as Navegador
    participant F as Función de acceso
    participant D as Firestore
    B->>F: usuario y contraseña
    F->>D: reserva el intento
    F->>D: lee el hash de la contraseña
    F->>F: compara con scrypt
    F-->>B: token con rol e invitación
    B->>D: lee su invitación
    D->>D: las reglas leen el rol
    D-->>B: solo los datos permitidos
```

El intento se reserva antes de la comprobación, dentro de una transacción, porque si se contara después, cien peticiones en paralelo pasarían todas por el mismo contador todavía a cero. Un usuario inexistente paga igualmente una derivación en vacío, de modo que el tiempo de respuesta no revela quién está en la lista.

La sesión vale para una sola pestaña del navegador, y eso produjo un fallo que costó entender: de vez en cuando el panel perdía los permisos. La caché de Firestore se compartía entre pestañas, una sola mantenía la conexión por todas, y con la página de un invitado abierta al lado las lecturas del panel salían con la identidad de ese invitado. Ahora la caché pertenece a una pestaña.

## Copias reducidas para los proveedores

El restaurante necesita nombres, sitios y elecciones para la cocina; los correos y las notas privadas le sobran. Pero en lectura las reglas conceden o niegan un documento entero. Por eso, cada vez que cambia un invitado, un trigger escribe una copia con los campos que necesita ese proveedor, y el restaurante lee esa. Las alergias e intolerancias entran solo si el invitado ha dado su consentimiento. Los eventos de Firestore pueden llegar dos veces o desordenados: el trigger toma el evento como una señal, relee el estado actual en una transacción y recalcula a partir de ahí.

La auditoría de julio de 2026 encontró el defecto más instructivo. Una regla comprobaba que los correos salieran solo hacia las direcciones de la familia, pero la lista estaba en un campo que el invitado podía reescribir: la regla era correcta y se fiaba del dato equivocado, así que cualquiera con una invitación podía escribir a quien quisiera. La lista pasó al servidor, y más tarde también la redacción de los correos.

## Lo que dicen las pruebas

A finales de diciembre de 2026 hay 2413 pruebas sobre la app, 705 sobre las funciones, 195 sobre las reglas contra el emulador y 27 recorridos completos con Playwright. El número por sí solo cuenta poco, y me lo enseñó una actualización perdida en un componente del panel mientras 405 pruebas estaban en verde. Desde entonces una matriz generada relaciona módulos y pruebas y muestra qué módulos escriben en Firestore sin tener ninguna, y en las partes delicadas una prueba se acepta solo después de verla caer al reintroducir el defecto. De 36 cláusulas de las reglas alteradas una a una, diez no hacían caer nada: ocho eran huecos reales en las pruebas.

Otros defectos solo se ven en vivo. En diciembre fallaba el primer acceso después de una pausa: 266 MiB usados de 256 disponibles. La biblioteca de las API de Google, importada al principio de dos módulos, se cargaba también en las funciones de acceso, que no la usan. Descarté aumentar la memoria, que habría dejado la trampa lista para la siguiente biblioteca pesada, y la moví dentro de las dos funciones que la necesitan.

## Del commit al entorno

```mermaid
flowchart TD
    C["Commit"] --> CI["CI: app, funciones, reglas, recorridos"]
    C --> PR["Vista previa: peso y cabeceras"]
    CI --> K["Controles de publicación"]
    K --> B["Build y lectura del paquete"]
    B --> OK{"Confirmación manual"}
    OK --> DEV["Desarrollo"]
    OK -.->|"previsto"| PROD["Producción"]
    DEV --> V["Verificación en vivo y registro"]
    TF["Terraform"] --> DEV
    TF -->|"solo autenticación"| PROD
```

Cada pull request tiene una vista previa que caduca a los siete días, donde se miden el peso de la primera carga y las cabeceras de seguridad, que ninguna prueba local ve. Publicar, en cambio, era una secuencia de comandos, y una revisión mostró que un paquete construido para desarrollo podría haber acabado en producción sin ningún error en pantalla. Ahora lo hace una herramienta en Python: exige la CI en verde sobre ese commit exacto, abre los archivos construidos y se detiene si nombran el otro entorno, pide confirmación antes de cada escritura y registra cada paso. En su primera ejecución real descubrió que las copias diarias de la base de datos, decididas nueve días antes, no las había activado nadie.

Terraform describe autenticación, hosting, caducidad de los datos y clave de App Check. Los recursos ya existían y se importaron; un plan se aplica solo después de leerlo. El cliente OAuth y el DNS siguen haciéndose a mano.

## Datos de salud

Las alergias son datos de salud, y el consentimiento explícito lo exigen las reglas de la base de datos además del formulario: sin él, la escritura se rechaza. Retirarlo borra los datos y sigue siendo posible incluso con las respuestas ya cerradas. El registro de tratamientos, las carencias y el procedimiento ante una brecha están en un expediente de autoevaluación que ningún organismo ha certificado.

## Lo que falta

La producción: Terraform solo describe su autenticación, y quedan el primer despliegue y las verificaciones en vivo aún abiertas. El correo sale mediante una extensión de Firebase que desde el 31 de marzo de 2027 no admite instalaciones nuevas; la función que la sustituye está escrita pero apagada. Las pruebas de extremo a extremo se ejecutan solo en Chromium y ninguna compara las páginas con una imagen de referencia. Está previsto un repositorio público con la documentación técnica depurada. Reutilizar la app para otras parejas, con una instalación separada para cada una, es por ahora una idea.
