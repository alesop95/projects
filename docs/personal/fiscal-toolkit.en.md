# fiscal-toolkit

From gross to net pay for an employee in Italy, each item tied to its legal source.

- **Repository**: [alesop95/fiscal-toolkit](https://github.com/alesop95/fiscal-toolkit)
- **Technologies**: Node.js, TypeScript, SQLite (node:sqlite), Vitest
- **Period**: 07/2026 - ongoing

Personal tool for understanding the taxation of an employee in Italy: from gross annual salary (RAL) to net pay, with the weight of IRPEF income tax, tax credits, the tax wedge, INPS contributions and regional and municipal surcharges. The calculation is deterministic and explainable: every item of the result carries the parameter used and the rule it comes from. Parameters live in versioned files per tax year, updated by hand with every Budget Law, and are checked against the legal text indexed by the legal-consultant project.

Status: the calculation engine for 2025 and 2026 is complete and covered by tests, with a CLI and a first local interface that show the breakdown of the salary and the comparison between years. The engine also handles supplementary pension contributions: the deduction within the yearly ceiling, the non-deducted share to report to the fund and the tax saving, which between 32,000 and 40,000 euros of 2026 taxable income is about 57 cents per euro paid in, because it adds to the phase-out of the wedge relief and of the employment credit. The comparison between employment and self-employment (partita IVA) is planned but not implemented yet. The next phase, reading real tax documents (Certificazione Unica, payslips), has not started. It is not tax advice. It includes an optional Python module, merged on 2026-12-03 from a separate project, that downloads PayPal transactions through the REST API and exports their accounting data to Excel or Google Sheets.
