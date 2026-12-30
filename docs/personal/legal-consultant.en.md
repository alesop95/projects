# legal-consultant

Local MCP server for researching Italian law from Claude Desktop.

- **Repository**: [alesop95/legal-consultant](https://github.com/alesop95/legal-consultant)
- **Technologies**: Python, MCP server, SQLite FTS5 (BM25), Claude Desktop, Normattiva Open Data API
- **Period**: 06/2026 - ongoing

A Python MCP server (Model Context Protocol, the way an application offers tools to a language model) that gives Claude Desktop Italian legislation as a source it can query, down to a citable act and article. Reasoning stays on a subscription already being paid for, search runs on a local SQLite index, and only the question and the excerpts found ever reach the model. It is an information tool and carries no weight as legal advice; the stated goal is to show it to law firms.

## From statute to citation

```mermaid
flowchart TD
    A["Clone of italia-corpus"] --> P["Parser: one unit per article"]
    B["Normattiva Open Data API"] --> S["Local supplement: laws, codes, consolidated acts"]
    S --> P
    P --> I["SQLite FTS5 index"]
    I --> R["Weighted BM25 and reranking"]
    R --> M["MCP server: three tools"]
    M <--> C["Claude Desktop"]
    T["Scheduled task at 6:00"] --> A
    T --> B
    V["Completeness check"] --> I
    V --> B
```

The server talks over stdio and exposes `cerca_normativa` (search), `leggi_atto` (read an act) and `info_corpus`. The tool descriptions tell the model to search before answering and to cite article and URN; the accompanying prompt bans the web and has it say so when a provision is missing from the corpus. In the first trial `info_corpus` counted the index rows on every call and, with a cold cache inside Claude Desktop, took more than four minutes. It now reads statistics written to a file when indexing ends.

The rejected alternative was a custom interface on the pay-per-use API. That would have cost money per question; the price paid here is living within the plan's usage limits and having less control over the system instructions.

## An index without embeddings

The indexed unit is the article, and numbered annexes count as units of their own: otherwise the Constitution's eighteen transitional provisions would have been cited as article 139. Measured in October 2026, the index holds 997,660 units from 193,109 distinct acts in 3.23 GB. It keeps a second copy of the text because both the highlighted excerpt and the full article need it; dropping that copy would bring it down to about 1.2 GB at the cost of `snippet()`.

Search is plain BM25. BGE-M3 embeddings were ruled out because computing them on a CPU for more than 280,000 acts was too heavy for an ordinary user's computer. The formula needs steering in exchange: the article heading weighs 12, the act title 3, article number and body 1. Italian stopwords are stripped from the query, since "concorso di persone nel reato" (complicity in a crime) matched 455,831 rows with its prepositions left in.

A second pass reorders a wide sample, favouring headings that cover the question and the general codes.

```python
oversample = max(limit * 50, 400) if dedup else limit
...
rows = sorted(
    rows,
    key=lambda r: r["score"]
    + _rubrica_bonus(r["rubrica"] or "", query_tokens)
    + _CODICE_GENERALE_BONUS.get(r["urn"], 0.0),
)
```

The 400-row floor comes from a bug found by using the server live. Usury, article 644 of the penal code, ranked 77th out of 472 raw matches; the sample grew with the number of results requested, so asking for a single one cut it to 50 rows. The benchmark always asked for eight and could not have noticed.

## How much it finds, and on which questions

The measurement is a script with 26 questions, each with its expected act and article, run against the real index and limited to acts not repealed.

| Configuration | Top result | Top 5 | Top 8 |
|---|---|---|---|
| Uniform BM25 | not recorded | 13/26 | 15/26 |
| Weighted columns | 10/26 | 15/26 | 19/26 |
| Weights, stopwords and reranking | 14/26 | 19/26 | 19/26 |

The scope is narrow: twelve expected answers sit in the civil code, nine in the penal code, the other five in civil procedure, consumer and environmental law. The figures did not move after the recovered ordinary laws were added, so they show that nothing got worse and say nothing about how well those laws are found. Seven of the 26 questions stay outside the top eight. Article 110 of the penal code says "concorrono" while people search for "concorso"; article 2087 of the civil code, on safety at work, came 458th. In practice the damage is smaller because the model often knows the article number and opens it with `leggi_atto`. Hybrid search with embeddings is the route on paper, still to be built.

## The gap that overall coverage was hiding

In July 2026 another project using the server noticed that law 194 of 1978, on abortion, was missing. Asked about terminating a pregnancy, the search returned four provisions on the subject, including the article that amends that law, and never the law. Overall coverage read 92.9%, yet 9,313 of 13,730 ordinary laws not repealed were missing, along with 1,584 of 1,636 decree-laws and the Constitution: italia-corpus mirrors Normattiva's preset collections, which leave them out.

The gaps are filled downstream from the official API, through asynchronous Akoma Ntoso exports in batches of at most 400 acts and half an hour a night, because the service turns away anyone polling too often. Fetching acts one by one would have taken about 22,000 requests. By mid-December the supplement held 2,951 files, so the recovery is still under way.

The completeness check now compares counts per type of act with the source's own and looks for a list of sentinel acts. A subject review of property purchases went through seventeen acts: three were missing, two were recovered, and law 448/1998, which the source does not return, is still declared absent. In December the consolidated VAT and income tax acts went in; until then only their approval decrees were there.

## Status

The Windows installer needs no administrator rights and registers the daily update, but it has only ever run on the development machine. The 32 tests cover the parser, the index, updates and the source client. "In force" in the results means outside the collection of repealed acts, and should be checked on Normattiva before relying on it. Case law has gone no further than a feasibility study: the Court of Cassation is excluded by a written prohibition from the database's holder, the Constitutional Court is postponed.
