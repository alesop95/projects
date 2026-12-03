# Documented acquisition of conversations with chain of custody

**Sector**: language services and professional translation company

**Period**: 11/2026 - ongoing

**Role**: IT Manager, developer

**Technologies**: PowerShell, Python, Microsoft Graph, SHA-256, PDF

## Context

When the data controller instructs whoever manages the systems to extract a company conversation, the copy has to be verifiable by third parties and the extraction has to stay within the instruction, without the technician deciding whether it is lawful.

## What was done

PowerShell and Python tools that acquire a direct conversation through Microsoft Graph and produce five files: a readable, printable view, a table of the messages, a technical archive with the original responses and a request log without tokens, a PDF report with provenance, checks performed and declared limits, and a SHA-256 manifest. The program stops before reading credentials until the instruction is signed and bound by hash, looks only for the chat with exactly those two members and only in the requested period, and compares every message across original response, technical copy and views. The manifest's hash is kept separately, as an independent reference against a change made together with the files.

## Result

The tool verifies the delivered copy file by file, and the report also states what the program cannot attest.
