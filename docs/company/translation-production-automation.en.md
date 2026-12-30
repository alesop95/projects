# Automation for language production

**Sector**: SME providing business services

**Period**: 10/2024 - ongoing

**Role**: Head of IT, script developer, client of the new backup destination on a NAS

**Technologies**: PowerShell, AutoHotkey, Windows Task Scheduler, Python, spaCy, NLTK, openpyxl, network share

## Before and after translation

A downloaded website, a PDF, an XML file exported from some other program: material sent for translation is rarely ready for the translation tool, and the tools of the trade do not always accept orders from a program. These automations work at both ends. One group of Python scripts prepares the texts and puts them back together after translation; a second group, in PowerShell and AutoHotkey, exports the translation memories for backup.

```mermaid
flowchart TD
    A["Windows scheduled task"] --> P["PowerShell script"]
    P --> D["Dated folder"]
    P --> X["Configuration file: new path"]
    P --> K["AutoHotkey"]
    P --> R["Log and retention in days"]
    K --> E["Vendor's export tool"]
    X --> E
    E --> D
    D -.-> N["Company NAS: planned"]
```

## The skeleton with placeholders

The collection holds about twenty scripts, written between October 2024 and September 2025 for actual projects, and it is a team effort. My share includes text extraction from HTML, PDF, XML, Word and Excel, the conversions, and the skeleton flow, which is the most interesting piece.

The problem is to hand back a file identical to the original in everything but its sentences. The script pulls out the text and leaves a numbered placeholder where it was: the result is a skeleton, which nobody touches, and a list of sentences to translate. Once the translation is done, each sentence goes back to its number. The risk is that a line gets lost or split along the way, because from that point on every sentence would land in the wrong place, in a file that opens without errors. That is why the flow counts the items before and after, and the two numbers have to match.

The other scripts deal with smaller nuisances: splitting an Excel file that is too large, sampling down a translation memory, finding lines over the allowed length. One extracts n-grams with spaCy and NLTK, to see which expressions recur in a text and agree on terminology before starting.

## Driving a program that was not meant to be driven

Translation memories live on the CAT tool's sharing server, and the vendor's program for exporting them has a graphical interface only. In November 2025 I built the automation around that program. The PowerShell script creates the dated folder, rewrites the destination path in the job configuration file and then hands over to AutoHotkey, which presses the buttons in place of a person. The script also keeps a log, which rotates as it grows, and deletes the copies older than the set number of retention days.

Driving a window is the least solid of the conceivable solutions: one update that moves a button is enough to break it. I chose it because the export tool offers no programmable interface, and I tried to shrink the fragile part. Everything that can be done outside the window, meaning folders, paths, log and cleanup, is done by PowerShell; AutoHotkey is left with launching the export. A separate test checks the prerequisites before the job is scheduled.

The real snag was the configuration file. I had written the first version from an assumption about its structure, and the actual one was different: the part that rewrites the path was adapted after opening the file and reading it. In all there are four files, about thirteen hundred lines.

## Status in December 2026

The export flow was built and now has to move to a new destination, a company NAS with restricted access and encrypted transport, for which I am the internal client. The code for the new export has not been integrated yet. The preparation scripts served the projects of 2024 and 2025 and are no longer being developed.
