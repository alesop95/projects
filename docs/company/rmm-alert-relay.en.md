# Forwarding RMM platform alerts to Telegram

**Sector**: SME providing business services

**Period**: 07/2026 - ongoing

**Role**: IT Manager, designer and developer, platform administrator

**Technologies**: Python, requests, OAuth2 with client credentials, the public API of an RMM platform, Telegram Bot API, unittest, Windows Task Scheduler

## Context

The RMM platform monitors the workstations and alerts land in a console. Serious alerts had to reach the team on a channel already in use, without exposing a public address.

## What was done

I wrote a Python relay on my own that polls the platform's active alerts through its API at regular intervals and forwards them to a technical-team Telegram group. I chose polling over webhooks because webhooks would have required public exposure, and a service hosted by me over no-code or paid tools, which would have introduced a third party. Authentication uses OAuth2 with client credentials and a scope limited to monitoring.

The relay deduplicates alerts by identifier and severity, with local state on file, and forwards only the highest levels, with a compact HTML message that mentions the people in charge. The relay applies a filter by organization and discards alerts it cannot attribute. The code is split into separate modules for configuration, platform client, Telegram client, state, formatting and orchestration. The roughly twenty tests use simulated external services, and the relay runs as a Windows scheduled task with a documented restart procedure.

## Result

The relay has been in operation since August 2026; the project has about 830 lines of code and tests, and it was extended with an ISO/IEC 27001 compliance check for the project's use.
