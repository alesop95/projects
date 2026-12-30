# Containerized deployment of an open-source project management platform

**Sector**: SME providing business services

**Period**: 10/2025, installed and not in use

**Role**: Head of IT, systems administrator

**Technologies**: self-hosted OpenProject with Docker Compose, Ubuntu 24.04 on Proxmox VE, PostgreSQL

## The choice

Planning activities with dependencies and deadlines called for a tool with Gantt charts. I compared four alternatives, including desktop applications, text-based tools and a spreadsheet add-in, and the comparison led to trying OpenProject. A Gantt chart made with a desktop program or a text file is a document to pass around; OpenProject is a web application, and the plan lives in one place.

## The installation

OpenProject runs with the official Docker Compose setup and PostgreSQL on an internal Ubuntu 24.04 virtual machine hosted on Proxmox. I configured the network so that workstations can reach it, and outgoing mail for notifications. I resized the disk more than once, extending the filesystem when space ran out: an initial size planned around the application is not enough, because container images and data volumes live there too.

## Installed and not in use

The instance works on the internal network, but as of December 2026 nobody uses it for actual work. This page documents the evaluation and the installation, not the adoption of the tool.
