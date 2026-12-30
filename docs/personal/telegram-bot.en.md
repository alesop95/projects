# telegram-bot

Prototype of a Python Telegram bot with SQLite locally and PostgreSQL in the cloud.

- **Repository**: [alesop95/telegram-bot](https://github.com/alesop95/telegram-bot)
- **Technologies**: Python, Telegram Bot API
- **Period**: 09/2025, paused

A prototype Telegram bot in Python, started to get a few Telegram Premium conveniences without the subscription: messages with buttons, reusable texts, per-user preferences. The code dates from September 2025 and went into git in June 2026, with no changes since. As written today it does not start, either locally or in its cloud version. This page covers the design and the errors that stop it.

## Two entry points, one set of commands

```mermaid
flowchart TD
    T["Telegram"] --> L["main.py: local"]
    T --> C["main_cloud.py: cloud"]
    L --> H["BotHandlers: commands and buttons"]
    C --> H
    C --> F["FastAPI: health and metrics"]
    H -->|"direct calls"| S[("SQLite")]
    H -->|"missing await"| P[("PostgreSQL")]
```

The library is python-telegram-bot 20.7. You choose the environment by the file you launch, not through a variable read somewhere along the way: `main.py` opens a SQLite file and needs nothing else, while `main_cloud.py` requires PostgreSQL, exposes a FastAPI health check and counts requests and durations with Prometheus. The price is duplication, since the five handlers for photos, video, audio, documents and stickers are copied into both files.

Eight commands are registered, all in `BotHandlers`, which receives the database manager through its constructor. The schema has five tables: users, settings, message templates, scheduled messages, statistics. On PostgreSQL the same tables gain JSONB columns, cascading deletes and a partial index covering only messages still to be sent.

## Where the cloud version breaks

The two database managers have methods with the same names, and the documentation calls this a single interface. It isn't one: the SQLite manager is synchronous, the PostgreSQL one is made of coroutines. The commands call both without `await`, so on PostgreSQL writes never start and reads return a coroutine instead of the settings. The wrapper that measures timings has the same flaw. It is declared `async` and nobody awaits it, so the library receives a coroutine where it expects a function.

Two more errors also affect the local start. The code uses `filters.DOCUMENT` and `filters.STICKER`, names that do not exist in 20.7, and it awaits `run_polling`, a synchronous method, from inside an event loop that is already running. These conclusions come from reading the code next to the library's source, without running the bot.

## Seven tests that never ran

There are seven tests, all on the PostgreSQL manager. The GitHub Actions workflow runs them against a real database in a container, and only if they pass does it build the Docker image and deploy to Railway and Render. Of the 65 runs recorded between June and December 2026, none is green. The log of the last one says why: Python cannot find the `src` package and pytest gives up during collection. The security job fails alongside every time, tied to a retired version of a GitHub action. The gate did its job, and the deployment steps show as skipped in all 65.

One of the tests would pass regardless. It checks that cleaning up old data leaves recent data alone, but the cleanup query puts a `COUNT` inside `RETURNING`, which PostgreSQL rejects, and the method catches the exception and logs it. Recent data survives because nothing gets deleted at all.

## What is really behind the menus

The choice among five themes is saved, yet no message changes its look: the function that applies the style lives in `formatters.py`, a module nothing else imports. To create a template the bot suggests the `/save_template` command, which is not registered. Scheduled messages have a table and a date parser but nothing that sends them. Redis is listed in the dependencies and in the Docker Compose file without a single line using it.

## Where to pick it up

The order is forced: let the tests find `src`, make the SQLite side asynchronous too so that commands have a single contract, fix the filters and the startup, then add a test on at least one command. Until then there is no point in talking about deployment. The project is on hold.
