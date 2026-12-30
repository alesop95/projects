# Corporate mailbox monitoring toolkit

**Sector**: SME providing business services

**Period**: 05/2026 - ongoing

**Role**: Head of IT, systems administrator

**Technologies**: PowerShell, Microsoft Graph, Exchange Online PowerShell, registered application with certificate authentication, Python, openpyxl, SQLite, Windows Task Scheduler

## The problem

A full primary mailbox stops receiving mail, and whoever writes to that address gets the message bounced back. The company mailboxes were filling up without warning. There was no usage history either, and without history you cannot tell a large, idle mailbox from a small one that will be full in three months.

## How it is built

```mermaid
flowchart TD
    A["Daily scheduled task"] --> B["Collection in PowerShell"]
    K["Microsoft Graph and Exchange Online"] --> B
    B --> C["History in SQLite"]
    B --> D["80% and 95% thresholds"]
    B --> E["JSON contract"]
    C --> F["Weekly trend"]
    D --> G["Summary to the IT department"]
    D --> H["Notice to the mailbox owner"]
    E --> I["Excel reports in Python"]
```

Every day a PowerShell script reads all the mailboxes through Microsoft Graph and Exchange Online. For each one it collects 22 metrics, among them usage and quota of the primary mailbox and the archive, growth over the last 30 days and inactivity, and saves them to a SQLite database that keeps the history with no expiry. Access goes through a registered application and a certificate, so nobody has to sit at the screen and confirm a login.

There are two languages because there are two jobs. PowerShell has the official Exchange modules and handles authentication, collection and sending. Python writes the Excel files with openpyxl, which would be more awkward in PowerShell. Between them sits an explicit JSON contract: every field has an agreed name, and the reports can be regenerated or tested on a sample file without querying the mail system.

## Two stores, two thresholds, two texts

The primary mailbox and the online archive are treated as two separate problems, because they have separate quotas and different consequences: if the first fills up, mail stops arriving; if the second does, the first loses its overflow and will fill up later. A single percentage would hide both cases.

At 80% and at 95% the IT department gets a summary and the mailbox owner a personal notice. The text differs between the two thresholds. At the first there is time to tidy up, at the second mail is about to stop, and people learn to ignore the same message sent twice.

The daily Excel reports separate licensed mailboxes from functional ones and colour usage in three bands. The latest 365 copies of each type are kept: the sheets are a view, while the data that must not be lost is in the database. A trend report is added every week.

## The day nothing arrives

In October the service was down for 23 days, because after a restart the scheduled task no longer started. Monitoring that goes quiet reads as good news, which is the flaw of any system that speaks up only when something crosses a threshold. I added a liveness check external to the service, with a single job: noticing when the run has not happened.

## The tools that came later

With authentication and collection already in place, other questions became cheap to answer. After June I added the export of users with their licences, a tool for decommissioning a mailbox, a delegation matrix with a formula sheet, the export of external senders and the classification of suppliers. All of them are read-only.

## Status

The toolkit has been in operation since May 2026 and I run it. The history is daily, with two gaps.
