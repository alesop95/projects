# Migration of a legacy management software to a supported operating system

**Sector**: SME providing business services

**Period**: 02/2026 - ongoing

**Role**: IT Manager, systems administrator

**Technologies**: Ubuntu 24.04 LTS, Docker, separate containers for production and testing, relational database (MariaDB), Proxmox VE

## Context

A historical management system, now used as a consultation archive: it is consulted internally for historical data. It was hosted inside the company's virtualized infrastructure.

## What was done

The software was rebuilt on a supported system, a new Ubuntu 24.04 LTS virtual machine on the Proxmox infrastructure, with the application and its database in containers. The same machine runs two independent instances, one for production and one for testing, each with its own database, so that changes can be tried out before touching the archive users consult. The migration was led as IT Manager, with contributions from the team.

## Result

The historical data can be consulted from an instance running on a supported operating system, with a testing environment separate from production.
