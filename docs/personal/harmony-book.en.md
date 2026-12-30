# harmony-book

Typesetting and build toolchain for a harmony book.

- **Repository**: [alesop95/harmony-book](https://github.com/alesop95/harmony-book)
- **Technologies**: LuaLaTeX (memoir), LilyPond, biblatex and biber, TinyTeX, Python, SQLite FTS5, Ollama
- **Period**: 06/2026 - ongoing

A book on harmony in progress, and the tools built to write it. The repository is public and holds the typesetting, the build, the research method and a few music theory programs. The manuscript is absent because the book is meant to be sold: chapters, scores, bibliography and reading notes live in folders that git ignores, and anyone cloning the repository compiles a sample document in place of the book.

## From source to PDF

```mermaid
flowchart TD
    M["Chapters, .lytex"] --> K["Check on includes and citations"]
    B["Bibliography, .bib"] --> K
    M --> LB["lilypond-book"]
    S["Scores, .ly"] --> LB
    LB --> L["LuaLaTeX, memoir class"]
    B --> BB["biber"]
    L --> BB
    L --> I["Index and glossary"]
    BB --> P["PDF"]
    I --> P
```

The first plan was broader: Quarto and Pandoc, to get PDF, EPUB and web from one source, with Docker and a build on GitHub. It was postponed because it put a layer between text and page at a time when the page was what needed controlling. LuaLaTeX beat pdfLaTeX on OpenType fonts and microtypography; LilyPond beat MusiXTeX on the quality of the scores and on how easy they are to write. The sources can still be reused if a web edition is ever needed.

The TeX environment is TinyTeX, installed from a package list. There are scripts for Windows and for Linux, but the build has only been tested on Windows. Before compiling, a check follows the includes and reports citations with no entry, duplicate keys and chapters that were written but never added to the book.

## Programs that changed the text

Two scripts compute claims made in the book, and both changed what the book says.

The first counts the tritones contained in scales. The starting idea was that the pair of tritones in a melodic minor scale was enough to identify it. The count says otherwise: C and F sharp melodic minor contain the same pair, F-B and E flat-A. The reason takes one line. A tritone splits the octave in half, so moved by a tritone it lands on itself, and no method based on tritones alone can ever tell a scale from the one six semitones away. Harmonic minor scales fare worse, with four scales to each pair.

The second starts from a major key, turns its seventh chords into dominants by altering a single note, and reads off the resulting scale. Its first version required every dominant to have a perfect fifth, as textbooks do. The book argues that what makes a dominant is the tritone between third and seventh. Under that definition the seventh degree becomes a dominant with one alteration as well, and the Neapolitan minor scale comes out, a topic that until then had been shelved for lack of sources. Hence the rule: the code uses the book's definitions, and an odd result is treated first as a bug and only then as a discovery.

## What it means to have read a source

A paraphrase of a scholar, found in someone else's article, had ended up in the notes as if the words were his own. That mistake produced four levels: read in full, read in part, checked for bibliographic data only, merely mentioned. Only the first two allow the content to be quoted; the last does not even earn a bibliography entry.

```mermaid
flowchart TD
    C["Books, many of them scans"] --> T{"Does the PDF hold text?"}
    T -->|"yes"| E["Text extraction"]
    T -->|"no"| V["Reading only the relevant pages"]
    T -->|"no"| O["OCR"]
    E --> N["SQLite FTS5 index"]
    O --> N
    N --> G["Local model on a GPU"]
    G --> A["Automatic card, unreviewed"]
    A --> R["Check against the original page"]
    V --> F["Source with a verification level"]
    R --> F
```

To find a topic in the first 29 books, text extraction with `pdftotext` was nearly always enough; for six of them the pages had to be looked at. When the task became reading the whole corpus, a local language model came in. It does not supply its own quotations: it returns the number of a fragment and the program copies the original text from there, so an invented quotation cannot get through. The interpretation can still be wrong, and has been, which is why automatic cards start out as unreviewed.

The model runs on a shared GPU machine where the texts must leave no trace. Keeping them in an in-memory folder looked sufficient until swap was taken into account, since swap writes memory to disk. The service now starts only if swap and sleep are ruled out for its process, and the kernel, through Landlock, denies it any write to disk.

## Status

Work in October and November 2026 was almost entirely reading. The agreed sequence is to finish the corpus, settle the table of contents, then resume writing one piece at a time. The last checkpoint is dated 12 November, with one source still open; since then the repository has only seen maintenance. How far the text has got cannot be seen from here, by design.
