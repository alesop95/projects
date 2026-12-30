# rodrainaudio-reverse-eng

Hardware reverse-engineering report on a headphone amplifier with a USB DAC.

- **Repository**: [alesop95/rodrainaudio-reverse-eng](https://github.com/alesop95/rodrainaudio-reverse-eng)
- **Technologies**: LaTeX, hardware analysis of an ES9023 DAC
- **Period**: 12/2025 - 06/2026, paused

A study of a cheap headphone amplifier sold under the "Rod Rain audio" name, into which someone has fitted a USB DAC board. There is no schematic and no documentation from the seller: the signal path is reconstructed from photographs of the inside, datasheets, measurements published by others and the way the device behaves under Windows 11. The outcome is a 20-page LaTeX report. No electrical measurement has been taken on the device yet, and that limit decides what the report is entitled to claim.

## From the USB port to the headphones

```mermaid
flowchart TD
    U["USB-B"] --> R["USB-to-I2S receiver, SA9023 class (to be confirmed)"]
    Q["12 MHz oscillator"] --> R
    R -->|"I2S"| D["ES9023 DAC, 2 Vrms"]
    D --> F["RC filter"]
    F --> V["Potentiometer"]
    V --> A["Discrete headphone stage"]
    A --> C["Two headphone jacks"]
    I["RCA IN"] -.->|"pass-through, hypothesis"| O["RCA OUT"]
    F -.->|"to be verified"| O
```

Three things can be read straight from the photos: the ES9023-DAC marking on the blue board, the 12 MHz stamped on the oscillator, and the toroid's two 12 V, 625 mA secondaries, roughly 15 VA. The receiver's marking is not legible, so SA9023 is simply the chip that usually sits next to an ES9023, and it stays flagged as unconfirmed.

The chassis resembles the Beyerdynamic A1. The factory A1, however, has a single headphone jack and two RCA inputs; this one has two jacks, one input and one output, and its transformer is small for that class of amplifier. The report treats it as a device inspired by the A1 and uses the original's figures as a family reference.

## The mistake that flipped the answer

An earlier draft gave the headphone stage an output impedance of about 1 ohm and, on that basis, recommended low-impedance planar headphones. Independent measurements of the A1 show about 100 ohms. If this device inherited that resistance the advice turns upside down, because amplifier and headphone form a voltage divider.

| Headphone | Level lost at 100 ohms | Power at 100 ohms | Power at 1 ohm |
|---|---|---|---|
| 32 ohms | 12.3 dB | 46 mW | 734 mW |
| 300 ohms | 2.5 dB | 47 mW | 83 mW |
| 600 ohms | 1.3 dB | 31 mW | 42 mW |

These are calculated values for 5 Vrms ahead of the divider. A 32-ohm headphone loses three quarters of the voltage; a 600-ohm one barely notices, and with 31 mW and a sensitivity of 96 dB per milliwatt it still reaches 110 dB. The shape of the curve matters too: the impedance peak at resonance lifts the bass by about 0.9 dB on an HD 600 and by 0.25 dB on a 600-ohm DT 880.

Hence the recommendation of the 600-ohm DT 880. At 100 ohms it is the least coloured of those compared, and at 1 ohm it is still a good choice, so the advice holds even if the hypothesis turns out to be wrong.

The same revision fixed other points. The ES9023 had been described as a USB device, whereas it takes I2S and needs a receiver in front of it; maximum gain goes from 12 to 18 dB; and in the theory section the Nyquist frequency had been tied to a full turn of digital frequency instead of half a turn.

## Two measurements to close it

Every conclusion in the decision log carries a status, documented or to be verified, and each open one comes with the test that settles it. The first is a 1 kHz tone measured at the jack with no load and then across a known resistor: the ratio of the two voltages gives the output impedance. The second concerns the rear sockets. The same tone is sent over USB to see whether it shows up at RCA OUT; then a source goes into RCA IN and the device is switched off. If the signal still gets through, the output is just a pass-through of the input, as on the A1.

The report also contains a SPICE netlist with output impedance, gain and headphone as parameters, ready for comparing the two scenarios, and a proposed selector for listening to a CD player through the headphones. Both are still on paper: the repository holds no simulation results, and the modification has not been fitted.

## Status

On hold since June 2026, waiting for those two measurements, which take a multimeter and a resistor. Since then the repository has only seen maintenance. The PDF is built with TinyTeX from a versioned package list, with scripts for Windows and Linux.
