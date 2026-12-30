# real-estate

Evaluación de la compra de un inmueble en Italia, con un libro Excel de fórmulas vivas.

- **Repositorio**: [alesop95/real-estate](https://github.com/alesop95/real-estate)
- **Tecnologías**: Python, TypeScript, React, Cloudflare Workers, Excel
- **Periodo**: 08/2026 - en curso

Herramienta local para decidir si comprar una vivienda en Italia, para vivir en ella, alquilarla o invertir. Una línea de comandos en Python lleva el registro de los inmuebles en evaluación y genera un libro de Excel de veintiuna hojas y una ficha de una página para la negociación; un tratado en LaTeX deduce las fórmulas. Desde septiembre de 2026 el mismo modelo es también una aplicación web, escrita y probada en local, que aún no está en línea. El diseño y el código son míos.

## Un modelo escrito tres veces

Los mismos impuestos, la misma cuota y la misma rentabilidad existen en Python, en las fórmulas de Excel y en TypeScript. Casi todo el trabajo de verificación sirve para que las tres versiones no den cifras distintas.

```mermaid
flowchart TD
  P["parametri.py: tipos con fuente y fecha"] --> M["Motor Python"]
  P --> X["Generador openpyxl"]
  X --> W["Libro de Excel con fórmulas vivas"]
  M --> G["genera-motore.py"]
  P --> G
  G -->|"parámetros"| T["Motor TypeScript en el navegador"]
  G -->|"casos de contraste"| V["Pruebas Vitest"]
  V --> T
  W -->|"valores leídos de Excel"| Y["Pruebas pytest"]
  Y --> M
  R["Interfaz React"] --> T
  R --> K["Worker Hono"]
  K --> D[("D1")]
  A["Cloudflare Access (previsto)"] -.-> K
```

La primera interfaz es una hoja de cálculo porque una herramienta así está para hacerle preguntas. Con fórmulas vivas se cambia el precio o el tipo de interés y el efecto se ve al momento; con los resultados a secas habría que volver a lanzar Python en cada hipótesis. Streamlit habría dado la misma interactividad a cambio de un proceso siempre encendido. Pandas y una base de datos quedaron fuera: los inmuebles son unas pocas decenas, y un CSV se abre y se corrige a mano.

La rentabilidad se calcula sobre el coste total y no sobre el precio, porque impuestos, notario y comisión no se recuperan al vender. En el caso de prueba esos gastos suponen casi una décima parte del precio, así que los resultados salen más bajos que los de los anuncios.

## Los errores que no se ven

openpyxl escribe las fórmulas sin evaluarlas. Un nombre sin resolver solo aparece al abrir el archivo, y por eso un script maneja Excel mediante COM, fuerza el recálculo y enumera las celdas con error. Los peores fallos superan también ese control.

La primera hoja, el cuadro de mando, tomaba el veredicto entre comprar y alquilar de una celda indicada por coordenadas. Las filas se habían desplazado y aquella celda contenía ya el patrimonio final de quien compra, casi siempre positivo: el cuadro decía «conviene comprar» mientras la hoja de detalle concluía lo contrario. Desde entonces las referencias entre hojas van por nombre definido: un nombre equivocado produce `#¿NOMBRE?`, una coordenada equivocada produce una cifra creíble.

También estaba mal el precio máximo que ofrecer. Se obtenía dividiendo por el peso porcentual de los gastos accesorios, que sin embargo crece cuando el precio baja, porque el notario y los impuestos fijos no se mueven. En el caso de prueba salía una cifra casi tres veces menor que la correcta. Ahora se resuelve una ecuación de primer grado, y la celda de al lado recalcula la rentabilidad a ese precio y muestra la diferencia, que debe ser cero.

## Quién tiene razón cuando dos motores discrepan

El motor Python es la referencia, y `genera-motore.py` saca de él lo que necesita TypeScript: los tipos impositivos, leídos por introspección para que cada ley de presupuestos se actualice en un solo archivo, y 413 casos de contraste. Los 211 del motor básico cubren las combinaciones que cambian de rama en el código, además de límites como un tipo cero o una hipoteca igual al precio. La tolerancia, una milmillonésima, se fijó antes de mirar las diferencias. En su primera ejecución el generador se detuvo en una división por cero en la tasa interna de retorno, a la que llegaba una función Python que nadie llamaba.

Los casos generados demuestran que los dos motores coinciden, no que acierten. De ahí el tercer testigo: valores leídos de Excel y fijados en las pruebas. En diciembre esa comparación encontró errores en ambos lados. El motor cargaba al inquilino una parte de los gastos de comunidad incluso en el alquiler de corta duración, donde no hay un inquilino estable. La hoja leía la deuda final como el mínimo de la columna, algo falso cuando los tipos suben tanto que la cuota ya no cubre los intereses.

La simulación del riesgo usa mil escenarios extraídos con una semilla declarada. La función aleatoria de Excel cambia en cada recálculo, y Python y JavaScript no extraen los mismos números; por eso las extracciones son una entrada, congeladas en una hoja oculta y guardadas junto a los casos de contraste. La última comparación con Excel, el 27 de diciembre de 2026, dio una diferencia relativa máxima de 5,6e-12 en 324 valores.

## La aplicación web

El cálculo se ejecuta en el navegador; el Worker conserva los datos de entrada y no los resultados. Las áreas son seis, del inmueble a la cartera, y cada organización ve solo sus inmuebles. Una ruta de datos solo se registra declarando el rol que exige, y su código recibe un contexto ya autorizado. Quien administra la plataforma crea las organizaciones y no lee sus inmuebles. Cada guardado lleva la versión de la que partió. Si entretanto ha escrito un compañero, el servidor responde 409 y la interfaz une las dos versiones campo a campo, sin volver a guardar por su cuenta.

| Alternativa a Cloudflare | Por qué se descartó |
|---|---|
| Firebase | el plan gratuito no ejecuta código en el servidor |
| Supabase | suspende los proyectos gratuitos tras una semana sin actividad |
| Vercel | el plan gratuito excluye el uso comercial |

El criterio era que, al superar la cuota gratuita, llegara un error y nunca un cargo. Se cumplió a medias: el control de acceso de Cloudflare pide un método de pago incluso en el plan gratuito.

## En qué punto está

El 29 de diciembre de 2026 pasan 350 pruebas de Python y 526 de la aplicación, 91 de ellas dentro del entorno de ejecución de Cloudflare con una base D1 local. Faltan la puesta en línea y el uso real en lugar de la hoja. El servicio externo de datos catastrales solo se ha probado con respuestas construidas. Los tipos impositivos están revisados a 28 de agosto de 2026, así que quedan por incorporar la ley de presupuestos de 2027 y el nuevo texto único de la renta. Para oficinas y locales solo el IMU, el impuesto sobre inmuebles, sigue la regla correcta.

El registro de inmuebles y los documentos de negociación quedan fuera del repositorio. La descarga de un anuncio respeta `robots.txt`, y si ese archivo no se puede leer, renuncia. El texto lo puede estructurar un modelo en Ollama, que se ejecuta en casa porque saber qué inmuebles se miran, y a qué precio, ya es información reservada.
