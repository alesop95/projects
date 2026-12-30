# lettore-doc

Pipeline that turns local documentation into a private Obsidian vault and anonymised evidence of skills.

- **Repository**: [alesop95/lettore-doc](https://github.com/alesop95/lettore-doc)
- **Technologies**: Python, PowerShell, spaCy, python-docx, graphify, Obsidian
- **Period**: 05/2026 - ongoing

A local pipeline that reads folders of technical documentation in .docx, .txt and .md and gets two separate products out of them: a private Obsidian vault, with one note per document and links between notes, and a set of anonymous evidence entries for the skills those documents demonstrate. The first never leaves the machine. The second fed the public skills site until 2026; since 10 December that site has been generated from a hand-written map and the export refuses to run.

## Two routes from the same documents

```mermaid
flowchart TD
    D["Local documents"] --> P["Reading at three levels of detail"]
    P --> E["Entity extraction"]
    E --> G["Weighted graph between documents"]
    G --> V["Private Obsidian vault"]
    D --> S["Manual selection and preparation"]
    S --> K["graphify: concept graph"]
    K --> C["Classification onto skill pages"]
    C --> H["Human review"]
    H --> F["Sensitive data filter"]
    F --> X["Export, dry run only since December"]
```

A folder of a hundred corporate documents runs past a million tokens, so no model ever receives it whole. Reading goes by degrees: titles and hierarchy of every file first, then the opening and closing of each section, and the full text only of the section that is needed. Headings are recognised from the Word style or from numbering typed by hand, which in many Italian documents is the only clue.

The rule that settled the stack is to leave the language model only the step where the text has to be understood. Reading, entities, graph, classification and page writing are Python scripts with intermediate JSON states, which can be corrected by hand and rerun without spending tokens. On the route to the site the one interactive step is graphify, inside Claude Code.

## Where the links come from

Entities are extracted with regular expressions tuned to Italian administrative prose: acronyms, company names, project codes, legal references. Proper names go through spaCy with the Italian model `it_core_news_lg`; if it is missing the script falls back to cruder rules and prints a warning.

The weight of an edge between two documents adds up five signals. Shared entities count for 0.40, explicit references for 0.30, and folder, date and title for 0.10 each. Below 0.15 the link is not shown, and each note displays eight at most. Every edge carries a label, from "explicitly refers to" down to "weakly related", so a reader can tell a reference written in the text from a statistical resemblance. A new run compares file hashes and reprocesses only what changed.

## Where classification goes wrong

A concept lands on the skill page that covers the largest share of its words. The rule is crude but open to inspection, and inspection is what exposed the flaw: when two pages tied, whichever came first in the menu won. The script now marks as "to be checked" any case with a lead below 0.05 and any case decided by a single word, and names the runner-up too. Tried on a real cycle, it flagged ten cases out of thirty-one, and those ten included all five errors later corrected by hand.

Two more ambitious fixes were measured and thrown away. Weighting words by rarity repaired two errors out of six and introduced a new one; an Italian-English dictionary turned unanswered cases into confident wrong answers.

Another mistake made it all the way to the site. Forty-four evidence entries had exactly the same text, because the preview was taken from the start of the document instead of the place where the concept appeared. Since late July 2026 the script looks for the paragraph containing most of the concept's words, which finds an anchor in 87% of cases against 11% for exact matching.

## The boundary with the public side

Only one script may write to the site's repository, and it does so after companies, people, addresses and machine names have been replaced with placeholders. In July the pre-commit diff showed that file names were slipping past the replacement, and that publication was called off. Since August a check covers current files, staged changes and the git history of the public repository, and a hook runs it on every commit.

Each evidence entry carries an identifier computed from concept and page, so rerunning the export creates no duplicates. The same mechanism also stopped published text from being corrected, and explicit commands were needed to refresh, move and remove entries.

## Status

At the end of July 2026 the site had eight domains, thirty-one pages and 239 evidence entries, up to 284 on 4 August. The last cycle, on nineteen sets of study notes, was prepared in September and stopped before graphify. In December the export was switched off: public texts are now written and reread by hand. The private vault and the classification dry run remain available.

There are no automated tests on the pipeline: so far changes have been checked by rerunning the scripts on corpora already processed. Embeddings for classification never got past being an idea.
