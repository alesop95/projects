# harmonic-tension-vst3

VST3 plugin that turns the harmonic tension of MIDI input into lighting control.

- **Repository**: [alesop95/harmonic-tension-vst3](https://github.com/alesop95/harmonic-tension-vst3)
- **Technologies**: C++, JUCE, VST3
- **Period**: 03/2019 - 08/2019, completed

A VST3 plugin that listens to the MIDI being played on stage, measures how far the harmony is moving and sends the result to the lights. It is written in C++ with JUCE and is a student project, made with a fellow student who co-authored the technical paper. It ran live on 9 and 10 August 2019 at Festivalle, an electronic music festival in the Valley of the Temples in Sicily ([demo video](https://www.youtube.com/watch?v=wB-U9s4ASQo), [paper on the model](https://drive.proton.me/urls/KHMJ76J6RR#cSM_oJpX6Ky4)). It never went beyond a prototype.

## Harmony as distance

A light needs a number, and harmonic tension is usually described in words. Elaine Chew's Spiral Array Model makes it measurable: it lays note names along a helix in order of fifths, a quarter turn per step, and in that space things that sound related sit close together. Chords and keys are weighted averages of the points they are made of and fall inside the helix. The notes being played have a centre of gravity of their own, the centre of effect.

At start-up the plugin builds 35 note names, from F double flat to B double sharp, and from those 25 major and 25 minor keys. It then takes three measurements: cloud diameter, the largest distance between the notes of a chord; how far the centre of effect moves from one group of notes to the next; and the distance between the centre of effect and the key of the piece, known as tensile strain.

## From note to dimmer

```mermaid
flowchart TD
  D["MIDI tracks in the DAW"] --> V["VST3 plugin"]
  V --> N["Note name: nearest enharmonic"]
  N --> G["Onset groups, 50 ms threshold"]
  G --> C["Centre of effect, moving average"]
  C --> N
  C --> T["Movement and diameter"]
  C --> K["Key and tensile strain"]
  K --> E["Plugin window"]
  T --> X["Control Change, channel 8"]
  X --> P["loopMIDI virtual port"]
  P --> M["MadMapper"]
  M --> L["LEDs on stage"]
```

MIDI raises a problem straight away: key 66 is either F sharp or G flat, and on the helix those are two distant points. The plugin picks the name closest to the current centre of effect, so what has already been played decides how the new note is read, with no need to know the key first.

The centre of effect is updated every two onset groups with an exponential average: 4% comes from the new notes, the rest from history. The value sent to the lights combines diameter and movement, smoothed a second time against the previous value, while tensile strain is only shown in the plugin window:

```cpp
valueToSend = int(zeta*(100.0 + 6*cloudDiameter + 150*harmTension)
            + (1-zeta)*(100.0 + 6*cloudDiameter_prev + 150*harmTension_prev));
if (valueToSend > 127)
    valueToSend = 127;
```

The baseline is 100 out of 127, so the light never goes dark and harmony moves it within the top of the range. The plugin speaks MIDI instead of a lighting protocol, which leaves the LED mapping in MadMapper, which is built for that job. The virtual ports are there to get out of the DAW.

## What did not work

Automatic key detection. In the original model each note is weighted by its duration on a clock that ticks evenly, while the plugin wakes up on every Note On: it counts onsets and ignores durations and silences. For note names the error does not show. For keys it does, because they sit on an inner helix and are therefore closer to one another. In the paper's screenshot, taken on Beethoven's Sonata Op. 31 No. 3 in E flat major, the plugin's estimate is F minor. It converges only after a long time, so the decision was to have the user set the key by hand from a menu. The automatic estimate stays on screen as a hint.

Reading the code again today shows other limits. It opens the MIDI ports inside `processBlock`, on the audio thread and at every block, when they should be opened once during preparation. The diameter is computed before the note that has just arrived is added, and the loop also skips the last one in the list: for a C major triad received in a single block the result is zero instead of 1.79, and the term only kicks in from the fourth note. The light pattern changes mentioned in the paper are commented out in the repository, leaving brightness as the only active control.

## Status

It is about 1,270 lines in four files, and the main class still carries the name JUCE generated for it. There are no automated tests and no JUCE project file, so the plugin cannot be built from the repository alone. The loopMIDI port names are hard-coded, which ties it to Windows and to that setup. The evidence is the stage itself: two nights, a video and no latency measurements.
