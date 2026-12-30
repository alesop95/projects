# analog-to-digital-VHS-converter

Documented chain for digitising VHS tapes into a preservation master.

- **Repository**: [alesop95/analog-to-digital-VHS-converter](https://github.com/alesop95/analog-to-digital-VHS-converter)
- **Technologies**: OBS Studio, StarTech SVID2USB232, Topaz Video AI (previsto)
- **Period**: 06/2026, paused

A chain for getting VHS tapes onto files, with the documentation needed to repeat it the same way every time. There is no program in the repository: it holds the hardware choices, the OBS Studio setup, the master format and the faults already met. The chain works, but so far it has produced only a test capture.

## From tape to file

```mermaid
flowchart TD
  V["Daewoo ST220 VCR, PAL"] -- "composite and audio" --> A["Passive SCART to RCA adapter"]
  A --> S["StarTech SVID2USB232, EM28xx chip"]
  S -- "USB: video and audio" --> O["OBS Studio"]
  O -- "monitoring only" --> F["Focusrite Scarlett 2i4"]
  O -. "planned" .-> M["AVI master: MJPEG and PCM"]
  M -. "planned" .-> T["Topaz Video AI"]
  M -. "planned" .-> C["Compressed delivery copy"]
  T -.-> C
```

A PAL frame holds two fields shot twenty milliseconds apart, so a tape carries 50 moments per second rather than 25. Many USB adapters in the ten-euro range capture only one of them, and no software can rebuild the other. That made it the single requirement for the capture card: it had to pass both.

The VCR sets the ceiling on quality. The ST220 mixes luminance and colour before the SCART output, and no cable can separate them again; a better signal would take a machine with an S-Video output.

## The master format

The master is planned at 720x576 and 25 interlaced frames per second, with no deinterlacing: AVI with MJPEG video at about 30 Mbps, 4:2:2 colour and 48 kHz, 16-bit PCM audio. MJPEG is lossy, but it handles each frame on its own. Codecs such as H.264 save space by predicting one frame from others, and tape noise, which never stops changing, is exactly what predicts worst. Two hours take up about 28-30 GB.

The viewing copy is made afterwards, and so is any upscaling with Topaz Video AI. A neural network adds plausible detail that was never on the tape, so its output cannot stand in for the original.

## Drivers and faults

The CD that ships with the card is no use on Windows 11: its drivers don't list that device's identifier, and setup fails without saying so. The manufacturer's site offers two. I installed the BDA one, which is signed; the other, a Twain driver, would mean turning off signature checking at every Windows restart.

When frames go missing, processor load is the first thing to look at. If it is high, the OBS preview gets smaller; if it is low, the trouble is in the tape or the heads, and a cleaning cassette comes first. A signal that stays unstable calls for a time base corrector, which I don't have.

## Status

The test capture, in H.264 and MP4, confirmed the wiring, the driver and the OBS sources. The first master has yet to be recorded, and the main check will be on the fields: OBS rescales the picture if canvas and output differ in height, and vertical rescaling blends them together. There are no automated tests. The procedure is a manual check after each capture: duration, expected weight of about 3.95 MB per second, and sync at the start, middle and end. Work has been on hold since June 2026; the Topaz settings and the format of the final copy are also still to be decided.
