# Commercial data analysis from two management systems and email, with leads for the CRM

**Sector**: SME providing business services

**Period**: 11/2026 - ongoing

**Role**: IT Manager, owner and reviewer, lead developer with a contributing colleague

**Technologies**: Python 3.12, DuckDB, Parquet, SQL, Odoo XML-RPC, Microsoft Graph, Docker and MariaDB (isolated copy), Ollama (local language model), GPG, pytest, Ubuntu 24.04 on Proxmox VE, SSH

## Context

Commercial data lived in two management systems, a legacy one and the current one, with different formats, and in a few mailboxes. Nobody could query them together to understand which clients resemble the best ones and where to look for new ones.

## What was done

An ETL pipeline on a dedicated server, from which the data never leaves: only aggregates or targeted extracts go to the workstations. The extractors read the current system through XML-RPC, with a client that accepts read methods only, and email through Microsoft Graph with a certificate, read-only and only on the mailboxes authorized by the data controller, while the legacy system comes from an isolated copy of its database, hosted in a temporary container; everything lands in DuckDB and Parquet, with email on an encrypted disk and an archive encrypted with GPG. The legacy system is normalized into the format of the current one, and a single SQL views file serves both sources for segments, groups, sectors and leads. Each column has a usage rule declared in a policy file, each source has its own system group, and browser querying, which goes through an SSH tunnel, is read-only, capped at 500 rows and logged.

On top sit client reconciliation across the two sources, with declared rules and a local language model that only proposes similarities and sectors, and the graph of client history. The business views on duplicate leads and leads by sector, the analysis and web research tools and part of the tests come from the team, and go through pull request review. I took care of the architecture and the data rules, the extractors, the common format, the release process, the hardening of the machine and the lead generator.

The last step is not read-only: an import file with a preview brings leads into the CRM, already assigned to salespeople with their activities. The acquisition of contacts follows the data protection rules set by the data controller, and the flow stops at the lead in the CRM. Releases start only from the main branch, with file hashes and the commit written onto the server; the machine has a measured security baseline and a living document that records the hardening interventions, each reversible and verified.

## Result

The code uses almost only the Python standard library plus DuckDB, and the tests, more than a hundred, run with a single command on the workstation and on the server; numbered releases on the machine are over fifty. The lead generator is released, but leads have so far been loaded only on a test instance of the management system, not into the production CRM: the move to production depends on the evolution of the management system, after which leads will go in through the API with a dedicated user.
