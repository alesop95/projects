# trader-bot

Prototype trading bot for Interactive Brokers, never put into operation.

- **Repository**: [alesop95/trader-bot](https://github.com/alesop95/trader-bot)
- **Technologies**: Python, Docker, IB Gateway, PostgreSQL, Prometheus, Grafana
- **Period**: 06/2026, paused

A bot meant to buy and sell stocks on its own through Interactive Brokers. The code dates from 15 and 16 June 2026 and has never made a trade, not even a simulated one, so there are no results, good or bad. When I reread it in December I found that, as it stands, it could not open a position. I explain why below, because it is the most instructive part.

## One strategy, six roles

The project separates decisions that usually end up in a single function: which stocks to watch, when to enter, how much to buy, which signals to prefer when there are too many, how to send the order, when to get out. Each role is an interface, and `StrategyComposer` lines them up without knowing what they do. Changing how a position is sized does not touch the entry logic, and each piece can be tested without a broker.

Only one strategy is written, and it is deliberately textbook: it enters when the 9-period exponential moving average rises above the 21-period one, if RSI and MACD agree, on five-minute bars. It covers 22 stocks across the United States, Germany and the Netherlands. Italy and France are left out because they tax every purchase, and with short trades that tax would weigh on each one.

```mermaid
flowchart TD
  Y["yfinance, initial history"] --> M["5-minute bars"]
  G["IB Gateway, 5-second bars"] --> M
  M -.-> I["Indicators, not connected"]
  I -.-> S["Entry signal"]
  F["Stock filter"] --> S
  S --> Q["Size and priority"]
  Q --> R{"Risk check"}
  R -->|"blocked"| N["No order"]
  R -->|"approved"| O["Limit order"]
  O --> E["Filled"]
  E --> P["Stop on the broker's server"]
  E --> D["PostgreSQL and Telegram"]
```

## What happens if the bot dies

That question shaped much of the design. IB Gateway restarts every night, and a program that keeps its stop in memory leaves the position uncovered exactly while it is down. Here, as soon as a purchase is filled, a good-till-cancelled stop order goes out: it lives on the broker's servers and stays active with the bot switched off. Reconnection retries at growing intervals, from 30 seconds to 5 minutes.

The strategy only ever sends limit orders, priced 0.1% worse than the last trade, to cap how much extra it can pay. The one exception is the emergency script, which closes at market price, does a dry run unless told otherwise and asks for a typed confirmation.

Before being sent, every order goes through the risk check, which blocks it if the day's loss or the number of positions is over the limit, and shrinks it if it is too large. The initial history comes from yfinance rather than the broker, which accepts 60 requests every ten minutes.

## Forty green tests and a missing piece

The function that calculates the averages, RSI and MACD exists, in `features/pipeline.py`. Nothing calls it. The strategy receives raw bars, looks for the `EMA_9` column, does not find it and errors out on every cycle.

The tests miss this because they build their own table with the indicators already in it: they check the entry rule and take for granted whatever feeds it. The circuit breaker, which is supposed to halt everything after five errors, would miss it too. The strategy registry catches the exception and logs it, so nothing reaches the code that counts errors. There are 40 tests on sizing, risk and signals, and none that pushes real bars through from one end to the other.

The same reading turned up a second defect, more serious if the bot were running: when the strategy decides to exit it sells the shares but does not cancel the stop still sitting with the broker, which could fire later on stock already sold.

## What is there and what is not

Python 3.12 with `ib-async`, PostgreSQL with Alembic migrations, metrics for Prometheus and Grafana, six services in Docker Compose. On every push GitHub Actions runs the tests and then tries to deploy to a server that was never created: in the run of 22 December 2026 the tests pass and the deployment fails.

There is no backtest, for which `vectorbt` is listed among the development tools and never used, and none of the two weeks of paper trading that the plan sets as a minimum. Until those exist, nobody can say whether the strategy works. If I pick this up again, the first job is to connect the indicators, together with the test that should have caught it.
