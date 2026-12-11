# Mailbox export and archiving toolkit

**Sector**: SME providing business services

**Period**: 06/2026, completed

**Role**: IT Manager, systems administrator

**Technologies**: PowerShell 5.1 and 7, Exchange Online PowerShell, Microsoft Graph (read-only licence check), classic Outlook (COM automation), PST files, SHA-256, UNC network paths

## Context

Two shared mailboxes had a full online archive. Before freeing up space, a static and verified copy of the entire content, primary mailbox and archive, was needed on a network archive.

## What was done

I checked the state of the mailboxes in read-only mode and chose the method. The planned one was server-side export through eDiscovery, but the server-side method was not practicable with the licence available, so I exported from the client: a read-only licence check confirmed this. I ran the export from classic Outlook, splitting the largest folders by date range, because long streams from the online archive kept breaking off, and handling COM automation errors and temporary files. I proved completeness by counting the items of each exported file folder by folder and comparing them with the server-side counts, excluding items that cannot be exported, since the size of a file that has stopped growing does not prove that the export has finished. The files were copied to the network archive with SHA-256 verification.

The PowerShell scripts are idempotent, parametric and separated by responsibility, and only read and export: none of them deletes or empties mailboxes. Deletion is a separate step, described in a separate guide that has to be authorised. Later I documented the GDPR compliance of the operation and turned the procedure into a reusable skill, with its compliance check.

## Result

The content of the two mailboxes is archived on the network with matching counts per folder and verified checksums, and the runbook and scripts are reusable on other mailboxes. Emptying the mailboxes is a separate, manual phase.
