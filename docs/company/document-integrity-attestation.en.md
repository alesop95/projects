# Cryptographic integrity attestation of received documents and translations

**Sector**: language services and professional translation company

**Period**: 10/2026 - ongoing

**Role**: IT Manager, designer and developer

**Technologies**: C# (.NET, Windows desktop), SHA-256, RFC 3161 timestamps, CMS signatures, X.509, Outlook

## Context

A client asked, in the security requirements of a tender, to be able to prove that received documents had not been modified between receipt and delivery of the translation.

## What was done

An implementation study and a prototype desktop application for project managers, who do not run commands: they open a window and work on the email, not on individual files, with one click for all the attachments of a message, or by dragging in files received through other channels. The application computes SHA-256 hashes of the originals, binds them to an RFC 3161 timestamp and to a CMS signature with an X.509 certificate, and records what was delivered. The versioned code contains no secrets or internal addresses, and the executable is built only in its own folder so as not to trigger endpoint defences.

## Result

The prototype has been released in dated versions and tested; it remains a proposal, not yet adopted as a company measure.
