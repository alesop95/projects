# frontend-evolution-drum-machine

Curso sobre la evolución del frontend: la misma caja de ritmos escrita dieciséis veces, del script único a la plataforma de 2026.

- **Repositorio**: [alesop95/frontend-evolution-drum-machine](https://github.com/alesop95/frontend-evolution-drum-machine)
- **Tecnologías**: JavaScript, TypeScript, React, Next.js, Svelte, Web Audio API, Webpack, Vite, Node.js, SQLite
- **Periodo**: 12/2026, finalizado

El proyecto nace en el Politecnico di Milano en el año académico 2018/19, en el curso Advanced Coding Tools and Methodologies, el mismo del [guante que armoniza un teclado](gesture-glove-harmonizer.md): una caja de ritmos en HTML, CSS y JavaScript puro, escrita años antes de los asistentes de IA para programar. En 2026 se convirtió en un recorrido completo.

La misma caja de ritmos escrita dieciséis veces, desde un único script del navegador hasta la plataforma web de 2026, para entender qué problema hizo necesaria cada tecnología. El aspecto no cambia nunca: cambia lo que hay detrás. Once etapas siguen la línea principal, del script único a los módulos AMD, CommonJS y ES, y después React en el navegador, en el servidor, con generación estática y con componentes de servidor, hasta una aplicación con API y base de datos. Cinco máquinas puente cubren los pasos intermedios: jQuery, Backbone, React con clases y Redux, las señales con Svelte 5 y la plataforma nativa sin compilación.

Alrededor de las máquinas hay un curso en italiano de 27 módulos y 26 laboratorios. Las etapas de la 0 a la 8 son el material de partida: la primera sigue el curso universitario, y las de React y Next.js usan versiones publicadas después. Se conservan como estaban, defectos incluidos: cada módulo explica qué corregir y por qué, y cuatro etapas tienen al lado una copia reparada. Las etapas 9 y 10 y los puentes se escribieron para el curso. La etapa 9 separa el motor de audio de React y programa los golpes por adelantado sobre el reloj de audio, mientras que las etapas anteriores dependían de `setInterval`; la etapa 10 añade un servidor Node.js con SQLite y un esquema de validación compartido con el cliente. Un escaparate local hace sonar las máquinas y muestra los archivos que las generan. El JavaScript que llega al navegador está medido etapa por etapa: de 2,7 kB comprimidos con los módulos ES a 109,3 kB con la aplicación completa.

En cada push GitHub Actions ejecuta las pruebas en una máquina limpia: comprueba que los fragmentos de código de los módulos coincidan con los archivos de los que proceden, que cada laboratorio falle sin la solución y pase con ella, y compila las aplicaciones. El curso está completo y se ejecuta en local; no hay una versión en línea. Las comprobaciones en el navegador se hicieron en Chromium: Firefox, Safari y los teléfonos aún no se han probado.
