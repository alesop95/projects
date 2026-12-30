# Mailbox export and archiving toolkit

**Sector**: SME providing business services

**Period**: 06/2026, completed

**Role**: Head of IT, systems administrator

**Technologies**: PowerShell, Exchange Online PowerShell, Microsoft Graph (read-only licence check), classic Outlook (COM automation), PST files, SHA-256, UNC network paths

## What was needed

Two shared mailboxes had a full online archive. Freeing space means deleting, and before deleting you need a static copy of the entire content, primary mailbox and archive, that you can say with certainty is complete. Nearly all of the work lies in that certainty.

## The planned route and the one taken

The planned method was a server-side export through eDiscovery: you submit the request and the service prepares the files, without going through anyone's computer. A read-only licence check confirmed that it was not feasible with the licence available. So I exported from the client, with classic Outlook driven through COM, which is slower and more fragile but produces the same PST files.

The fragility showed on the large folders. Long streams from the online archive kept breaking off, so I split those folders by date range: if one slice fails you redo that slice, not the whole folder. COM automation brought problems of its own, start-up errors and temporary files to clean up, which the scripts handle.

```mermaid
flowchart TD
    A["Read-only mailbox state"] --> B{"Server-side export feasible?"}
    B -->|"no, because of the licence"| C["Export from classic Outlook"]
    C --> D["Large folders split by date"]
    D --> E["PST files"]
    E --> F{"Counts equal per folder?"}
    G["Server-side counts"] --> F
    F -->|"no"| C
    F -->|"yes"| H["Network copy with SHA-256"]
    H --> I["Emptying: separate, manual phase"]
```

## How you know it is finished

A PST file that has stopped growing looks complete. It may be, or the export may have stopped halfway and left a stable file that opens normally and is missing part of the mail. So size proves nothing.

I looked for the proof in the counts. For each file I counted the items folder by folder and compared them with those reported by the server, leaving out the items that cannot be exported. A per-folder comparison also tells you where something is missing, while a single total would only say that something is, and a few non-exportable items would be enough to make it look wrong when it is right.

The copy to the network archive gets a different check, because the risk is different: at that point the file is already complete and can only be damaged in transfer. Comparing the SHA-256 hash before and after is enough.

## The scripts do not delete

The PowerShell scripts are parametric, separated by responsibility and idempotent, meaning they can be run again after an interruption without doing harm. They read and export, and none of them knows how to empty a mailbox. Deletion is a separate, manual phase, described in a guide that needs its own authorization. Keeping it out of the code removes the worst possible mistake, a wrong parameter that deletes instead of copying.

A mailbox holds personal data of the people who wrote to it, so after the export I also documented the GDPR compliance of the operation. From the procedure I derived a reusable skill, with its own compliance check.

## Outcome

The export was completed in June 2026 with matching counts per folder and hashes verified after the copy. The runbook and the scripts can be used on other mailboxes by changing the parameters.
