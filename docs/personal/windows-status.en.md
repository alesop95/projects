# windows-status

Reproducible setup that brings a fresh Windows 11 machine to a debloated, hardened and documented state.

- **Repository**: [alesop95/windows-status](https://github.com/alesop95/windows-status)
- **Technologies**: PowerShell 5.1, Python, winget, Veeam Agent
- **Period**: 06/2026 - ongoing

A command-line toolkit for three moments in the life of a Windows 11 PC: setting it up from scratch, knowing what state it is in, and working out what broke. It is written in Windows PowerShell 5.1 with some Python, and runs from a 41-entry menu (`Avvia.ps1`); 12 of those entries change the system and say so first. The repository is public and holds only the scripts. Machine snapshots, profile choices and exceptions live in files that git ignores.

## The machine describes itself

The first entry in the decision log says the state of the PC is never written by hand. `Snapshot-Stato.ps1` reads hardware, accounts, software, services, network and security posture and writes CSV and text files. `Compare-Snapshot.ps1` diffs two snapshots and ends with a list of alerts in 19 categories, from a new local administrator to an unsigned driver. The output is plain text because it exists to be compared, and a binary file could not be.

```mermaid
flowchart TD
  M["Avvia.ps1"] --> S["Snapshot-Stato"]
  S --> R["Secret redaction"]
  R --> F["Snapshot as CSV and text"]
  F --> C["Compare-Snapshot"]
  C --> A["Alerts by category"]
  M --> B["Allinea-BestPractice"]
  B --> F2["Gap from the baseline"]
  M --> P["Prima-Installazione"]
  J["strumenti.json: commit and SHA-256"] --> D["Digest check"]
  P --> D
  D --> T["Third-party tools"]
  T --> S
  P -.-> H["planned: Prometheus, Loki and Grafana"]
```

Secrets are masked before anything reaches the disk. For BitLocker the snapshot records the protector's identifier and never the key: if the identifier differs between two dates, the key was regenerated and the copy stored elsewhere needs replacing.

The same reasoning closed a blind spot. In one real case a recovery partition had been deleted and recreated in place, and the volume-level backup no longer recognised it. Partition count, letter and size were all unchanged, so the comparison stayed silent. Snapshots now keep the volume GUID, which is what the backup program itself remembers.

## Other people's code, with a chain of custody

RemoveWindowsAI and Win11Debloat already strip out AI features and preinstalled apps, so rewriting them made no sense. The trouble was how they are launched: one line that downloads and runs whatever happens to be at an address. `Prima-Installazione.ps1` fetches them at a pinned commit, checks the SHA-256 of the entry file against a manifest, and stops on a mismatch. Before changing anything it creates a restore point and asks for confirmation that a system image exists, because nothing brings back the packages RemoveWindowsAI deletes. It never reboots on its own, and on a PC joined to a domain, a tenant or an MDM it refuses to start without an explicit switch.

The check fired on the first real run, on 24 December 2026, against a genuine file: Git for Windows had converted the line endings to CRLF while cloning. The fix was to clone with `core.autocrlf=false` and leave the check as strict as before. A test now reproduces the case.

The security baseline has 15 checks. Ten can be applied, one at a time, each with its undo instruction. The other five are only reported: Secure Boot and BitLocker, for instance, cannot be switched on safely from a script.

## Seven gigabytes a day

The longest investigation was about committed memory that grew by roughly 7 GB a day with no process owning up to it. A sampler collected 771 readings over three boots. Correlation alone was not enough: anything that grows over time correlates, and even the backup service scored above 0.9. The slope settled it. Only one process, part of the ASUS motherboard software, cost between 259 and 274 KB per handle in all three boots. The tool then counted the memory sections that process was holding open; once it was terminated, 5.7 GB came back, 98% of the measured amount.

`Diagnostica-Vincolata.ps1` repeats the procedure on other cases. Other documents cover a faulty USB stick that hung every disk query for three days, and the recovery of working sessions from a shadow copy.

## What is still unproven

On a personal laptop, the debloat has run, and so has the step that switches off nine services, scheduled tasks and startup items. The latter freed no visible RAM: with roughly the same programs open, available memory was 734 MB before and 715 MB after. A complete run starting from a clean Windows has not happened yet, and the hour and a half quoted in the guide is an estimate.

Continuous monitoring is written but switched off. The scripts generate the Prometheus, Loki and Grafana configuration and install the agents; the machine meant to host them has not been chosen. Netdata was the first candidate and was dropped on Windows because its free plan locks the local dashboard.

There are 71 automated tests in four Python files, run before every commit. They cover first installation, workstation setup and anonymisation. The remaining PowerShell scripts are checked by hand, secret redaction included; a Pester suite for it has been considered but never decided on.
