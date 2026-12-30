# frontend-evolution-drum-machine

Course on the evolution of the frontend: the same drum machine written sixteen times, from a single script to the platform of 2026.

- **Repository**: [alesop95/frontend-evolution-drum-machine](https://github.com/alesop95/frontend-evolution-drum-machine)
- **Technologies**: JavaScript, TypeScript, React, Next.js, Svelte, Web Audio API, Webpack, Vite, Node.js, SQLite
- **Period**: 12/2026, completed

A sixteen-key drum machine, written sixteen times: from a single browser script to an application with a server and a database. It keeps the look of the first version throughout, so the code is the only thing that changes. Around it is a course in Italian with 27 modules and 26 labs, which asks of every step what limit it removed and what cost it brought.

The idea comes from the course Advanced Coding Tools and Methodologies at Politecnico di Milano, academic year 2018/19, the same one as the [glove that harmonises a keyboard](gesture-glove-harmonizer.md): the drum machine of that time, in plain HTML, CSS and JavaScript, predates AI coding assistants by years. Step 0 follows that course's document. The rest is recent: steps 1 to 8 also use React and Next.js versions released later, while steps 9 and 10 and the five bridge machines date from December 2026.

## What each step brought

The table takes six of the sixteen machines. Weight is the compressed JavaScript that reaches the browser.

| Machine | Limit removed | Cost introduced | Weight |
|---|---|---|---:|
| Step 0, single script | none, the starting point | global state, view updated by hand | 5.7 kB |
| Step 4, ES modules | dependencies no tool could analyse | a configuration to maintain | 2.7 kB |
| Step 5, React in the browser | view updated by hand | a library to download first | 49.0 kB |
| Step 7, static Next.js | empty page until the script arrives | content to regenerate | 90.1 kB |
| Step 10, client and server | rhythms locked in one browser | conflicts, network, security | 109.3 kB |
| Bridge E, no build | the toolchain | view by hand again | 9.0 kB |

I measured the weights again because the starting material gave about 150 KB for the React step and 80 for the Next.js one: it was comparing an uncompressed figure with a nearly compressed one. In the same unit, the ratio flips. Step 4's 2.7 needs care too, since that step is minified and step 0 is not.

## The flaw no framework touched

From step 0 to step 8 the hits are fired by `setInterval`, which waits its turn on the page. In a Chrome test with the page busy at intervals, the delay after 80 ticks was 1,252 milliseconds. Step 0 also had an arithmetic mistake: it treated each step as a whole beat and played four times slower than the tempo on display.

Step 9 separates "what plays" from "when".

```mermaid
flowchart TD
  U["React interface"] -->|"action"| R["Pure reducer"]
  R -->|"song"| M["Audio engine"]
  T["Timer every 25 ms"] --> M
  M --> P["Pure scheduler"]
  C["Audio clock"] --> P
  P -->|"hits for the next 120 ms"| S["Web Audio synthesis"]
  M -->|"step being heard"| U
```

An imprecise timer wakes every 25 milliseconds and schedules the hits of the next 120 on the audio clock, which plays them on time even when the page is busy. A wider window would survive longer blocks, but a step switched off at the last moment would still sound. The scheduler is a function that receives time as a number, so it can be tested with no browser and no waiting. React stays outside the engine and only listens to it.

## Two people on the same rhythm

Step 10 adds a Node.js server with SQLite. A single schema checks the data received by the server, by the client and from browser storage. Every save states which version it started from, and the comparison sits in the same command that writes:

```sql
UPDATE ritmi SET nome = ?, brano = ?, versione = versione + 1, aggiornato = ?
WHERE id = ? AND versione = ? RETURNING *
```

Reading first and writing afterwards would have left a moment for another write to slip in. If the version is out of date the server refuses, and the client keeps the work and offers to load the other version. There are no user accounts, so the server listens on the local machine only.

## How I know it works

The original steps keep their flaws, which are study material; four of them have a repaired copy alongside. A checker compares every code excerpt quoted in the modules with the file it comes from, and every lab must fail without its solution and pass with it. GitHub Actions repeats all this on Linux at each push, where a forgotten file or a wrong capital letter shows up.

I also tested step 9's tests. With 33 of them green I broke the code in 18 ways: they caught 9. With twelve more tests, they caught 15. Today there are 50, plus 108 in step 10.

The course is complete and runs locally; there is no online version. In the browser I have checked it only in Chromium: Firefox, Safari and a real phone are still to do.
