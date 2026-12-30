# trader-bot

Prototipo de bot de trading para Interactive Brokers, nunca puesto en funcionamiento.

- **Repositorio**: [alesop95/trader-bot](https://github.com/alesop95/trader-bot)
- **Tecnologías**: Python, Docker, IB Gateway, PostgreSQL, Prometheus, Grafana
- **Periodo**: 06/2026, en pausa

Un bot que debería comprar y vender acciones por su cuenta a través de Interactive Brokers. El código es del 15 y 16 de junio de 2026 y nunca ha hecho una operación, ni siquiera simulada: no hay resultados, ni buenos ni malos. Al releerlo en diciembre vi que, tal como está, no podría abrir una posición. Lo cuento más abajo, porque es la parte más instructiva.

## Una estrategia repartida en seis papeles

El proyecto separa decisiones que suelen acabar en una sola función: qué valores mirar, cuándo entrar, cuánto comprar, qué señales preferir si hay demasiadas, cómo enviar la orden, cuándo salir. Cada papel es una interfaz y `StrategyComposer` los pone en fila sin saber qué hacen. Cambiar la forma de dimensionar una posición no afecta a la lógica de entrada, y cada pieza se prueba sin bróker.

Solo hay una estrategia escrita, y es de manual a propósito: entra cuando la media móvil exponencial de 9 periodos supera a la de 21, si RSI y MACD coinciden, con barras de cinco minutos. Trabaja con 22 valores de Estados Unidos, Alemania y Países Bajos. Italia y Francia quedan fuera porque gravan cada compra, y con operaciones cortas ese impuesto pesaría en todas.

```mermaid
flowchart TD
  Y["yfinance, histórico inicial"] --> M["Barras de 5 minutos"]
  G["IB Gateway, barras de 5 segundos"] --> M
  M -.-> I["Indicadores, sin conectar"]
  I -.-> S["Señal de entrada"]
  F["Filtro de valores"] --> S
  S --> Q["Cantidad y prioridad"]
  Q --> R{"Control de riesgo"}
  R -->|"bloqueada"| N["Ninguna orden"]
  R -->|"aprobada"| O["Orden limitada"]
  O --> E["Ejecutada"]
  E --> P["Stop en el servidor del bróker"]
  E --> D["PostgreSQL y Telegram"]
```

## Qué pasa si el bot se cae

Esa pregunta decidió buena parte del diseño. IB Gateway se reinicia cada noche, y un programa que guarda el stop en memoria deja la posición descubierta justo mientras está apagado. Aquí, en cuanto se ejecuta una compra, sale una orden de stop válida hasta su cancelación: vive en los servidores del bróker y sigue activa con el bot parado. La reconexión se reintenta a intervalos crecientes, de 30 segundos a 5 minutos.

Las órdenes de la estrategia son siempre limitadas, a un precio un 0,1% peor que el último, para poner techo a lo que se paga de más. La única excepción es el script de emergencia, que cierra a mercado, funciona en modo de prueba si no se le indica otra cosa y pide una confirmación escrita.

Antes de enviarse, cada orden pasa por el control de riesgo, que la bloquea si la pérdida del día o el número de posiciones superan el límite y la reduce si es demasiado grande. El histórico inicial viene de yfinance y no del bróker, que acepta 60 peticiones cada diez minutos.

## Cuarenta pruebas en verde y una pieza que falta

La función que calcula las medias, el RSI y el MACD existe, en `features/pipeline.py`. Nadie la llama. La estrategia recibe las barras sin procesar, busca la columna `EMA_9`, no la encuentra y falla en cada ciclo.

Las pruebas no lo detectan porque construyen su propia tabla con los indicadores ya dentro: comprueban la regla de entrada y dan por hecho lo que la alimenta. Tampoco lo detectaría el interruptor de seguridad, que tras cinco errores debería pararlo todo. El registro de estrategias captura la excepción y la escribe en el log, así que a quien cuenta los errores no le llega nada. Hay 40 pruebas de dimensionamiento, riesgo y señales; falta una que haga pasar barras reales de un extremo al otro.

La misma lectura descubrió un segundo defecto, más serio si el bot operase: cuando la estrategia decide salir vende las acciones, pero no cancela el stop que queda en el bróker y que podría saltar más tarde sobre títulos ya vendidos.

## Lo que hay y lo que falta

Python 3.12 con `ib-async`, PostgreSQL con migraciones Alembic, métricas para Prometheus y Grafana, seis servicios en Docker Compose. En cada push GitHub Actions ejecuta las pruebas y después intenta desplegar en un servidor que nunca se creó: en la ejecución del 22 de diciembre de 2026 las pruebas pasan y el despliegue falla.

Faltan un backtest, para el que `vectorbt` figura entre las herramientas de desarrollo sin haberse usado, y las dos semanas de cuenta simulada que el plan pone como condición mínima. Mientras no existan, no se puede decir si la estrategia funciona. Si lo retomo, lo primero será conectar los indicadores junto con la prueba que debería haberlo detectado.
