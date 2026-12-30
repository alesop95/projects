# Forwarding RMM platform alerts to Telegram

**Sector**: SME providing business services

**Period**: 07/2026 - ongoing

**Role**: Head of IT, designer and developer, platform administrator

**Technologies**: Python, requests, OAuth2 with client credentials, the public API of an RMM platform, Telegram Bot API, unittest, Windows Task Scheduler

## An alert in a console is seen by whoever opens the console

The RMM platform monitors the workstations and collects alerts in its own console. The serious ones had to reach the technical team on a channel people already keep open, and that channel was a Telegram group.

## Asking instead of being called

The obvious route would be a webhook: the platform calls an address every time an alert is raised. That address, however, has to be reachable from the Internet, and to receive a handful of messages I would have had to publish a service, protect it and keep it up to date. I chose polling. The relay queries the active-alerts API at regular intervals, every connection starts from the inside and nothing is listening on the outside. The price is a delay of at most one interval between two runs.

I also rejected no-code tools and paid services that connect two applications. They would have done the same job with a third party in the middle, holding the platform credentials and seeing the alerts go by.

```mermaid
flowchart TD
    A["Scheduled run"] --> B["Platform client, OAuth2"]
    B --> C["Active alerts"]
    C --> D["Filter by severity and organization"]
    D --> E{"Already sent?"}
    S["Local state on file"] --> E
    E -->|"no"| F["Message formatting"]
    F --> G["Team Telegram group"]
    G --> S
```

## What happens in one run

Authentication uses OAuth2 with client credentials and a scope limited to monitoring: that token can read alerts and cannot command a workstation. The relay keeps the highest severity levels and the alerts of its own organization.

Polling has a drawback that webhooks do not have: an alert that is still active shows up again on every run. So it needs a memory, which is a local state file. The key is the pair of identifier and severity: with the identifier alone, an alert that gets worse would stay silent because it would count as already sent. The message is compact HTML that mentions the people in charge, so the notification also reaches those who have muted the group.

Configuration, platform client, Telegram client, state, formatting and orchestration are separate modules. Switching channel would mean rewriting one client and the message format.

## Tests and operation

The tests, about twenty, run against simulated external services: the code can be changed without touching the platform or writing to the group. They have a limit worth stating. A simulated service answers the way the author of the test believes the real one does, so the last word always belongs to a real alert that makes it to the phone.

The relay has been in operation since August 2026 as a Windows scheduled task, with a documented restart procedure. It is about 830 lines of code and tests. Later I added an ISO/IEC 27001 compliance check for the project's use.
