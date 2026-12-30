# sony-xperia-1-III-customization

Runbooks and scripts for a Sony Xperia 1 III running LineageOS.

- **Repository**: [alesop95/sony-xperia-1-III-customization](https://github.com/alesop95/sony-xperia-1-III-customization)
- **Technologies**: LineageOS 22.2, Android, ADB e fastboot, PowerShell, Python (NumPy)
- **Period**: 2025, paused

Procedures and small tools for modifying a Sony Xperia 1 III that already runs LineageOS 22.2, which is Android 15, with an unlocked bootloader. The starting point is 201 pages of Word notes, which a script converts into 43 Markdown files across four areas: software, audio, photo and video, emulated games. It is mostly preparation: the custom recovery, the full backup and root access are written out step by step but haven't been carried out.

## A way back before going forward

The phone holds two copies of its system partitions, A and B, and uses one at a time. The procedure builds on that: the working copy stays untouched, the TWRP recovery goes on the other one, and if something doesn't boot, a single `fastboot` command returns to the good copy.

```mermaid
flowchart TD
  L["LineageOS on the active slot"] --> P["Read-only preflight"]
  P --> G{"Bootloader and slot known?"}
  G -->|"no"| S["Stop"]
  G -.->|"planned"| I["Boot images from the ROM"]
  I -.-> T["TWRP on the passive slot"]
  T -.-> Q{"Does TWRP boot?"}
  Q -.->|"no"| R["Back to the good slot"]
  Q -.->|"yes"| N["Full backup"]
  N -.-> M["Root with Magisk"]
```

The preflight comes in PowerShell and shell versions. It queries the phone through `adb` and `fastboot`, reports whether the bootloader is unlocked and which slot is active, saves the full list of variables and writes nothing to the device. Commands that do write are kept out of the scripts and typed by hand.

The notes suggested saving the boot partition with `fastboot dump`. The runbook rejects that, because `fastboot` doesn't read partitions reliably, and takes the images from the ROM of the same version. Rereading it in December 2026 turned up a contradiction: if root doesn't activate, the fallback writes the patched image to both slots, and at that point there is no good one left. It has to be fixed before anyone uses it.

## The camera

This is the part that was really tried, in 2025. With a Google Camera port the front camera didn't work properly and there was no switching between the three lenses, even after several XML configurations. That route is kept as an archive. The current runbook uses Sony's own apps, with a script that installs eight packages in dependency order and summarises the results. Whether they all work on LineageOS is still to be checked.

## Is a 24-bit, 96 kHz file really that?

An audio file's header can claim any format. `spectral-audit.py` looks at the samples instead: it takes two minutes from the middle of the track, estimates the average spectrum with Welch's method and finds the frequency below which 99.9% of the energy sits. A 96 kHz file that stops around 22 kHz probably comes from a resampled CD. An OR across all samples shows whether the last eight bits of a 24-bit file are always zero, meaning the depth is inflated. A second script does the rougher check, comparing size and duration with what the format should produce.

The 99.9% threshold has a limit that the documentation only partly covers. Music carries little energy at the top: in a calculation on a model spectrum falling 9 dB per octave above 1 kHz, with real content up to 48 kHz, the value lands at about 17 kHz and the script would flag a fake. So the verdict is a suspicion to check against the spectrogram, which the script draws. Neither tool has been tested on real tracks yet.

## What is missing

The project is on hold. Still open are the choice of external audio converter and headphones, and with it the audio runbook, the fix to the root fallback, and running any of this on the phone. For 3DS games there is a procedure and a ready configuration; for Switch, only notes. The scripts have no automated tests.
