# sync-dev

Just a simple repo for syncing development personal projects among different SSDs

- **Repository**: [alesop95/sync-dev](https://github.com/alesop95/sync-dev)
- **Technologies**: PowerShell, robocopy, Utilità di pianificazione di Windows
- **Period**: 06/2026 - ongoing

Local backup of development projects on Windows 11 using only native tools, namely robocopy, Task Scheduler and PowerShell, with no third-party software or cloud services. At scheduled times a pop-up asks for confirmation, and the copy starts only if the destination disk is exactly the expected one, by model and optionally serial number, the source is present, the volume reports healthy before and after the copy, and there is room for the new snapshot. Each run creates a dated snapshot, and a retention window in days keeps only the latest complete copy.

The most careful part is failure handling: a time limit on disk queries, because any faulty device can hang Windows; a second pass before discarding a copy with missing files; verified cleanup, which records deletions until they are confirmed; and a distinct exit code for every blocking cause. Machine-specific values, such as the disk serial number, live in a local configuration that is not versioned.
