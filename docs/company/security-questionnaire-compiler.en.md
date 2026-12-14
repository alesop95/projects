# Assisted filling of security and privacy questionnaires and a company document base

**Sector**: SME providing business services

**Period**: 08/2026 - ongoing

**Role**: IT Manager, designer and sole developer

**Technologies**: Python, openpyxl, python-docx, pypdf, pytest, TF-IDF in pure Python, bge-m3 embedding model and a local language model on GPU, JSON and JSONL, PowerShell and Bash

## Context

In supplier qualification, customers send security and privacy questionnaires and contractual documents to fill in: Excel questionnaires, Word checklists on data processing on behalf of the customer, appointments, breach notification forms. The questions repeat from one customer to another with different wording, and every answer must be consistent with those already given and with the real security posture of the company.

## What was done

A Python pipeline that recognises on its own the structure of the document received, Excel or Word, looks up the answers in a knowledge base of question-answer pairs and produces a filled draft that keeps the formatting, styles and cells of the original file; validated answers then go back into the knowledge base. The question-matching engine is written in pure Python, and the runtime dependencies are limited to the three libraries for reading and writing office formats. In the Word branch the answer is tied to the position in the table and not to the visible question number, because after a numbering jump all the answers would slip by one place with no visible error.

From November the project became a documentary system wider than the filler. I added a corpus of the company's technical and organisational documents, about 5,600 documents as of 19 November 2026, read locally with a model on GPU (reading still in progress on 20 November) and indexed with a semantic search: next to each answer the reviewer finds the evidence drawn from the corpus, with the quotation that must be found verbatim in the document it comes from, because a statement declared to a customer must trace back to what supports it. The corpus first goes through a confidentiality filter that redacts sensitive data. I added a generator that turns content into a laid-out document in the company style, exportable to Word and PDF.

Code and data are separated by construction: the repository holds only the machinery, while the knowledge base and the customers' documents live outside, in a root declared in the local configuration, and automatic checks verify that no customer content and no data from the company perimeter enters the versioned files. The tests run on invented documents.

## Outcome

Filling in a questionnaire starts from a draft consistent with the answers already given and backed by evidence, instead of an empty sheet. The Excel branch is in use. A real Word checklist was processed with the structure recognised and 29 answers delivered; the full human review of that result is the check still to be done before the Word branch can be considered closed. The project has been mine since its conception.
