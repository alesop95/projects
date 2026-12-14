# Corporate mailbox monitoring toolkit

**Sector**: SME providing business services

**Period**: 05/2026 - ongoing

**Role**: IT Manager, systems administrator

**Technologies**: PowerShell 5.1, Microsoft Graph, Exchange Online PowerShell, registered application with certificate authentication, Python, openpyxl, SQLite, Windows Task Scheduler, SMTP

## Context

The company mailboxes filled up without warning, and a full primary mailbox stops receiving mail. There was no history of mailbox usage on which to assess the growth of individual mailboxes.

## What was done

I am the sole author and operator of the toolkit. A PowerShell script, run every morning by a scheduled task, reads all mailboxes through Microsoft Graph and Exchange Online, collects 22 metrics for each one (usage and quota of the primary mailbox and of the archive, growth over the last 30 days, inactivity, automatic forwarding, legal holds) and stores them in a SQLite database that keeps the history with no expiry. The same script evaluates the thresholds and sends the alerts. Authentication uses a registered application with a certificate, so the run needs no interactive sign-in. Primary mailbox and online archive are treated as two separate problems: when 80% or 95% is exceeded, the IT department receives a summary and the mailbox owner a personal notification, with a different text for each of the two thresholds, while room and equipment mailboxes are excluded. PowerShell and Python talk through an explicit JSON contract: PowerShell handles authentication, collection and sending, while Python produces the daily Excel reports, split between licensed and functional mailboxes, with three-band colour thresholds, and a weekly trend report. The Excel files are kept as the latest 365 copies per type.

After June I added read-only tools: an export of users with their licences, the decommissioning of a mailbox, a delegation matrix with a spreadsheet of formulas, the export of external senders and the classification of suppliers.

## Result

The toolkit has been in operation since May 2026, with a 23-day outage in October caused by a credential invalidated by a workstation restart, and has built up a daily history, with two gaps, of the usage of every mailbox, with the weekly trend reports. I added a liveness check external to the service.
