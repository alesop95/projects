# e-scooter-diagnosys

End-user diagnosis of a warranty defect in an e-scooter's batteries.

- **Repository**: [alesop95/e-scooter-diagnosys](https://github.com/alesop95/e-scooter-diagnosys)
- **Technologies**: Python, RapidOCR, SVG charts, HTML to PDF with chrome-headless-shell
- **Period**: 07/2025 - ongoing

An end-user diagnosis of a warranty defect affecting the two removable batteries of an electric scooter, carried out with only the tools a user has: the manufacturer's app, the dashboard and a phone. About sixteen months of observations, split into five recording windows between July 2025 and November 2026, become comparable data series, reasoned on each pack's serial number rather than on the app's label. The fourth window works as a natural experiment: the suspect pack is replaced with one from the service centre, and the symptoms that remain point to the vehicle, not the packs, as the main fault.

The repetitive work is automated in Python: a reader for the app's screenshots with local OCR, which on the fourth window matches the manual transcription for 94 percent of 885 values and flags as uncertain almost all of those it gets wrong, a catalogue of photos and videos with hash and capture time, and a command that regenerates charts, tables and documents from the data with eight consistency checks. The repository publishes the method and the code; photos, submitted documents and personal data stay out of git, and an automatic check blocks any commit containing identifying data. The case is open and the project is being updated.
