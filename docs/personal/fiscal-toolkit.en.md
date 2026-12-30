# fiscal-toolkit

From gross to net pay for an employee in Italy, each item tied to its legal source.

- **Repository**: [alesop95/fiscal-toolkit](https://github.com/alesop95/fiscal-toolkit)
- **Technologies**: Node.js, TypeScript, SQLite (node:sqlite), Vitest
- **Period**: 07/2026 - ongoing

A personal tool for seeing where an Italian employee's gross salary goes. It takes a yearly gross figure and returns the net, line by line: social security contributions, IRPEF income tax, deductions, the tax wedge relief, regional and municipal surtaxes, each with the parameter used and the law it comes from. It covers tax years 2025 and 2026. I wrote it alone, in TypeScript. It is not tax advice.

## The rules are data, the engine is arithmetic

There is not a single tax rate in the calculation code. Rates sit in one file per year, in blocks, and each block cites the act that sets the values in force. The exception is what the employer pays, which depends on sector and company size and is supplied by the caller. This is the deductibility cap for pension funds in 2026, in cents, without the note that goes with it:

```ts
tettoDeducibilita: {
  valore: 530_000,
  fonte: {
    urn: 'urn:nir:stato:legge:2025-12-30;199',
    articolo: 'art. 1 co. 201 lett. a) n. 1',
  },
},
```

```mermaid
flowchart TD
  N["2025 and 2026<br/>parameters, with source"] --> E["Pure engines: INPS, IRPEF,<br/>deductions, wedge relief, surtaxes"]
  E --> O["Gross-to-net<br/>orchestrator"]
  O --> R["Statement<br/>and tax curve"]
  R --> C["Command line"]
  R --> U["Local page"]
  N --> S["Separate engines: fringe<br/>benefits, performance bonus"]
  L["legal-consultant<br/>law index"] --> V["verify-params,<br/>maintenance"]
  N --> V
  I["Reading tax<br/>documents (planned)"] -.-> O
```

The engines are pure functions: they receive income and parameters, and read neither files nor the clock. Amounts are whole cents with a type of their own, so the compiler refuses to add euros to cents. The local page uses only Node's HTTP module, listens on `127.0.0.1` and calls nothing outside.

## The text of a law can be out of date

Parameters are compared with legal-consultant, another project of mine, which indexes Italian legislation in SQLite. The index misled me twice, on the same rate.

In July, article 11 of the income tax code still showed 33% for the second IRPEF bracket, while the 2025 budget law set 35. Hence the rule: the source of a value is the act that last changed it, and the consolidated text alone is not enough. Then the 2026 budget law brought that rate back to 33%, and the 2026 file claimed nothing had changed, because the index did not contain the amendment. The mistake stayed until 15 December 2026. An archive with a law missing does not prove that the law does not exist. The value is now correct, with a note stating that it was checked against secondary sources.

`verify-params` looks for the figures of three blocks in the text of the act they cite: brackets, first band of the employment deduction, pension fund cap. If the act is missing, it says so. The other blocks are checked by hand, and the values INPS sets by circular are not in that index at all.

The index is read from Node because the engine is in TypeScript, chosen over Python with a future interface in mind that would reuse the same modules. The library I had planned on, `better-sqlite3`, would not install here without a C++ compiler; `node:sqlite` already ships with the runtime and is enough, at the price of a warning because it is experimental. The formulas are rewritten from scratch: the most up-to-date open reference is under GPL-3.0, and copying its code would have dictated the licence.

## Two different numbers on the same screen

At 18,000 euros gross, the bar on the page declared a net of 15,240.30 euros and the line below it 16,024.90. The difference was the untaxed sum paid as wedge relief: the bar worked out the net on its own and forgot it. Since then the views do no arithmetic. Every quantity is produced in the statement, and a test checks that the segments add up to the gross, to the cent.

The tax curve, which repeats the calculation over a range of salaries, found the second defect. Between 22,000 and 23,000 euros the tax burden seemed to fall from 19.90 to 16.44%, because the indicator counted only what is withheld and could not see the untaxed sum. It now measures the gap between gross and net.

Other steps are in the rules themselves, and the curve exists to show them. With the 2026 parameters, going from 16,000 to 17,000 euros gross raises the net by 1,756 euros, mainly because above 15,000 euros of taxable income the employment deduction restarts from a higher value. The jump is faithful to the parameters but still has to be checked against the text of the law. Higher up the opposite happens: between 32,000 and 40,000 euros of taxable income, one euro paid into a pension fund saves about 57 cents, against a rate of 33%, because it also slows the decline of the wedge relief and the deductions.

## What is approximate and what is missing

There are 141 tests in 22 files, all passing on 29 December 2026; they run on my machine, with no continuous integration. Expected values are in cents, the full year-end adjustment case is invented and worked out by hand, and one test looks for Italian tax codes in the sample data.

Fringe benefits, performance bonus, contract increases, supplementary pension and cost to the employer can only be calculated from code: the command line and the page do not show them yet. For fringe benefits and the bonus the engine uses a single marginal rate, which understates the cost when the sum crosses a bracket. Surtaxes cover one region and one municipality. The contribution rate is the basic one, without the shares for wage-support funds, so the net comes out slightly higher than it really is.

2024 is not modelled: that year the wedge relief was an exemption from contributions, and forcing it into the current scheme would have produced a false result. Reading the annual income certificate and payslips, and comparing employment with self-employment under a VAT number, are planned and not started. `moduli/paypal` holds an independent Python module, merged in December from another project, which downloads PayPal transactions and writes them to Excel or Google Sheets, skipping duplicates.
