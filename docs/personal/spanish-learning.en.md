# spanish-learning

Spanish tutoring built on Claude Code and a local knowledge base.

- **Repository**: [alesop95/spanish-learning](https://github.com/alesop95/spanish-learning)
- **Technologies**: Claude Code, Python, local knowledge base; planned: Anki
- **Period**: 07/2026, paused

A Spanish tutor with exactly one student: me. There is no app, just three Claude Code agents, three commands, two Python scripts and a catalogue of sources. I put it together on 6 and 7 July 2026, and it has been parked at the first of eleven planned units ever since.

## Three agents with three different jobs

A language model already knows Spanish, which is precisely why it can explain anything without saying where it got it. Here the tutor is not allowed to teach from memory. It asks `kb-retriever` for extracts; that agent has read-only tools and must say so when the books do not cover the question. The tutor then builds the lesson on those extracts and cites the entry in `SOURCES.md` they come from. At the end of a unit it hands over to `examiner`, which asks for something to be produced, never multiple choice, and waits for the answer before explaining anything.

`examiner` also tells two kinds of mistake apart. Someone who cannot recall a word needs to review it; someone who recalls it and uses it at the wrong moment needs more practice, and another flashcard will not help. A unit cannot be marked complete without this check.

```mermaid
flowchart TD
  S["Student"] -->|"/learn"| T["Tutor agent"]
  T --> K["kb-retriever agent"]
  T --> E["Examiner agent"]
  T --> F["SOURCES.md catalogue<br/>SESSION-LOG.md"]
  K --> C["Markdown cache with index"]
  L["Books and documents, outside git"] --> D["doc-ingest.py"]
  D --> C
  E -->|"question and feedback"| S
  E -.-> A["Anki, planned"]
```

The three agents and the commands come from a package in my own template for agent-driven projects. What belongs to this project is the source catalogue, the rule that lessons must cite it, the session log with actual durations, and the Anki deck.

## Books are read once

`doc-ingest.py` converts PDFs, documents and spreadsheets to Markdown on the local machine without calling a model, and keeps a SHA-256 fingerprint of each file so unchanged ones are skipped. The agent opens the index first, then only the section it needs. I looked at semantic retrieval over vectors and a graph, `knowledge-mcp`, and put it off: with eleven digital books it meant one more environment to maintain, and the index was enough. One volume was a scan and came back empty; when fewer than 200 characters are extracted, the script falls back to Tesseract OCR in English and Spanish.

The repository is public and the books are copyrighted, so git only holds the catalogue of titles, authors and editions. The compiled deck is left out too: the repository has the script that generates it, with the list of false friends inside.

I wrote that deck because I found none on AnkiWeb for people starting from Italian. It has 18 false friends, such as `burro`, which is a donkey and not butter, and `guardar`, which means to keep and not to look, plus 4 grammar interferences. Not every card is good: `aula` and `presunto` mean nearly the same in both languages, and `squadra` is not a Spanish word at all. They need replacing before the deck is used.

## The first lesson

Greetings and introductions, in a 10-15 minute session, built on extracts from three books in the collection. The check found three mistakes, all of application: the grammar was right, the phrase was in the wrong place in the conversation. The second pass used a different situation, in the morning and in a formal register, to make sure I was not just repeating the answer I had been given. Once I got through that, the unit was closed.

That is the only evidence that the loop works, and it covers one person and one unit.

## What is missing

Anki was never connected: the MCP server is configured, but the application and its add-on are not installed. Without them the student decides when to review, and spaced repetition exists on paper only. The false-friends unit is prepared but has not been taught.

There is also a fault I found when rereading the project in December 2026. In October I updated `doc-ingest.py` from the template without bringing along the module that handles the cache, and the script has stopped at the first file ever since. The cache built in July is no longer on disk either, so picking this up again means restoring that module and rebuilding it first.
