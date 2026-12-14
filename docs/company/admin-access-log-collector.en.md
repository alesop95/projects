# Central collector for system administrator access logs

**Sector**: SME providing business services

**Period**: 09/2026 - ongoing

**Role**: IT Manager, designer and developer

**Technologies**: Debian 13, Proxmox VE, Python, Bash, PowerShell, pytest, systemd, rsyslog, SQLite, nginx, Microsoft Graph, OpenSSL, RFC 3161 timestamps, SHA-256

## Context

A central collection point was needed, separate from the administrators, for access logs, with proof of integrity.

## What was done

I designed and developed an open-source collector on a Debian 13 virtual machine in Proxmox, starting from a custody model that I decided: whoever is a system administrator does not hold the evidence of their own access, and the system is split into three tiers, collection, evidence and analysis. I wrote the modules for collection, evidence, the integrity chain and consultation, the runbooks for each source, and the matrix that compares coverage with the whole network inventory, in which every node has a reasoned outcome. The sources are hypervisor, firewall, NAS, server management console, network and, more recently, Windows workstations, with role-based profiles and a pilot. For cloud-managed switches a poller with a durable journal queries the vendor's API. Results are consulted locally through a page served by nginx, and an observer sends alerts through Microsoft Graph.

The integrity chain can be resumed: a daily audit produces a package that can be verified without the originals, binds it to an RFC 3161 timestamp, seals it and is set up to copy it to a separate store, reading it back, but custody on an external store is not yet active. Deploying the services onto the machine is bound to a plan with a fingerprint, a backup and a manual rollback that preserves unrelated changes. A Linux observability pilot with Grafana Loki led me to make log transport conditional on proving a durable queue with a space limit. I evaluated and rejected a general-purpose SIEM with a written comparison. The project has a second co-author; the source configurations belong to the network documentation project and interventions on real devices are carried out by the operator.

## Result

The project is ongoing; the guarantees it will offer are declared one by one and verified with automated tests, while acceptance testing is under way. The test suite includes mutations introduced on purpose to check that the tests detect them, and the Windows profiles are tested with automated tests, while the pilot on an isolated machine is under way.
