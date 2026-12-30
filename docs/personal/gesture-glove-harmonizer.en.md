# gesture_glove_harmonizer

Web app that harmonises a MIDI keyboard by following hand movement.

- **Repository**: [alesop95/gesture_glove_harmonizer](https://github.com/alesop95/gesture_glove_harmonizer)
- **Technologies**: JavaScript, Web Audio API, Web MIDI API, Web Bluetooth, Vue.js, Three.js, MATLAB
- **Period**: 03/2019 - 08/2019, completed

You play a note on a MIDI keyboard with one hand and tilt the other to choose which notes get added to it. That hand wears a BBC micro:bit, a small board with an accelerometer that talks to the browser over Bluetooth; the web page makes the sound. It is group work from 2019 for the course Advanced Coding Tools and Methodologies at Politecnico di Milano, academic year 2018/19, written years before AI coding assistants. The repository is my copy and does not record who wrote which part; the Bluetooth connection builds on code by an outside author, credited in the README.

## From gesture to note

```mermaid
flowchart TD
  B["micro:bit, accelerometer"] -->|"Bluetooth LE"| R["Roll and pitch in degrees"]
  R --> S["25-degree threshold"]
  R --> M["3D hand in Three.js"]
  S --> V["Up to two added voices"]
  T["MIDI keyboard"] --> N["Key pressed"]
  N --> O["One oscillator per partial"]
  V --> O
  A["Samples analysed in MATLAB"] -->|"copied by hand"| P["Timbre tables"]
  P --> O
  O --> U["Envelope, output and spectrum"]
```

The accelerometer's three axes become two angles. Past 25 degrees left or right one voice switches on; past 25 up or down, another. Menus assign each of the four directions an interval, from a minor second to an octave, and a shift of one octave up or down. A key can therefore sound three pitches: the note and two voices. The gesture is read as the key goes down, so moving the hand afterwards does not change what is already playing. Without the glove, the page is still a keyboard synthesiser.

Only the raw accelerometer values are used. The board's buttons would have let the player switch gestures off without powering everything down, but two Bluetooth services at once ran the micro:bit out of memory.

## A timbre is a list of numbers

The sound is additive synthesis: each timbre is a list of relative frequencies and amplitudes, and the Web Audio API creates one oscillator for each partial. The lists come from recorded sounds. A MATLAB script takes one second of the sample, computes its spectrum, drops anything below a threshold and keeps only the highest peak in each window, because two neighbouring peaks would beat against each other. Threshold and window width are set by hand, instrument by instrument, as a compromise between likeness to the real sound and what the browser can play back.

The result ranges from four partials for the electric piano to 48 for the trumpet. As an experiment, the instruments include the voices of two of us. Many timbres get a trace of pink noise, because a plain sum of sines sounds too clean.

The cost lies in the number of oscillators. The code always creates three times as many as there are partials, even with no added voices: a single trumpet note opens 144 of them, two thirds of which are silent. Creating only the ones needed would have been a small change.

## What the code looks like

All the JavaScript sits in one 1,743-line file, with no modules and no automated tests. The four direction menus are the same block pasted four times, and audio, Bluetooth and interface state goes through global variables. Vue keeps sliders, labels and the envelope drawing in step.

## Status

The code has not changed since 31 August 2019. Today the page no longer starts: it loads Vue from the network without naming a version, version 3 has come out since, and the code, written for version 2, stops at its first statement. In a test copy pinned to version 2, on 30 December 2026, the interface comes back, hand included; keyboard and glove have not been tried again. The fix has yet to be made in the repository. The idea that stayed on paper was to do the same with a voice from the microphone, shifting its pitch in real time.
