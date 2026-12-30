# civitanext

Plataforma web de participación cívica para los jóvenes de una ciudad.

- **Repositorio**: privado, no consultable
- **Tecnologías**: Next.js 16, React 19, TypeScript, Prisma 7, PostgreSQL, Auth.js, Tailwind CSS 4, Cloudflare Workers (OpenNext), Vitest, Playwright, GitHub Actions
- **Periodo**: 07/2026 - en curso

CivitaNext es una plataforma de participación cívica para los jóvenes de Civitanova Marche. Los socios se apuntan a eventos, debaten en el foro, proponen ideas y las votan, y responden a cuestionarios cívicos; los administradores moderan y gestionan los carnés y los contenidos. Un prototipo de diseño de alta fidelidad sirve de referencia visual, y el código lo ha escrito desde cero una sola persona. El repositorio es privado y el sitio aún no está en línea, así que esta página describe el diseño y las razones de cada elección.

## Una sola aplicación, sin API que mantener

Todo está en un único proyecto Next.js 16 con TypeScript: 53 páginas, 33 modelos de Prisma, 20 migraciones. Las páginas son Server Components y leen PostgreSQL directamente; las escrituras pasan por Server Actions. Solo quedan cuatro rutas HTTP: autenticación, registro, resumen semanal y diagnóstico. Trece componentes envían JavaScript al navegador, entre ellos el mapa Leaflet, el editor de cuestionarios y el interruptor de las notificaciones.

```mermaid
flowchart TD
  B["Navegador o PWA"] --> P["Páginas: Server Components"]
  B --> A["Server Actions"]
  P --> G["Guardas de acceso"]
  A --> G
  P --> D["Reglas de dominio en src/lib"]
  A --> D
  P --> C["Cliente Prisma por petición"]
  A --> C
  C --> DB["PostgreSQL"]
  A -.-> W["Archivos en Cloudflare R2 y Web Push (previstos)"]
  DG["Resumen: GitHub Actions y Resend (previsto)"] -.-> C
```

Las líneas discontinuas señalan código ya escrito que espera una cuenta o una clave.

El estado de un listado vive en su dirección. En la gestión de socios, la búsqueda, los filtros, el orden y la página son parámetros de la URL, y los lee una función pura que solo acepta cinco claves de ordenación y limita el tamaño de la página. Los filtros y la paginación se ejecutan en SQL, con el id como segundo criterio: sin él, dos socios empatados en el primero pueden intercambiarse entre una página y otra, y uno desaparece del listado.

## Qué controla la base de datos y qué no

Las inscripciones, los intentos de cuestionario y los votos tienen una restricción de unicidad en el esquema, de modo que un doble clic no crea dos filas. En las encuestas la restricción se aplica a cada opción: que un socio elija solo una lo decide el código. El voto, además, es polimórfico: una única tabla sirve para propuestas y encuestas, con el tipo de destino y su id, y ya contempla el foro, donde hoy no se vota. La alternativa era una tabla casi idéntica para cada caso. El precio es que falta la clave foránea hacia el destino, así que borrar una encuesta obliga a eliminar sus votos de forma explícita, en una transacción, y un test comprueba que los votos sobre otros elementos sigan en su sitio.

Los puntos, los niveles y las insignias no se guardan en ninguna parte. Una función los calcula en cada lectura a partir de asistencias, cuestionarios, propuestas y votos: cuesta algún recuento más, y no existe un contador que pueda desajustarse.

Una propuesta pasa por tres estados, y su autor recibe un aviso cada vez que avanza. Una vez aprobada, la ejecución se sigue con una lista de pasos, guardada en su propia tabla y no como un cuarto estado.

```mermaid
stateDiagram-v2
  state "En revisión" as R
  state "En votación" as V
  state "Aprobada, con pasos de ejecución" as A
  [*] --> R: un socio la propone
  R --> V: el admin la admite a votación
  R --> [*]: el admin la rechaza, fila borrada
  V --> A: el admin cierra la votación
```

El rechazo borra la propuesta y no deja rastro. Es una simplificación declarada, que habrá que revisar si algún día hace falta un historial.

## Quién puede hacer qué

El rol y el carné son dos campos separados, porque ser socio no da poderes y un administrador puede no tener carné. La sesión es un token firmado que dura una hora, y el rol se vuelve a leer de la base de datos cada cinco minutos. Las sesiones en base de datos habrían hecho inmediata una revocación, a cambio de una lectura en cada petición de cada usuario.

