# analog-to-digital-VHS-converter

Documented chain for digitising VHS tapes into a preservation master.

- **Repository**: [alesop95/analog-to-digital-VHS-converter](https://github.com/alesop95/analog-to-digital-VHS-converter)
- **Technologies**: OBS Studio, StarTech SVID2USB232, Topaz Video AI (previsto)
- **Period**: 06/2026, paused

Operating documentation for the chain that digitizes VHS tapes into a preservation master; the repository contains no application. The chain is a Daewoo ST220 PAL VCR, a SCART-to-composite adapter and a StarTech SVID2USB232 capture card (EM28xx chipset), with capture in OBS Studio. The master is AVI with intra-frame MJPEG video at 720x576 and uncompressed 48 kHz PCM audio, and it keeps both interlaced fields (50 per second) instead of deinterlacing at capture time, because consumer dongles tend to drop one of them irrecoverably. MJPEG is chosen because it tolerates analog noise better than inter-frame codecs.

Status: hardware chain, driver and OBS configuration verified with a test capture. Still missing are the first master capture with the final settings, the upscaling step with Topaz Video AI and the delivery workflow (formats, pricing).
