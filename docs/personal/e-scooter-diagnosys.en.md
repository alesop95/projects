# e-scooter-diagnosys

End-user diagnosis of a warranty defect in an electric scooter's batteries.

- **Repository**: [alesop95/e-scooter-diagnosys](https://github.com/alesop95/e-scooter-diagnosys)
- **Technologies**: Python, RapidOCR, openpyxl, SVG charts, HTML to PDF with chrome-headless-shell
- **Period**: 07/2025 - ongoing

An electric scooter with two removable batteries, still under warranty, shows three symptoms at once: the packs discharge unevenly, the app intermittently loses its reading of one of them, and charge drops while the vehicle is parked. The first hypothesis was a faulty pack. This project gathers the data to work out whether the fault lies in a pack or in the vehicle, using what an ordinary user has to hand: the manufacturer's app, the dashboard and a phone.

## The observations

There are five observation windows between July 2025 and November 2026. They do not cover sixteen months without a break: two fall in summer 2025, three between late July and November 2026, with only a few scattered readings in between. The first holds 81 trips over 467 km, the last 213 reading sessions.

The reasoning follows each pack's serial number rather than the app's A and B labels, because the same pack has moved between bays. In August 2026 the suspect pack was replaced with one from the service centre that had never been fitted to this vehicle. It is the most useful test in the whole project: a fault in the pack would have left with it.

```mermaid
flowchart TD
    S["Three symptoms: imbalance, lost readings, drops at rest"] --> Q{"Pack or vehicle?"}
    Q --> C["Riding consumption and range"]
    Q --> X["Suspect pack replaced"]
    Q --> F["Stops with a still odometer"]
    C --> C1["Stable: no sign of cell degradation"]
    X --> X1["Symptoms continue with the new pack"]
    F --> F1["Both packs lose charge together"]
    C1 --> V["Hypothesis: cause in the vehicle"]
    X1 --> V
    F1 --> V
    V -.-> D["Confirmation with the official tool, planned"]
```

The numerical results, with their limits, will be published once the case is closed.

## From screenshots to documents

```mermaid
flowchart TD
    A["App screenshots"] --> B["Catalogue with hash and timestamp"]
    B --> C["Local OCR, RapidOCR"]
    C --> D{"Plausible value?"}
    D -->|"yes"| E["Draft readings"]
    D -->|"no"| F["Crop to check by eye"]
    F --> E
    E --> G["Verified transcription"]
    G --> H["Statistics and charts"]
    G --> I["Spreadsheet"]
    H --> J["PDF documents"]
    H -.-> K["Web page, planned"]
```

All the screenshots share one resolution and the app puts each figure in the same band, so the reader looks for the label and takes the value on its line. If the text detector misses an isolated digit, that box goes straight to the recogniser. Tested on the fourth window against the manual transcription, it read 834 values out of 885 identically; 20 differed, nearly all of them flagged as doubtful, and 31 were not read. In the fifth window's batch of 988 images, about fifty fields needed a second look.

The six statistical tests sit in an Excel sheet as native formulas, written with openpyxl, so whoever receives it can redo the sums cell by cell. The documents for the workshop say the same things without jargon. One command regenerates everything from the data and ends with eight checks, including the hashes of the original files. Another check came from a mistake: a summary version had shrunk to five pages and lost evidence and requests, although no single file was wrong on its own.

## Status

The case is open. That the cause lies in the vehicle remains a hypothesis until the official diagnostic tool verifies it, and which component is responsible has not been established. The method and the code are public; screenshots, readings and documents stay out of the repository.
