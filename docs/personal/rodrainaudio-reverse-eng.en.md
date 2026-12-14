# rodrainaudio-reverse-eng

Hardware reverse-engineering report on a headphone amplifier with a USB DAC.

- **Repository**: [alesop95/rodrainaudio-reverse-eng](https://github.com/alesop95/rodrainaudio-reverse-eng)
- **Technologies**: LaTeX, hardware analysis of an ES9023 DAC
- **Period**: 12/2025 - 06/2026, paused

A LaTeX technical report on the hardware reverse engineering of a cheap "Rod Rain audio" headphone amplifier, a rebrand with an embedded USB DAC module. The chassis appears to be modelled on the Beyerdynamic A1 headphone amplifier, still to be verified, while the DAC path combines a USB-to-I2S receiver of the SA9023 class (part number to be confirmed) with an ESS ES9023 DAC chip, reconstructed from datasheets, visual inspection of the board and behavior observed under Windows 11.

The document separates what is observed or documented from what remains a hypothesis, and one section corrects four wrong assumptions from an earlier draft, among them treating the ES9023 as a USB device instead of an I2S-input DAC fed by a separate USB receiver, and a wrong estimate of the amplifier's output impedance and gain (the corrected value, about 100 ohms, is a hypothesis drawn from third-party measurements of the A1, not yet measured on the device). It ends with measurement procedures for the questions still open and a parametric SPICE model.
