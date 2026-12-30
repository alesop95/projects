# totocalcio

Research brief, with no code yet, for a historical Totocalcio dataset.

- **Repository**: [alesop95/totocalcio](https://github.com/alesop95/totocalcio)
- **Technologies**: none yet: research brief without code
- **Period**: 06/2026, paused

An idea written down in June 2026 and left there. There is no code and no dataset, only a document that puts some notes on the Totocalcio, the Italian football pools, in order and says what would have to be built to check them against real numbers. It makes no predictions, and nothing below will help anyone win.

## The question

People who play a system start from every possible column of results and remove some by setting conditions, such as a minimum number of draws. The programs I looked at do this with AND and OR groups and report how many columns are left. The free one used as a reference does not show which ones, or how often the condition has actually held.

The brief asks for two measurements side by side: how many columns a condition removes, and in what share of past draws it was true. If a condition keeps 40% of the columns and holds 40% of the time, it has cut the cost and the probability by the same amount and gained nothing. That is the first comparison to run on every idea in the notes.

## Which matches can be counted

In the current formats some matches are the same for everyone and the player picks the rest. Statistics on the whole column would therefore mix different coupons; they only make sense on the shared matches.

| Format | Shared matches | Chosen by the player | Combinations on the shared ones |
|---|---|---|---|
| 13 | 8 | 5 | 6,561 |
| 11 | 7 | 4 | 2,187 |
| 9 | 6 | 3 | 729 |
| Classic 14 | 14 | none | 4,782,969 |

Official bulletins are available from January 2022, roughly one a week. That means a few hundred draws against thousands of combinations: how often a single column came up tells you nothing, and only aggregate properties can be studied, such as the number of draws or the sum of the signs.

```mermaid
flowchart TD
  B["Official bulletins since 2022"] -.-> D["Dataset of past draws, planned"]
  D -.-> S["Statistics on shared matches, planned"]
  C["Chosen condition"] -.-> T["Columns removed, planned"]
  C -.-> S
  S -.-> K["Cut against frequency, planned"]
  T -.-> K
  K -.-> V["View of remaining columns, planned"]
```

## Where it stopped

Before the dataset schema, which is the first step. Two more points in the brief are open: working out some Excel methods that outside sources mention without explaining, and checking whether the classic 14-match coupon can still be played. Since then only the working tools in the repository have changed.
