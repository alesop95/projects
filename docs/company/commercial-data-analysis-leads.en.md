# Commercial data analysis from two management systems and email, with leads for the CRM

**Sector**: SME providing business services

**Period**: 11/2026 - ongoing

**Role**: Head of IT, owner and reviewer, lead developer with a contributing colleague

**Technologies**: Python 3.12, DuckDB, Parquet, SQL, Odoo XML-RPC, Microsoft Graph, Docker and MariaDB (isolated copy), Ollama (local language model), GPG, pytest, Ubuntu 24.04 on Proxmox VE, SSH

## Two management systems that do not talk

Commercial data lived in two management systems, a legacy one and the current one, with different formats, and in a few mailboxes. Nobody could query them together to see which clients resemble the best ones and where to look for new ones.

## The path of the data

```mermaid
flowchart TD
    G1["Current system"] -->|"XML-RPC, read-only"| E["Python extractors"]
    G2["Legacy system, isolated copy"] --> E
    P["Authorized mailboxes"] -->|"Microsoft Graph"| E
    E --> D["DuckDB and Parquet, common format"]
    D --> V["SQL views"]
    D --> R["Client reconciliation"]
    M["Local language model"] -->|"proposes"| R
    R --> V
    V --> C["Queries over an SSH tunnel"]
    V --> L["Lead file with preview"]
    L --> T["CRM, test instance"]
```

Everything runs on a dedicated server that the data never leaves: only aggregates or targeted extracts go to the workstations. Each source is read in the way that exposes it least. The XML-RPC client for the current system accepts read methods only, so a bug in the code cannot write an order. The legacy system is not queried live: its data come from an isolated copy of its MariaDB database, in a temporary container. Email goes through Microsoft Graph with a certificate, read-only and only on the mailboxes authorized by the data controller, and stays on an encrypted disk, with an archive encrypted with GPG.

DuckDB works on files, with no database server to administer, which is enough for analytical queries run by a few people. The code uses almost only the Python standard library plus DuckDB.

## A single format

Of the two systems I took the current one's format as the reference, and the legacy data are translated into it. One SQL views file therefore serves both sources for segments, groups, sectors and leads. With two formats side by side, every view would have existed in two versions to be fixed together.

The remaining question is when two records are the same client. The reconciliation rules are declared, and the local language model, served by Ollama, only proposes similarities and sectors. On top of the reconciliation sits the graph of client history.

Access is as cautious as collection. Each column has a usage rule in a policy file and each source has its own system group. Browser queries are read-only and go through an SSH tunnel, capped at 500 rows at a time and logged.

## The only step that writes

Leads reach the CRM through an import file, already assigned to salespeople with their activities. The file has a preview, because a mistake here would land in other people's work. The acquisition of contacts follows the data protection rules set by the data controller, and the flow stops at the lead.

## Who did what

I took care of the architecture and the data rules, the extractors, the common format, the release process, the hardening of the machine and the lead generator. The business views on duplicate leads and leads by sector, the analysis and web research tools and part of the tests come from the team, and go through pull request review.

Releases start only from the main branch and write the commit and the file hashes onto the server, so it is always possible to check what is running. There are more than a hundred tests, launched with a single command on the workstation and on the server, and over fifty numbered releases. The hardening of the machine is recorded in a document updated at every step, each intervention reversible and verified.

## Status as of December 2026

The lead generator is released, but so far leads have been loaded only on a test instance of the management system. They will enter the production CRM through the API, with a dedicated user, after the evolution of the management system on which that move depends. The commercial effect therefore cannot be measured yet.
