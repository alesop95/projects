# pok--competitive-teambuilder

Competitive team generator based on deterministic rules, in TypeScript.

- **Repository**: [alesop95/pok--competitive-teambuilder](https://github.com/alesop95/pok--competitive-teambuilder)
- **Technologies**: Node.js 20, TypeScript, @smogon/calc, Fastify, Vite, Vitest
- **Period**: 06/2026, paused

Given the Pokémon allowed in a season of Pokémon Champions, this program proposes six-member teams for double battles, complete with items, moves, stats and a note on where each team is weak. It doesn't simulate matches: it applies explicit rules and a real damage calculation. It is written in TypeScript, public and MIT-licensed. The code dates from June 2026 and work has been on hold since, apart from the design of a second mode.

## How a team comes together

```mermaid
flowchart TD
  S["Roster and legality in JSON"] --> T["Roles from stats, abilities, moves"]
  D["Showdown data and rules"] --> T
  M["Season threats in YAML"] --> V["Strength score"]
  T --> V
  D --> V
  V --> G["Core by archetype, then fill"]
  G --> B["Full sets and legality check"]
  B --> R["Written rationale"]
  R --> C["Command line"]
  R --> F["Fastify server"]
  R --> W["Browser with Vite"]
```

Roles come from rules anyone can read: a Pokémon with base speed up to 60 and an attacking stat of at least 100, for instance, suits Trick Room teams. The generator takes the strongest Pokémon for each role in the archetype, then fills the remaining slots one at a time, trying not to stack the same weakness on three members.

The first plan was Python. It became TypeScript before any code was written because Pokémon Showdown's data, type chart and damage calculator already ship as npm packages; from Python, every call would have gone through a Node process.

## Five teams with the same Pikachu

The first generator rewarded whoever had the most roles and resistances. The outcome was Pikachu, Raichu, Slowbro and Ariados in all five proposals. The data was right; the selection criterion was wrong.

Every candidate now gets a strength score before it is considered. Average damage against the season's 17 main threats, computed with `@smogon/calc`, makes up 40% of it; the rest weighs defensive coverage, bulk, base stat total and speed. Frail attackers such as Pyroar still ranked too high, which is why bulk and speed joined the formula later. A Pokémon that has already appeared in one proposal loses points in the next.

The weights were picked by hand. Nobody has tuned them against tournament results, so the score ranks the proposals and says nothing about how many matches they would win.

## The same engine with no server

The app needed somewhere free to live. A free server goes to sleep and loses its files on every release, so the engine moved into the browser. The only obstacle was reading the season files from disk. That now goes through a three-method interface, backed by the filesystem in Node and by `fetch` and IndexedDB in the browser.

```ts
export interface DataSource {
  readText(relPath: string): Promise<string>;
  writeText(relPath: string, content: string): Promise<void>;
  list(relDir: string): Promise<string[]>;
}
```

The feasibility test measured three teams in about 650 milliseconds and a 1.9 MB compressed bundle, nearly all of it game data. The interface stayed in plain HTML and TypeScript, because four pages that already worked didn't justify a React rewrite. A GitHub Pages workflow is in place, but on 30 December 2026 the site wasn't live.

## Rules nobody had written down yet

The Showdown community maintains a module for Champions, but as of 30 June 2026 it had none for that season's rule set, M-B, which stayed in force until 2 September. The list of 208 allowed Pokémon, in 283 forms, and the legal items therefore come from Serebii through two scripts and need a human check. Threats come from June usage statistics. Changing season means regenerating the JSON and YAML files; the engine stays as it is.

Units differ too. Champions hands out 66 stat points with at most 32 per stat, while Showdown uses 510 with a cap of 252. A single pair of functions converts both ways, for the damage calculation as well as for importing and exporting teams. Values are rounded to multiples of eight, so a leftover 4 in an imported team becomes 8.

## What is missing

The 40 Vitest tests cover roles, calculation, legality, sets, generation and import; in the last recorded run, on 30 June 2026, they all passed. The automatic release builds the site but doesn't run them.

When a single Pokémon is scored, damage ignores weather, and it never accounts for the reduction on moves that hit two targets. Some recent Mega Evolutions are absent from the upstream data and can't be proposed. A rationale written by a language model is planned and not there: today the text is assembled from rules. The Build mode, where you put a team together by hand and the engine suggests the empty slots, has a design document and not a line of code.
