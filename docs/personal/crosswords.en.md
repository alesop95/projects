# crosswords

Browser-only builder for Italian-style crosswords, with no server.

- **Repository**: [alesop95/crosswords](https://github.com/alesop95/crosswords)
- **Technologies**: TypeScript, Vite, Web Worker
- **Period**: 07/2026, completed

A tool for building Italian-style crosswords that runs entirely in the browser: draw the grid, have it filled, write the clues, print the puzzle and its solution. It is live at [alesop95.github.io/crosswords](https://alesop95.github.io/crosswords/), has no server and sends nothing you type anywhere. I built it between 4 and 14 July 2026, and version 1 is closed.

## Filling a grid is a constraint problem

Each run of white squares is a variable, its possible values are the dictionary words of that length, and every crossing requires two words to share a letter. Letters typed by hand are fixed. A 13x13 test grid has 60 words to find, all different, in a dictionary of 349,027 entries.

The representation decides the speed. For every length, position and letter there is a bit mask saying which words have that letter there. "Four-letter words with S in third place" becomes an AND between masks, 32 words per operation.

```mermaid
flowchart TD
  G["Grid with fixed letters"] --> P["One variable per word"]
  D["Dictionary as bit masks"] --> P
  P --> A["Arc consistency"]
  A -->|"empty domain"| X["No solution"]
  A --> V["Word with fewest candidates"]
  V -->|"all assigned"| R["Full grid"]
  V --> C["Candidate leaving most options"]
  C --> F["Propagation along crossings"]
  F -->|"consistent"| V
  F -->|"empty domain"| B["Undo and try the next"]
  B --> C
  B -->|"too many undos"| N["Restart with another seed"]
  N --> P
```

The search always starts from the word with the fewest candidates, where a mistake shows up soonest. Among those candidates it prefers the one that leaves its crossings the most options, with a small bonus for common words and a pinch of randomness. After each choice the restriction spreads: the letters still possible in one word cut the candidates of the words crossing it, which cut the next ones, until nothing changes.

```ts
for (let c = 0; c < 26; c++) {
  const letterBits = index.byPosLetter[arc.pos][c].clone().andInPlace(variable.domain);
  if (!letterBits.isEmpty()) mask.orInPlace(otherIndex.byPosLetter[arc.otherPos][c]);
}
```

That last step is expensive. I added it when checking direct crossings alone could not cope with a test grid that had five full columns side by side. I measured it again on 30 December 2026 on the 13x13 grid, with ten different seeds and forty seconds each. With full propagation it finishes nine times out of ten, in 435 search steps at most; without it, six times out of ten and never in fewer than 55,000 steps. Above 4,000 candidates the step is skipped, because a word that free accepts almost any letter and the calculation would rule nothing out.

When a search gets stuck, starting over pays off: the first attempt gives up after 250 undos and later ones double the limit. When time runs out, the best fill found so far is kept.

## Choices

I considered `ingrid_core`, a Rust engine that compiles to WebAssembly. Italian grids have many black squares, hence shorter words and smaller problems, and I needed the possible-letters calculation in TypeScript anyway: while you draw, a square turns red if no letter fits and orange if two or fewer remain. The engine sits behind a message protocol, so replacing it would leave the interface untouched.

It runs in a Web Worker, but the search is synchronous and cannot listen for a stop message. The stop button therefore kills the worker and starts a new one, and the partial fill is lost.

There is no framework: the hard part of the interface is an SVG grid with a cursor and keyboard handling, which has to be written by hand either way. There is one format, ipuz, for both files and autosave.

## The dictionary took more work than expected

I found no scored Italian word list made for crosswords, so a script generates one from Morph-it!, for inflected forms, and the itWaC frequencies. Trying it out, CONSIDERASSER turned up: Morph-it! includes poetic truncations of verbs, and the frequency of the base verb pushed them to the top. Dropping verb forms that end in a consonant removed about 46,000 entries. FACENDOGLIELA ("doing it for her") inherited the full score of the verb "to do" and now pays a penalty for its attached pronouns.

Another bug only showed in the browser. The development server delivers the `.gz` file already decompressed, GitHub Pages does not; the program now looks at the first two bytes and decides.

## Tests and limits

68 tests in eight files run before every release, and one of them requires the 13x13 grid to fill within five seconds for at least four seeds out of five. The interface has no automated tests.

The solver can tell "I did not find one" from "none exists", but it reports it badly: if the proof of impossibility comes after at least one word has been placed, the message talks about a partial fill. I found that on a 2x2 grid. American-style grids and the `.puz` format are still ideas. The repository also holds a study of the Italian rules on copyright and fees for people who sell puzzles to magazines, with the uncertain points marked. It is research, not advice.
