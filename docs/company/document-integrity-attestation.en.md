# Cryptographic integrity attestation of received documents and translations

**Sector**: SME providing business services

**Period**: 10/2026 - ongoing

**Role**: Head of IT, designer and developer

**Technologies**: C# (.NET Framework, WinForms, no external dependencies), SHA-256, RFC 3161 timestamps, CMS/X.509, Authenticode, Outlook, PowerShell

## The starting question

A contractual security requirement asked for a way to prove that a received document had not been modified between receipt and delivery of the translation. Computing a hash is trivial. The hard part is convincing someone, months later, that the hash was written on that day and that nobody, system administrators included, has rewritten it since.

I carried out the implementation study, checking the facts on the infrastructure first, and built a prototype. It is a proposal: it has not been adopted as a company measure.

## The log

The application computes the SHA-256 hash of the originals and writes an event to a log. Every event contains the hash of the previous one, so changing an old line breaks all those after it. The chain alone is not enough, because whoever holds the whole log could recompute it from scratch. That is why the hash of each event gets an RFC 3161 timestamp from an external authority, which receives only the hash and never the document.

The alternative was to sign events with a key kept in house. I dropped it because of the principle behind the whole design: whoever administers must not hold the evidence, and an internal key is bound to sit in the hands of someone who administers.

```mermaid
flowchart TD
    A["Mail or file from a portal"] --> B["SHA-256 hashes of the originals"]
    B --> C["Event linked to the previous one"]
    C --> D["External RFC 3161 timestamp"]
    D --> E["Write-locked log"]
    E --> F["Periodic seal"]
    E --> G["Check at delivery"]
    H["Originals at delivery time"] --> G
```

The log sits on a dedicated share that blocks changes to files already written, and a periodic seal fixes its state. CMS and X.509 are used to verify the authority's signature on the timestamps. The project's own signature is a separate matter, the Authenticode one on the executable.

## A window instead of a command

The people who receive the documents are project managers, who do not open a terminal. The prototype is therefore a desktop application with a window, and it works on the whole email and not on single attachments, because the email is the unit a project manager thinks in.

Registration goes by channel: classic Outlook, the new Outlook through an .eml file, portals and customer areas. For downloaded files the application reads the origin that Windows notes alongside the file. There is a limit here, and the program states it to its user: integrity is attested from the moment of download, and it can say nothing about what happened before.

## Why C# and the Windows compiler

I chose C# to distribute a single signed executable. I build it with the compiler already present in Windows, without Visual Studio or external packages: anyone who has to review the program has the source in front of them and no third-party library to check, which matters more than coding comfort for a tool that produces evidence.

Around the executable I defined the code-signing policy, created the company certificate authority and the signing certificate, and prepared central distribution. The program makes itself recognizable through its signature and its registered hash. The versioned code contains no secrets and no internal addresses.

## Status

The first signed release is dated 14 October 2026. The prototype was tested by hand in three situations: receipt, delivery and tampering with a file. Work stopped after that release, and as of December 2026 the project remains a proposal.
