# Automation for language production

**Sector**: SME providing business services

**Period**: 10/2024 - ongoing

**Role**: IT Manager, script developer, client of the new backup destination on a NAS

**Technologies**: PowerShell, AutoHotkey, Windows Task Scheduler, Python, spaCy, NLTK, openpyxl, network share

## Context

The work of project managers and translators goes through tools that do not always expose a programmable interface, and through material that has to be prepared before translation: downloaded websites, PDFs, XML files, Word and Excel documents. Part of these operations was repeated by hand for every project, and the backup of translation memories has been automated.

## What was done

Two groups of tools. The first, from October 2024 to September 2025, is a collection of about twenty Python scripts to prepare material for translation: text extraction from HTML, PDF, XML, Word and Excel, splitting of large Excel files, sampling down a translation memory, n-gram extraction with spaCy and NLTK to spot recurring terminology, detection of overlong lines, and flows that extract the text into a skeleton with numbered placeholders and put it back after translation, with check counts before and after. The extraction and conversion scripts and the skeleton flow are mine; one folder of scripts and part of the documentation come from other team members.

The second, from November 2025, is the daily backup of translation memories from the CAT tool's sharing server: a PowerShell script creates the dated folder, rewrites the destination path in the job configuration file, drives the vendor's export tool with AutoHotkey, since it has no programmable interface, writes a rotating log, applies a retention policy in days and runs as a scheduled task; a configuration test checks the prerequisites before scheduling. It is three components of about thirteen hundred lines, and I had to adapt them to the real structure of the tool's configuration file, which differed from what I had assumed at first.

The automatic daily backup of translation memories was built, and the flow is now being moved to a new network destination: a company NAS with restricted access and encrypted transport. The code for the new export is a contractor's and has not been integrated yet.

## Outcome

Translation memories have an automatic daily backup with controlled retention; moving that flow to a new destination is the open work. The material preparation scripts were used in the 2024 and 2025 projects and are no longer being developed.
