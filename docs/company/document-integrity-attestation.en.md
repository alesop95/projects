# Cryptographic integrity attestation of received documents and translations

**Sector**: SME providing business services

**Period**: 10/2026 - ongoing

**Role**: IT Manager, designer and developer

**Technologies**: C# (.NET Framework 4.8, WinForms, no external dependencies), SHA-256, RFC 3161 timestamps, CMS/X.509, Authenticode, Outlook, PowerShell

## Context

A contractual security requirement asked to be able to prove that received documents had not been modified between receipt and delivery of the translation. This is a proposal: it has not yet been adopted as a company measure.

## What was done

I carried out the implementation study, first checking the facts about the infrastructure, and built a prototype desktop application for project managers, who do not run commands: they open a window and work on the email, not on individual files. I chose C# to distribute a signed executable, compiled with the compiler already present in Windows, with no Visual Studio and no external packages. The application computes SHA-256 hashes of the originals and records each event in a log where every entry binds the hash of the previous one, with an RFC 3161 timestamp from an external authority on the hash of each event and a periodic seal, because whoever administers must not hold the evidence. The log lives on a dedicated share with write locking ten minutes after the last write; testing it on the NAS is still to be done. CMS and X.509 serve to verify the timestamp authority's signature on the stamps; the application's own signature is the Authenticode signature of the executable.

Registration is per channel: classic Outlook, the new Outlook through .eml files, portals and client areas. The application reads the provenance of the downloaded file and states its own limit, namely that integrity is attested from the moment of download. I also defined the code-signing policy, created the company certification authority and the signing certificate, and prepared centralised distribution. The executable is made recognisable with a signature and a recorded hash. The versioned code contains no secrets or internal addresses.

## Result

The first signed release is dated 14 October 2026 and the prototype was tested with manual tests of receipt, delivery and tampering. There has been no further work on the project since that release, and it remains a proposal not yet adopted as a company measure.
