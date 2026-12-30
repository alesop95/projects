# Assisted filling of security and privacy questionnaires and a company document base

**Sector**: SME providing business services

**Period**: 08/2026 - ongoing

**Role**: Head of IT, designer and sole developer

**Technologies**: Python, openpyxl, python-docx, pypdf, pytest, TF-IDF in pure Python, bge-m3 embedding model and a local language model on GPU, JSON and JSONL, PowerShell and Bash

## The same questions, worded differently every time

Supplier qualification brings in Excel questionnaires, Word checklists on data processing, appointments, breach notification forms. The questions resemble each other from one document to the next but the wording changes, and two different answers to the same question are worse than a slow one. Every answer has to be consistent with those already given and with what the company actually does.

## From the document received to the draft

```mermaid
flowchart TD
    A["Document received, Excel or Word"] --> B["Structure recognition"]
    B --> C["Search in the answer base"]
    K["Question-answer pairs"] --> C
    C --> D["Draft in the original file"]
    P["Corpus of company documents"] --> Q["Confidentiality filter"]
    Q --> R["Local reading and semantic index"]
    R --> S["Evidence with verbatim quotation"]
    D --> V["Human review"]
    S --> V
    V --> K
```

The pipeline recognizes the structure of the file on its own, looks up answers in a base of question-answer pairs and writes a draft inside the original document, whose formatting, styles and cells are kept. Answers validated by the reviewer go back into the base, which therefore grows only with approved text.

Matching between questions is a TF-IDF written in pure Python: it gives more weight to rare words, so "subprocessor" counts and "company" hardly at all. Unlike a language model, it always gives the same result for the same question, and when it proposes a wrong answer you can see which words led it there. There are three runtime dependencies, the libraries that read and write the office formats.

## The question number is not an address

In Word checklists the questions are numbered, and the number looks like the natural key to attach the answer to. But if the numbering skips, from 11 to 13, every answer after that slides by one place. The document still looks tidy and plausible, no error appears, and each answer sits under the wrong question. That is why an answer is tied to its position in the table, and the visible number is ignored.

## Evidence next to the answers

In November the project turned into a broader document system. A statement made to a customer must trace back to what supports it, so I added a corpus of technical and organizational documents, about 5,600 as of 19 November 2026. A confidentiality filter first redacts sensitive data, then the corpus is read by a language model running locally on a GPU and indexed by meaning with bge-m3.

Next to each answer the reviewer finds the evidence drawn from the corpus. Every piece carries a quotation, which must be found word for word in the document it comes from. A program can do that check with a string comparison, and it catches the typical flaw of a language model, the believable quotation nobody ever wrote. The two engines each keep to their own place: the lexical one proposes answers already approved, the semantic one finds documents, and the decision belongs to the reviewer.

Finally, a generator turns content into a document laid out in the company style, exportable to Word and PDF.

## Code on one side, data on the other

The repository contains only the system. The knowledge base and the documents received live outside it, under a root declared in the local configuration, and automated checks verify that no third-party content and no company data enters the versioned files. It follows that the pytest suite runs on invented documents. Building them takes some work, but a difficult case, such as the numbering gap, can be written on purpose instead of waiting for it to happen.

## Status

The Excel branch is in use. The Word branch has been tried on a real checklist, and I will consider it closed when the human review of that result is complete. What the tool delivers is a draft, and the next step is review by a person.
