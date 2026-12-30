# Benchmark de modelos de lenguaje locales en GPU, con whitepaper

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2026 - en pausa desde principios de noviembre de 2026

**Rol**: Head of IT, I+D, responsable y autor principal de la fase actual

**Tecnologías**: Python, LaTeX, Node.js, Ollama, NVIDIA CUDA, Linux, Windows, TLS con autoridad de certificación interna, pytest

## Qué se quería saber

Antes de decidir si servir los modelos de lenguaje en local o por API hacía falta una medición propia. Las cifras de los fabricantes describen condiciones elegidas por ellos; aquí la pregunta es sobre una GPU de gama de consumo de 16 GB, con modelos de código abierto y un uso empresarial. Eso es lo que mide el banco, y lo hace de forma que otra persona pueda repetir la prueba y encontrar el mismo número, o darse cuenta de que no cuadra.

```mermaid
flowchart TD
    D["Diseño experimental"] --> P["Planificador"]
    P --> R["Ejecución de la prueba"]
    Y["Política de pruebas aprobada"] --> R
    R -->|"TLS, CA interna"| A["Entorno de prueba separado"]
    A --> K["Acceso a los documentos con permisos"]
    R --> C["Registro: configuración, fuentes, huellas"]
    C --> V["Panel de evaluadores"]
    C --> W["Whitepaper, suplemento, catálogo"]
```

## Primero el diseño, después las mediciones

El diseño experimental se escribió antes de medir. Quien elige las métricas después de ver los resultados acaba eligiendo las que le dan la razón, incluso de buena fe. A partir del diseño un planificador obtiene las pruebas que hay que ejecutar, y una política de pruebas aprobada está vinculada al runtime: es ahí donde decide qué puede arrancar.

Cada prueba conserva su configuración, las fuentes usadas y las huellas de los archivos. El seguimiento registra también lo que falta, es decir, las ausencias y los abandonos. Una media calculada solo con las pruebas que llegaron al final casi siempre queda mejor que la realidad.

El benchmark histórico del que parte todo lo realicé con un colaborador. La fase de octubre de 2026, la que se describe aquí, la dirigí yo.

## Documentos y juicio humano

Para probar un asistente que responde sobre documentos hace falta algo que los sirva con las reglas reales. Construí un backend con identidad firmada, en el que los permisos se aplican en el servidor: quien consulta recibe solo lo que puede ver, pida lo que pida el cliente. La conexión con el entorno de prueba, que está separado, va por TLS con una autoridad de certificación interna.

La velocidad se mide con un reloj; la calidad de una respuesta, no. Por eso preparé un panel de evaluadores internos y externos, con recogida seudónima de los juicios. Sus 17 pruebas pasan en Linux.

## Qué se ha medido de verdad

Poco, y conviene decirlo antes de cualquier conclusión. Una prueba térmica con peticiones en secuencia completó 22 sin ralentizaciones térmicas en las muestras recogidas. Dice que la tarjeta aguanta un trabajo continuo, una petición a la vez; no dice nada sobre varios usuarios al mismo tiempo.

Hay además una observación de mediados de octubre sobre la misma GPU, compartida con otro servicio, en la que 90 sondas del asistente obtuvieron respuesta. No es una medición del banco y la carga no estaba cualificada, así que el trabajo la clasifica como observación. La campaña con carga concurrente, que es la que respondería a la pregunta inicial, no se ha iniciado.

## Los documentos

El whitepaper está escrito en LaTeX y va por la versión 4.8, con 61 citas. Lo acompañan un suplemento y un catálogo de fuentes de 414 entradas. Los tres documentos tienen 18, 43 y 47 páginas y se recompilan sin referencias sin resolver.

La estación de trabajo se migró a una máquina virtual Linux junto con su historia y sus materiales, comprobando 3.594 huellas de archivos. Queda por consolidar cuál de las dos sedes es la principal.

## Estado en diciembre de 2026

El proyecto está en pausa y no está concluido. El último commit es del 2 de noviembre. El siguiente paso documentado es un backend de prueba reproducible; la campaña concurrente está por iniciar.
