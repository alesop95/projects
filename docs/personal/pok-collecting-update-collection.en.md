# pok-collecting_update_collection

Price updates for a card collection kept in Excel.

- **Repository**: [alesop95/pok-collecting_update_collection](https://github.com/alesop95/pok-collecting_update_collection)
- **Technologies**: Python, xlwings, openpyxl, SQLite, CardTrader REST API
- **Period**: 05/2026 - 06/2026, paused

A Pokémon card collection catalogued in a 55-sheet Excel file, and a set of Python scripts meant to keep its estimates current using CardTrader prices. The code, 855 lines in seven modules, dates from May 2026. The full pipeline has never been run on the real file.

## A file nobody writes to

The catalogue was there before the scripts and holds formulas, images and links. An earlier version wrote into it with `openpyxl`, which rebuilds the file from scratch, and the formulas and images were gone. The architecture comes from that accident.

```mermaid
flowchart TD
  X["Excel catalogue, read-only"] --> U["update_prices.py"]
  E["Sheet-to-expansion map in JSON"] --> U
  A["CardTrader API v2"] --> U
  K["Cached card lists"] --> U
  U --> D["SQLite history"]
  D --> V["prices_cache.xlsx"]
  U --> F["Formulas to paste"]
  V --> F
```

The script opens the catalogue read-only through Excel itself, using `xlwings`, and writes elsewhere. History lives in SQLite, where each run adds rows and changes none. A second Excel file with the latest price per card is derived from it and rebuilt every time, so a damaged copy can simply be thrown away. The catalogue reads that file through an XLOOKUP formula, pasted by hand once per sheet. The price is a dependency on Windows and an installed copy of Excel.

CardTrader is the only source. According to the project notes, Cardmarket's API has been closed to the public since around 2024.

## Naming the same card twice

The real work is matching two catalogues. The sheets carry my own names, the API uses numeric identifiers, and a script suggests pairs by string similarity: above 80 out of 100 it accepts them, between 60 and 80 it flags them for review, below that it leaves them empty. Card numbers arrive as `026/132` or `26/132`, so they are normalised before comparison. Conditions follow Cardmarket's scale, which has one more step: Good and Played land on the same value and some precision is lost.

Expansion card lists rarely change and stay on disk. Prices are requested on every run, only for cards marked as owned, with a 0.4-second pause between them. The recorded price is the lowest offer with the same condition, language, edition and finish. The median is already in the code, but the main program doesn't use it.

## The bug a test would have caught

The Excel formula and the Python code have to build the same key: sheet, number, condition, language, finish, edition. A comment in the code says so in capitals. In December 2026, reading the two halves side by side showed that they don't match. Python turns "English" into `en` and treats an empty cell as English. The formula only lowercases the text, giving `english` or nothing at all. Leading zeros in the number cause the same mismatch.

On first use, then, the formula would return "n/d" for every card in the catalogue. The simplest fix is to have the formula read a key column produced by Python instead of rebuilding it. That hasn't been done. A test comparing the two keys on a single row would have caught it immediately, and the project has no tests.

## Status

The code has been on hold since May 2026; the catalogue is still updated by hand. The expansion map has four entries. What remains is fixing the key, a first run on a single sheet and then the full one. Cards graded by PSA or Beckett are left out because the API doesn't expose the grade. If the name matches but the number doesn't, the program takes the first card with that name and says nothing: that is the other gap to close before trusting an estimate.
