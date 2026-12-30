# frontend-evolution-drum-machine

Curso sobre la evolución del frontend: la misma caja de ritmos escrita dieciséis veces, del script único a la plataforma de 2026.

- **Repositorio**: [alesop95/frontend-evolution-drum-machine](https://github.com/alesop95/frontend-evolution-drum-machine)
- **Tecnologías**: JavaScript, TypeScript, React, Next.js, Svelte, Web Audio API, Webpack, Vite, Node.js, SQLite
- **Periodo**: 12/2026, finalizado

Una caja de ritmos de dieciséis teclas, escrita dieciséis veces: del script único del navegador a una aplicación con servidor y base de datos. El aspecto es siempre el de la primera versión, así que lo único que cambia es el código. Alrededor hay un curso en italiano de 27 módulos y 26 laboratorios, que en cada paso pregunta qué límite se superó y qué coste trajo.

La idea viene de la asignatura Advanced Coding Tools and Methodologies del Politecnico di Milano, curso 2018/19, la misma del [guante que armoniza un teclado](gesture-glove-harmonizer.md): la caja de ritmos de entonces, en HTML, CSS y JavaScript puro, es varios años anterior a los asistentes de IA para programar. La etapa 0 sigue el documento de aquella asignatura. Lo demás es reciente: las etapas 1 a 8 usan también versiones de React y Next.js posteriores, y las etapas 9 y 10 y las cinco máquinas puente son de diciembre de 2026.

## Qué trajo cada paso

La tabla recoge seis de las dieciséis máquinas. El peso es el JavaScript comprimido que llega al navegador.

| Máquina | Límite superado | Coste introducido | Peso |
|---|---|---|---:|
| Etapa 0, script único | ninguno, es el punto de partida | estado global, vista actualizada a mano | 5,7 kB |
| Etapa 4, módulos ES | dependencias imposibles de analizar | una configuración que mantener | 2,7 kB |
| Etapa 5, React en el navegador | vista actualizada a mano | una biblioteca que descargar antes | 49,0 kB |
| Etapa 7, Next.js estático | página vacía hasta que llega el script | contenido que regenerar | 90,1 kB |
| Etapa 10, cliente y servidor | ritmos encerrados en un navegador | conflictos, red, seguridad | 109,3 kB |
| Puente E, sin build | la cadena de herramientas | vista otra vez a mano | 9,0 kB |

Volví a medir los pesos porque el material de partida daba unos 150 KB a la etapa con React y 80 a la de Next.js: comparaba un valor sin comprimir con otro casi comprimido. Con la misma unidad la relación se invierte. También el 2,7 de la etapa 4 hay que leerlo con cuidado, porque está minificada y la etapa 0 no.

## El defecto que ningún framework tocaba

De la etapa 0 a la 8 los golpes salen de `setInterval`, que espera su turno en la página. En una prueba en Chrome con la página ocupada a ratos, tras 80 disparos el retraso era de 1.252 milisegundos. La etapa 0 tenía además un error de aritmética: trataba cada paso como un tiempo entero y sonaba cuatro veces más lenta que el tempo indicado.

La etapa 9 separa la pregunta «qué suena» de la pregunta «cuándo».

```mermaid
flowchart TD
  U["Interfaz React"] -->|"acción"| R["Reductor puro"]
  R -->|"tema"| M["Motor de audio"]
  T["Temporizador cada 25 ms"] --> M
  M --> P["Planificador puro"]
  C["Reloj de audio"] --> P
  P -->|"golpes de los próximos 120 ms"| S["Síntesis Web Audio"]
  M -->|"paso que se oye"| U
```

Un temporizador impreciso se despierta cada 25 milisegundos y programa los golpes de los 120 siguientes en el reloj de audio, que los ejecuta a su hora aunque la página esté ocupada. Una ventana más ancha aguantaría bloqueos más largos, pero un paso apagado en el último momento sonaría igual. El planificador es una función que recibe el tiempo como número: se prueba sin navegador y sin esperas. React queda fuera del motor y se limita a escucharlo.

## Dos personas sobre el mismo ritmo

La etapa 10 añade un servidor Node.js con SQLite. Un solo esquema comprueba los datos que reciben el servidor y el cliente y los que se leen de la memoria del navegador. Cada guardado declara de qué versión parte, y la comparación está en el mismo comando que escribe:

```sql
UPDATE ritmi SET nome = ?, brano = ?, versione = versione + 1, aggiornato = ?
WHERE id = ? AND versione = ? RETURNING *
```

Leer primero y escribir después habría dejado un instante en el que podía colarse otra escritura. Si la versión está superada el servidor la rechaza, y el cliente conserva el trabajo y propone cargar la otra versión. No hay usuarios, así que el servidor escucha solo en la máquina local.

## Cómo sé que funciona

Las etapas originales conservan sus defectos, que son materia de estudio; cuatro tienen al lado una copia reparada. Un control compara cada fragmento de código citado en los módulos con el archivo del que procede, y cada laboratorio debe fallar sin la solución y pasar con ella. GitHub Actions lo repite todo en cada push sobre Linux, donde se notan un archivo olvidado o una mayúscula equivocada.

También puse a prueba las pruebas de la etapa 9. Con 33 en verde rompí el código de 18 maneras: detectaron 9. Con doce pruebas más, detectaron 15. Hoy son 50, más 108 en la etapa 10.

El curso está completo y se ejecuta en local; no hay versión en línea. En el navegador solo lo he verificado en Chromium: faltan Firefox, Safari y un teléfono real.
