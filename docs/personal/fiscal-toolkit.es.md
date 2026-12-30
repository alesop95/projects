# fiscal-toolkit

Del bruto al neto de un asalariado en Italia, con cada partida ligada a su norma.

- **Repositorio**: [alesop95/fiscal-toolkit](https://github.com/alesop95/fiscal-toolkit)
- **Tecnologías**: Node.js, TypeScript, SQLite (node:sqlite), Vitest
- **Periodo**: 07/2026 - en curso

Herramienta personal para entender adónde va el salario bruto de un trabajador por cuenta ajena en Italia. Recibe una retribución anual y devuelve el neto partida por partida: cotizaciones, IRPEF, deducciones, rebaja de la cuña fiscal, recargos regional y municipal, cada una con el parámetro usado y la norma de la que procede. Cubre los ejercicios 2025 y 2026. La he escrito solo, en TypeScript. No es asesoramiento fiscal.

## Las reglas son datos, el motor es aritmética

En el código de cálculo no hay ni un tipo impositivo. Están en un archivo por año, en bloques, y cada bloque cita el acto que fija los valores vigentes. La excepción son las cargas de la empresa, que dependen del sector y del tamaño y las aporta quien llama. Este es el límite de deducción de los fondos de pensiones para 2026, en céntimos, sin la nota que lo acompaña:

```ts
tettoDeducibilita: {
  valore: 530_000,
  fonte: {
    urn: 'urn:nir:stato:legge:2025-12-30;199',
    articolo: 'art. 1 co. 201 lett. a) n. 1',
  },
},
```

```mermaid
flowchart TD
  N["Parámetros 2025 y<br/>2026, con fuente"] --> E["Motores puros: INPS, IRPEF,<br/>deducciones, cuña, recargos"]
  E --> O["Orquestador bruto-neto"]
  O --> R["Desglose y curva<br/>de retención"]
  R --> C["Línea de comandos"]
  R --> U["Página local"]
  N --> S["Motores aparte: retribución en<br/>especie, prima de resultados"]
  L["Índice de leyes de<br/>legal-consultant"] --> V["verify-params,<br/>mantenimiento"]
  N --> V
  I["Lectura de documentos<br/>fiscales (prevista)"] -.-> O
```

Los motores son funciones puras: reciben rentas y parámetros, y no leen archivos ni el reloj. Los importes son céntimos enteros con un tipo propio, así que el compilador se niega a sumar euros y céntimos. La página local usa solo el módulo HTTP de Node, escucha en `127.0.0.1` y no llama a nada de fuera.

## El texto de una ley puede estar anticuado

Los parámetros se contrastan con legal-consultant, otro proyecto mío, que indexa la legislación italiana en SQLite. El índice me engañó dos veces, con el mismo tipo.

En julio, el artículo 11 del texto único de la renta todavía mostraba el 33% para el segundo tramo del IRPEF, cuando la ley de presupuestos de 2025 fijaba el 35. De ahí la regla: la fuente de un valor es el último acto que lo modificó, y el texto consolidado por sí solo no basta. Después la ley de presupuestos de 2026 devolvió ese tipo al 33%, y el archivo de 2026 sostenía que nada había cambiado, porque el índice no contenía la modificación. El error duró hasta el 15 de diciembre de 2026. Un archivo al que le falta una ley no prueba que esa ley no exista. Hoy el valor es correcto, con una nota que declara que se comprobó en fuentes secundarias.

`verify-params` busca las cifras de tres bloques en el texto del acto citado: tramos, primera franja de la deducción por trabajo, límite de los fondos de pensiones. Si el acto falta, lo avisa. Los demás bloques se comprueban a mano, y los valores que el INPS fija por circular ni siquiera están en ese índice.

El índice se lee desde Node porque el motor está en TypeScript, elegido frente a Python pensando en una interfaz que reutilizara los mismos módulos. La biblioteca prevista, `better-sqlite3`, aquí no se instalaba sin un compilador de C++; `node:sqlite` ya viene con el entorno de ejecución y basta, a cambio de un aviso porque es experimental. Las fórmulas están reescritas desde cero: la referencia abierta más actualizada tiene licencia GPL-3.0, y copiar su código habría condicionado la licencia.

## Dos cifras distintas en la misma pantalla

Con 18.000 euros brutos, la barra de la página declaraba 15.240,30 euros netos y la partida de debajo 16.024,90. La diferencia era la suma exenta de la cuña: la barra reconstruía el neto por su cuenta y la olvidaba. Desde entonces las vistas no hacen cuentas. Cada magnitud nace en el desglose, y una prueba comprueba que los segmentos sumen el bruto hasta el céntimo.

La curva de retención, que repite el cálculo en una escala de salarios, encontró el segundo defecto. Entre 22.000 y 23.000 euros la presión fiscal parecía bajar del 19,90 al 16,44%, porque el indicador contaba solo lo que se retiene y no veía la suma exenta. Ahora mide la distancia entre bruto y neto.

Otros escalones están en la propia norma, y la curva existe para mostrarlos. Con los parámetros de 2026, al pasar de 16.000 a 17.000 euros brutos el neto crece 1.756 euros, sobre todo porque por encima de 15.000 euros de base imponible la deducción por trabajo vuelve a empezar desde más arriba. El salto es fiel a los parámetros, pero falta contrastarlo con el texto de la ley. Más arriba ocurre lo contrario: entre 32.000 y 40.000 euros de base imponible, un euro aportado al fondo de pensiones ahorra unos 57 céntimos, frente a un tipo del 33%, porque también frena la caída de la cuña y de las deducciones.

## Qué es aproximado y qué falta

Las pruebas son 141 en 22 archivos, todas superadas el 29 de diciembre de 2026; se ejecutan en mi máquina, sin integración continua. Los valores esperados están en céntimos, el caso completo de regularización anual es inventado y calculado a mano, y una prueba busca códigos fiscales italianos en los datos de ejemplo.

La retribución en especie, la prima de resultados, las subidas de convenio, la previsión complementaria y el coste para la empresa solo se calculan desde el código: la línea de comandos y la página todavía no los muestran. Para la retribución en especie y la prima el motor usa un único tipo marginal, que subestima el coste cuando la suma hace saltar de tramo. Los recargos cubren una sola región y un solo municipio. El tipo de cotización es el básico, sin las cuotas de los fondos de protección salarial, así que el neto sale algo más alto que el real.

2024 no está modelado: ese año la rebaja de la cuña era una exención de cotizaciones, y encajarla en el esquema actual habría dado un resultado falso. La lectura del certificado anual de rentas y de las nóminas, y la comparación con el trabajo autónomo, están previstas y sin empezar. En `moduli/paypal` hay un módulo Python independiente, incorporado en diciembre desde otro proyecto, que descarga las transacciones de PayPal y las escribe en Excel o Google Sheets saltándose los duplicados.
