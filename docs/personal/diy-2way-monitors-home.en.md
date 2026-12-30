# diy-2way-monitors-home

Design of a pair of two-way studio monitors for an untreatable room.

- **Repository**: [alesop95/diy-2way-monitors-home](https://github.com/alesop95/diy-2way-monitors-home)
- **Technologies**: REW, Blender, GNU Octave (MATAA), VituixCAD, FreeCAD, Akabak 3 under Wine, CamillaDSP, Python, Ubuntu Studio
- **Period**: 06/2026 - ongoing

Design of a pair of active two-way studio monitors for a home desk under a sloped ceiling, with a wall close behind the listener, in a room that cannot be acoustically treated. Around the loudspeakers sits the rest of the chain: an Ubuntu Studio machine for design and recording, the digital crossover, the power amplifiers. What exists today is the numerical models, three cabinets in CAD and the control software, tested on files. The loudspeakers have not been built and no acoustic measurement has been taken. Every figure on this page comes from a calculation or from a virtual bench test.

## The room first, then the loudspeaker

A commercial monitor is designed to be neutral in free field and then has to live with whatever room it ends up in. Here there is only one room and it is known, so it enters the design as a constraint. Success is defined at the listening position: within plus or minus 2 dB from 60 Hz to about 20 kHz, on axis and up to ten degrees off it.

```mermaid
flowchart TD
    M["Room measurement, REW (planned)"] -.-> G["Geometric model, Blender (planned)"]
    G -.-> O["Modes and reverberation, Octave (planned)"]
    D["Driver data from datasheets"] --> C["Bass and crossover model"]
    C --> B["Three cabinets in FreeCAD"]
    C --> E["Test in the CamillaDSP engine, on files"]
    O -.-> A["Room and loudspeaker together, Akabak 3 (planned)"]
    B -.-> A
    A -.-> P["Prototype and final measurement (planned)"]
```

That is the order on paper. In practice the loudspeaker branch has moved ahead while the room branch is stuck at the geometric survey, because physical checks have been on hold since 20 November 2026. Loudspeaker placement and room-mode correction therefore still have no data behind them.

## Why active

The starting assumption was a passive crossover, which is easier to build: one cable, no power supply in the cabinet. It lost for a reason that comes from the room. If the final measurement shows a deviation, a processor needs new coefficients while a passive network needs desoldering, and a low-frequency room mode is something a passive network cannot correct at all. The written comparison also states that the two technical sources consulted, Linkwitz and Elliott, openly favour active designs.

```mermaid
flowchart TD
    PC["Ubuntu PC with CamillaDSP"] --> S{"One host at a time"}
    CD["CD or external source"] -.-> PI["Raspberry Pi with CamillaDSP (planned)"]
    PI -.-> S
    S -.-> I["UMC1820 interface (planned)"]
    I -.-> FW["Stereo amplifier for the woofers (planned)"]
    I -.-> FT["Stereo amplifier for the tweeters (planned)"]
    FW -.-> W["Two SB16PFCR25-8 (planned)"]
    FT -.-> T["Two SB26STCN-C000-4 (planned)"]
```

The Raspberry Pi branch comes from a later requirement: the speakers must also play with the computer switched off. A USB interface belongs to one host at a time, so the two paths alternate. Picking the amplifiers on cost reopened a point that had been settled: the chain was meant to be balanced all the way to the amplifiers, and the chosen ones have RCA inputs. How to connect them without picking up hum will be decided by measuring the line.

## Bass from eleven litres

The first cabinet considered was 300 mm deep. Turned thirty degrees towards the listener it took up 375 mm, on a shelf 300 mm deep. The three variants that followed start from the space available. The reference one measures 220 × 190 × 430 mm, in 18 mm MDF, with a gross volume of 11.2 litres.

In that volume the chosen woofer is 4.4 dB below reference level at 60 Hz. A 35 Hz high-pass, which limits cone travel, takes off another decibel. Getting back to -2 dB needs 3.4 dB of equalisation, or 2.2 times the power at that frequency. The correction works on nominal values: varying the woofer parameters by ten percent, and the volume taken up by components between 0.8 and 2.2 litres, moves the 60 Hz result anywhere from -4.5 to +0.2 dB. Until the actual driver is measured, the target cannot be claimed.

Bass-reflex loading was calculated in 108 scenarios. In 72 of them a straight port does not fit such a shallow cabinet, and for now the sealed box remains the reference.

## What the bench proved wrong

The sum of two drivers is computed on complex numbers, and the program rejects a curve without phase. Adding magnitudes alone gives a plausible plot in exactly the case where the two ways cancel out.

Volume control had been tested against a fake engine that echoed back the configuration it had just received. The real one adds default values and applies changes asynchronously, so the program now reads back until request and state match. The abrupt kill was more instructive. If the panel dies, CamillaDSP keeps playing at the previous level; when the panel reopens it therefore forces silence before it even serves the interface. A normal start is muted and at -60 dB, and a clock that comes back after being lost does not bring the volume up with it.

One mistake cost three decisions in a row. A note said Akabak 3 was a 64-bit program, and the Wine environment was designed on that line. The executable is 32-bit: one command would have shown it.

## Tools and status

REW, Blender, Octave with MATAA and FreeCAD run natively. Akabak 3, VACS, VituixCAD and EASE Focus run under Wine, because a virtual machine would add latency to the audio chain and change the hardware ID that the Akabak licence is tied to. Calculations and tests are in Python, with 405 test functions in 42 files; the CamillaDSP engine is exercised at 44.1 and 48 kHz with files in place of audio devices. There are 74 recorded decisions.

Still missing: the room measurement, the drivers, the panel cutting, the calibration. Drivers and amplifiers are candidates, and no purchase has been authorised. Current work is on the studio machine, its backups and the documentation.
