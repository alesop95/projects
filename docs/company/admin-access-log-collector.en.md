# Central collector for system administrator access logs

**Sector**: language services and professional translation company

**Period**: 09/2026 - ongoing

**Role**: IT Manager, designer and developer

**Technologies**: Debian 13, Proxmox VE, Python, pytest, systemd, RFC 3161 timestamps, SHA-256

## Context

Italian regulation on system administrators requires their access to be logged and kept intact and unalterable, and a client's security requirement asked for proof of it. Logs were scattered across devices and nobody kept them separately from the people who administer.

## What was done

An open-source collector on a Debian 13 virtual machine in Proxmox, designed from a custody model: whoever is a system administrator does not hold the evidence of their own access, and the system is split into three tiers, collection, evidence and analysis. Each source, namely hypervisor, firewall, NAS, server management console and network, has a runbook with real acceptance tests kept apart from local tests, and a matrix checked by a tool compares coverage with the whole network inventory. The integrity chain links log batches to an RFC 3161 timestamp, verifies them cryptographically, seals them and copies them to a separate store, reading them back, with batches resumable for up to seven days and checks for a watchdog. The choice not to adopt a general-purpose SIEM is documented with a written comparison.

## Result

The suite has 810 test functions; in the latest acceptance report 189 Linux tests passed with no errors or skips, and four deliberately introduced mutations were detected. The project itself states what it does not prove yet, such as immutable storage and independent custody, until an acceptance test proves it.