Las guardas de acceso existen en dos versiones, una para las páginas y otra para las actions, por un defecto que 308 tests en verde no veían. Con la sesión caducada, una action redirigía a la página de acceso, pero el menú del usuario seguía en pantalla: Next navega desde el cliente y no vuelve a dibujar el layout común. La corrección consiste en invalidar el layout antes de redirigir, algo que Next admite en una action y prohíbe mientras se renderiza una página. La decisión se sigue calculando en un solo punto; cambia lo que ocurre tras la negativa.

Al eliminar una cuenta, la fila del usuario queda anonimizada y se borran de verdad los tokens OAuth y las suscripciones push. Los hilos y las propuestas permanecen, firmados «Utente cancellato» (usuario eliminado), porque otros socios pueden haber respondido.

## Llevar Prisma a Cloudflare Workers

Había que elegir entre Workers con PostgreSQL en Neon y dos combinaciones basadas en Vercel. Contra Vercel pesó su plan gratuito, limitado al uso no comercial. Pero Workers no ejecuta Node, y casi todos los problemas serios nacieron ahí.

El primero: Prisma 7 compila WebAssembly en tiempo de ejecución y `workerd`, el motor de Workers, lo prohíbe. La hipótesis inicial, una limitación de las herramientas en Windows, cayó cuando la CI en Linux dio el mismo error. Generar el cliente para el runtime de Cloudflare lo resolvió, e hizo fallar de golpe 203 de 321 tests, porque Vite no conoce esa forma de import. Dos clientes, uno para los tests y otro para producción, habrían quitado el error y también el sentido de la prueba. Sigue habiendo un solo cliente, con un pequeño plugin en la configuración de Vitest.

El segundo llegó con una actualización de Next.js. El Worker pasó de unos 14 a 57 MiB sin que ningún control se pusiera en rojo: el bundler rastreaba 63.298 archivos y arrastraba la herramienta de línea de comandos de Prisma. Ahora esos paquetes están excluidos, el Worker pesa 15 MiB y la CI se detiene por encima de 25. En esa misma ronda, Next 16.4.0 se empaquetaba bien y luego respondía 500 a todas las peticiones, por una incompatibilidad con el adaptador OpenNext. La versión volvió a la 16.3.8, y desde entonces cada actualización se prueba arrancando el Worker.

## Contra qué está en verde la suite

Los 353 tests de Vitest, en 48 archivos, usan un PostgreSQL real y ninguna base de datos simulada. Treinta de esos archivos se saltan solos si no hay conexión: cómodo al desarrollar, peligroso en un commit, donde una suite saltada parece superada. Por eso un control previo exige una base de datos local accesible antes de empezar. Sirvió al día siguiente de escribirlo: el PC se había reiniciado, Docker estaba apagado y los tests no arrancaron.

```mermaid
flowchart TD
  C["Commit"] --> H["Control de BD, lint, tipos, 353 tests"]
  H --> N["CI Node: build, tests, recorrido e2e"]
  N --> K["CI workerd: build OpenNext"]
  K --> S["Peso inferior a 25 MiB"]
  S --> E["Mismo recorrido e2e en el Worker"]
  E -.-> T["Staging (previsto)"]
  T -.-> Q["Producción (prevista)"]
```

Playwright cubre un solo recorrido: acceso, inscripción a un evento, voto, cuestionario. Se ejecuta dos veces, en Node y en `workerd`. Las páginas asíncronas no se pueden renderizar en Vitest, así que el resto de la interfaz se revisa a mano, y fue a simple vista como apareció un error de zona horaria en los eventos: Prisma escribía en UTC y el script de datos de prueba, en hora local.

## En qué punto está

Las funciones previstas están escritas y en buena parte verificadas en el navegador; la galería, los documentos, los webinars y las notificaciones push esperan a los servicios externos. En octubre de 2026 el staging tenía la configuración pero no los secretos, y nunca se había publicado; producción todavía no tiene un procedimiento de despliegue. Tampoco hay un plan de copias de seguridad.

La mayor duda es la CPU. El plan gratuito de Workers concede 10 ms por petición, y un solo hash bcrypt necesitó 65 en un PC. Se descartó rebajar el coste del hash, porque debilitaría las contraseñas. El primer despliegue servirá para medir el acceso en el servicio real y elegir entre el plan de pago y otra plataforma. Ese límite había que medirlo antes: ya se había ido un día en aligerar el Worker, cuyo peso no era la restricción decisiva.
