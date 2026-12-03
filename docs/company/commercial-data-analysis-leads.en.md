# Commercial data analysis from two management systems and email, with leads in the CRM

**Sector**: language services and professional translation company

**Period**: 11/2026 - ongoing

**Role**: IT Manager, lead developer, with a colleague

**Technologies**: Python 3.12, DuckDB, Parquet, SQL, Odoo XML-RPC, Microsoft Graph, Ubuntu 24.04, SSH

## Context

Commercial data lived in two management systems, a legacy one and the current one, with different formats, and in a few mailboxes. Nobody could query them together to understand which clients resemble the best ones and where to look for new ones.

## What was done

An ETL pipeline on a dedicated server, from which the data never leaves. The extractors read the current system through XML-RPC and email through Microsoft Graph with a certificate, read-only and only on the mailboxes authorized by the data controller, while the legacy system comes from an isolated copy of its database; everything lands in DuckDB and Parquet, with email on an encrypted disk. The legacy system is normalized into the format of the current one, and a single SQL views file serves both sources for segments, groups, sectors and leads. On top sit client reconciliation across the two sources, a local language model for similarity and sectors, and the last step, which is not read-only: an import file that brings leads into the CRM, already assigned to salespeople with their activities. Querying goes through SSH with each person's own key, releases from the main branch carry file hashes and the commit onto the server, and the two-person work goes through pull request reviews.

## Result

The code uses only the Python standard library plus DuckDB, and tests run with a single command on the workstation and on the server. The project produces leads already loaded and assigned in the CRM.
