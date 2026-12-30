# app-cross-training

Flutter mobile app for planning cross-training workouts.

- **Repository**: private, not browsable
- **Technologies**: Flutter, Dart
- **Period**: 06/2026, paused

A Flutter app that builds cross-training programmes by combining weightlifting, gymnastics and locomotion exercises without serving up the same combination twice. The idea and the source material came from a coach: a PowerPoint deck and an Excel workbook with macros. My part was turning them into ten specification documents, three JSON datasets and a Dart scaffold. The project has been on hold since July 2026 and the app has never been compiled, because Flutter was not installed on the machine I wrote it on.

## From an Excel sheet to a Dart class

The workbook had been made for something else entirely, drawing pairings of singers, but the mechanism was the right one. Each candidate carries an eligibility flag, valid combinations get an index from 1 to N, and on every round `RANDBETWEEN` picks from a range that shrinks by one while the drawn index leaves the pile. It is a Fisher-Yates variant written in spreadsheet formulas.

`CombinationGenerator` gets the same result with a shuffled deck and a cursor: shuffle once, deal in order, reshuffle only when the cards run out. There are three decks, one per size, because the cycle alternates days with one, two and three exercises: the first for technique and strength, the second for pairs done in rounds, the third for long circuits. The random seed can be passed in, so a programme can be regenerated exactly and the tests always give the same answer.

```mermaid
flowchart TD
  C["Catalogue: 40 exercises"] -.->|"planned"| F["Filter: equipment, level, families"]
  D["Sample data: 10 exercises"] --> F
  F --> S["Sampling, max 200 per deck"]
  S --> M1["Deck of 1"]
  S --> M2["Deck of 2"]
  S --> M3["Deck of 3"]
  M1 --> G["Day 1, 2, 3, 1, 2, 3..."]
  M2 --> G
  M3 --> G
  G --> R["Cycle of combinations"]
  W["5-step wizard"] -.->|"planned"| F
  R -.->|"planned"| P["Programme screen"]
```

Order matters: in the specifications, lift-gymnastics-run and gymnastics-lift-run are two different workouts. With 40 exercises there are 59,280 ordered triples, and generating them all to use a few dozen made no sense. The code draws at most 200 distinct ones per deck, enough for a 600-day cycle. The weak spot is the single-exercise deck: 40 exercises are used up by day 120, so over a six-month season the technique day does repeat.

## The data model

Every exercise has a stable code (`P1`-`P18`, `G1`-`G18`, `L1`-`L4`) that acts as the key everywhere: in combinations, in the athlete's one-rep maxes, in the video links. The catalogue, the training formats and the reps-to-percentage table are versioned JSON files kept apart from the logic. In the specifications, the load for a block is worked out from the athlete's max and the percentage the table assigns to the rep count, for instance 85% for four or five reps.

```mermaid
erDiagram
  CYCLE_PROGRAMME ||..|{ WORKOUT : "planned"
  WORKOUT ||..|{ BLOCK : "planned"
  BLOCK ||..|| COMBINATION : "planned"
  COMBINATION }o--|{ EXERCISE : "1 to 3, ordered"
  BLOCK }o..|| FORMAT : "planned"
  ATHLETE ||..|| ONE_REP_MAXES : "planned"
  ONE_REP_MAXES }o..o{ EXERCISE : "planned, by code"
  EXERCISE {
    string code
    string group
    string level
    list equipment
  }
```

Solid lines are what exists in Dart. The other entities are specified in the documents, while the screens currently show demo data written into the code.

## What a second reading shows

Checking the code against the full catalogue turns up three defects that the sample data hides. The filter requires every piece of equipment listed for an exercise, but in the catalogue that list holds alternatives: a deadlift can be done with a barbell, dumbbells or kettlebells. With a barbell alone, only one of the twelve weightlifting exercises that allow it gets through. The wizard writes "Bilanciere" where the catalogue has "bilanciere", so the comparison would fail anyway. And the catalogue has no level field, which the filter relies on.

The split between domain and interface has a hole too. The generator was meant to be pure Dart, yet it imports the enum of exercise families, which holds the badge colours and drags in the widgets library. The colour belongs in the theme.

There are four tests, covering the day pattern, reproducibility with the same seed, combination size and the level filter. The missing one is the property the whole project rests on, no repeats until the deck is exhausted, which the specification listed among the minimum tests.

## Status

There are about 3,400 lines of Dart in 36 files: ten screens, a Tabata timer with eight rounds of twenty seconds on and ten off, and five visual directions that can be switched inside the app because colours, fonts and shapes live in tokens and the screens read nothing else. Getting to a usable prototype takes, in this order, a first build with the tests, the catalogue loaded from JSON with the filter fixed, and the wizard wired to the generator. The Zone diet module is still only a specification, because the food table is missing.
