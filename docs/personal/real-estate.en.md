# real-estate

Assessment of a home purchase in Italy, with a live-formula Excel workbook.

- **Repository**: [alesop95/real-estate](https://github.com/alesop95/real-estate)
- **Technologies**: Python, TypeScript, React, Cloudflare Workers, Excel
- **Period**: 08/2026 - ongoing

A local tool for deciding whether to buy a residential property in Italy, to live in, let or hold as an investment. A Python command line keeps the register of properties under evaluation and generates a 21-sheet Excel workbook and a one-page sheet for the negotiation; a LaTeX treatment derives the formulas. Since September 2026 the same model has also been a web application, written and tested locally and not yet online. I designed and wrote all of it.

## One model, written three times

The same taxes, the same mortgage payment and the same yield exist in Python, in Excel formulas and in TypeScript. Most of the verification work goes into stopping the three from giving different numbers.

```mermaid
flowchart TD
  P["parametri.py: rates with source and date"] --> M["Python engine"]
  P --> X["openpyxl generator"]
  X --> W["Excel workbook, live formulas"]
  M --> G["genera-motore.py"]
  P --> G
  G -->|"parameters"| T["TypeScript engine in the browser"]
  G -->|"check cases"| V["Vitest suite"]
  V --> T
  W -->|"values read from Excel"| Y["pytest suite"]
  Y --> M
  R["React interface"] --> T
  R --> K["Hono Worker"]
  K --> D[("D1")]
  A["Cloudflare Access (planned)"] -.-> K
```

The first interface is a spreadsheet because a tool like this exists to be asked questions. With live formulas you change the price or the interest rate and see the effect at once; with results alone, every what-if would mean running Python again. Streamlit would have been just as interactive, at the cost of a process that has to stay up. Pandas and a database were left out: there are a few dozen properties at most, and a CSV can be opened and corrected by hand.

Yields are measured against total cost, not price, because taxes, notary and agency fees do not come back when you sell. In the test case those costs are almost a tenth of the price, so the results look worse than the ones in the listings.

## Mistakes that do not show

openpyxl writes formulas without evaluating them. An unresolved name only surfaces when the file is opened, so a script drives Excel over COM, forces a recalculation and lists the cells in error. The worst mistakes get past that check too.

The first sheet, the dashboard, took its buy-or-rent verdict from a cell addressed by coordinates. Rows had moved, and that cell had become the buyer's final net worth, which is almost always positive: the dashboard said "buy" while the detail sheet concluded the opposite. References between sheets now go through defined names. A wrong name yields `#NAME?`; a wrong coordinate yields a believable number.

The maximum price to offer was wrong as well. It was obtained by dividing by the percentage weight of the ancillary costs, but that percentage rises as the price falls, because the notary and the fixed taxes stay put. In the test case the answer came out almost three times too low. It is now the solution of a first-degree equation, and the cell next to it recomputes the yield at that price and shows the gap, which must be zero.

## Who is right when two engines disagree

The Python engine is the reference, and `genera-motore.py` derives from it what the TypeScript side needs: the tax rates, read by introspection so that each budget law is updated in one file, and 413 check cases. The 211 for the basic engine cover every combination that changes branch in the code, plus limits such as a zero rate or a mortgage equal to the price. The tolerance, one part in a billion, was set before looking at any difference. On its first run the generator stopped on a division by zero in the internal rate of return, reached through a Python function nobody was calling.

Generated cases prove that the two engines agree, not that they are right. Hence a third witness: values read from Excel and pinned in the tests. In December that comparison found errors on both sides. The engine passed part of the condominium fees on to the tenant even for short lets, where there is no long-term tenant. The sheet read the final debt as the minimum of the column, which is false once rates climb so far that the payment no longer covers the interest.

The risk simulation uses a thousand scenarios drawn with a declared seed. Excel's random function changes at every recalculation, and Python and JavaScript do not draw the same numbers, so the draws are an input: frozen in a hidden sheet and stored next to the check cases. The latest comparison with Excel, on 27 December 2026, gave a maximum relative difference of 5.6e-12 over 324 values.

## The web application

The calculation runs in the browser; the Worker stores inputs, never results. There are six areas, from the property to the portfolio, and each organisation sees only its own properties. A data route can only be registered by declaring the role it requires, and its code receives a context that is already authorised. Whoever runs the platform creates organisations and does not read their properties. A save carries the version it started from. If a colleague has written in the meantime the server answers 409, and the interface merges the two versions field by field without saving again on its own.

| Alternative to Cloudflare | Why it was dropped |
|---|---|
| Firebase | the free plan runs no server-side code |
| Supabase | pauses free projects after a week of inactivity |
| Vercel | the free plan excludes commercial use |

The rule was that going over the free quota should produce an error and never a charge. It held only halfway: Cloudflare's access control asks for a payment method even on the free plan.

## Where it stands

On 29 December 2026, 350 Python tests pass and so do 526 for the application, 91 of them inside the Cloudflare runtime with a local D1 database. Going online is still to come, and so is real use in place of the spreadsheet. The external service for land registry data has only been tested on constructed responses. Tax rates were last reviewed on 28 August 2026, so the 2027 budget law and the new income tax code have yet to be taken in. For offices and shops only the IMU property tax follows the right rule.

The property register and the negotiation documents stay out of the repository. Fetching a listing respects `robots.txt`, and gives up if that file cannot be read. The text can be structured by a model running on Ollama, kept at home because which properties you are looking at, and at what price, is already confidential.
