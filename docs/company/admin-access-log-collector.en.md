# Central collector for system administrator access logs

**Sector**: SME providing business services

**Period**: 09/2026 - ongoing

**Role**: Head of IT, designer and developer

**Technologies**: Debian, Proxmox VE, Python, Bash, PowerShell, pytest, systemd, rsyslog, SQLite, nginx, Microsoft Graph, OpenSSL, RFC 3161 timestamps, SHA-256

## The problem is who holds the evidence

Collecting administrator access logs in one place is the easy part. The question that shaped the project is a different one: if a system administrator can write to the machine that stores their own access records, those records prove very little. So I started from a custody model, before choosing any software. Whoever administers the systems does not hold the evidence of their own access, and the collector is split into three tiers, collection, evidence and analysis, with separate duties and responsibilities.

## The three tiers

```mermaid
flowchart TD
    A["Sources that send logs"] --> C["Collection"]
    B["Sources read through an API"] --> P["Poller with durable journal"]
    P --> C
    C --> D["Evidence: batch with hashes"]
    D --> E["RFC 3161 timestamp"]
    E --> F["Package seal"]
    F --> G["Check without the originals"]
    C --> H["Analysis: local consultation"]
    C --> I["Analysis: observer and alerts"]
```

Collection receives logs from the sources that can send them. For devices that can only be read through the vendor's cloud API I wrote a poller that keeps a durable journal: if it stops halfway, on restart it knows what it has already fetched and what it has not, instead of starting again from a guessed time. Every source has its own runbook, and a matrix compares coverage with the whole network inventory. Each node appears in it with a reasoned outcome, because a missing row looks exactly like an oversight.

Evidence works in batches. A periodic audit closes a batch, computes its SHA-256 hashes, binds them to an RFC 3161 timestamp and seals everything into a package that can be verified without the original logs: whoever checks integrity does not have to read people's access records. The chain can be resumed, meaning that an interruption between two steps picks up from the step where it stopped. The design also includes a copy to a separate store, read back after writing, because a successful write does not tell you the file will be readable.

Analysis is the tier people consult. A page served by nginx shows the results locally, and an observer sends alerts through Microsoft Graph.

## Two choices and their alternatives

For this purpose I preferred a dedicated collector to a general-purpose SIEM, after a written comparison of the two. A SIEM is built to correlate events and look for anomalies; here the requirement everything else depends on is proving that a record has not been touched, and who holds it.

The second choice concerns transport. A Linux observability pilot with Grafana Loki led me to set one requirement ahead of all others: log transport is accepted only once a durable queue with a space limit has been proven. Durable, because whatever is waiting must survive a restart; limited, because a queue that grows forever fills the disk of the machine it was meant to protect.

## How it is installed and tested

Services are deployed on the machine from a plan that carries its own fingerprint: if the plan changes after approval, the fingerprint no longer matches. A backup comes first, and the rollback is manual and preserves unrelated changes, meaning those someone else made in the meantime for their own reasons.

The guarantees are declared one by one, and each has automated tests in pytest. The suite includes mutations introduced on purpose: the code is altered at a point that matters and at least one test has to fail. If they all stay green, that guarantee was not being measured. Field acceptance is kept separate from local tests, which on their own are not enough to declare a guarantee operational.

## Status

As of December 2026 the project is ongoing. It has a second co-author; the source configurations belong to the [network documentation](network-infrastructure-documentation.md) project, and work on the real devices is carried out by the operator.
