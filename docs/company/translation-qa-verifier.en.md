# Translation quality verification with local and API-based LLMs

**Sector**: SME providing business services

**Period**: 10/2026 - ongoing

**Role**: Head of IT, project lead for the local-primary direction, the governance of the external backup and the per-language test bench

**Technologies**: Python, FastAPI, HTMX, Alpine.js, Jinja2, Ollama, Anthropic API, Microsoft Entra ID, SQLite, pytest, Ruff, Mypy, GitHub Actions

## The check to automate

Files exported from the computer-assisted translation system used to be checked by hand, one segment after another. Project managers had no shared tool and no way to keep the cost of automatic checks under control. The web app runs on an internal server and is used from the browser: you upload the export and get back an Excel report that gives, for every segment, an outcome, a severity, a problem type, a proposed correction and a note.

Report rows match input rows one to one. The constraint is deliberate: a report listing only the errors would leave you wondering whether a missing segment is correct or got lost along the way.

```mermaid
flowchart TD
    X["CAT system export"] --> B["Batches of about 20 segments"]
    X --> K["Checks on numbers and units"]
    B --> D["Single decision point"]
    K -->|"hints"| D
    D --> L["Local model: Ollama on GPU"]
    D --> A["Recorded authorisation by the project manager"]
    A --> E["API model, in reserve"]
    L --> R["Excel report, one row per segment"]
    E --> R
```

## Which model answers, and who decides

The base web app, from file reading to the multi-user interface, already existed when I took the project on in mid-October 2026. My part starts there, with a choice of direction: the primary engine is a local model served by Ollama on a machine with a GPU, and the API model is kept in reserve.

To get there I introduced a protocol shared by the two clients and a fallback chain with a single decision point. Every condition that lets a text leave the network therefore sits in one place that can be read and tested. A project marked as confidential never reaches the external service. The others need the project manager's explicit authorisation, which is recorded before the call and kept together with a delivery receipt. The order matters: if the record came after the call, a failure between the two would leave a transmission with no trace.

There are two concurrency limiters, because the resources they protect run out in different ways. The external API has traffic limits and a cost per request; the GPU has a finite amount of memory. With a single limit, the right value for one would be wrong for the other.

Numbers and units of measurement also go through deterministic checks. The result enters the request to the model as a hint and never becomes a verdict, since a figure that differs between source and translation may be a mistake or a correct conversion.

## The per-language test bench

Which language pairs go to the local model is decided by a measurement. I built a corpus of correct and defective sentences for sixteen languages, with defects planted on purpose, and had a 14-billion-parameter model evaluate it.

| Planted defects | Caught |
|---|---|
| Numbers and units | 32 out of 32 |
| Omissions | 10 out of 32 |

In this run the model found every wrong number and missed about two omissions out of three. Only two language pairs out of sixteen were admitted to the local engine; the other fourteen stay with the authorised external service.

The bench has a limit that belongs next to its results: with eleven sentences per language it cannot tell apart variations below fifteen points. I tried a change to the prompt and the effect stayed under that threshold, so I cannot say whether it helped. The next test concerns the size of the model.

## Data, access, costs

Users sign in with their company account on Microsoft Entra ID. Each job is visible only to the person who launched it; administrators see everyone's costs and never the documents. Jobs stay in memory for eight hours and are not written to disk, which means that restarting the service wipes them. A single ledger splits the spending by person, model and language pair. Technical events go to a log collector.

Tests use a synthetic fixture, so no customer document enters the repository. The CI on GitHub Actions runs pytest, Ruff and Mypy, with lint and types at zero findings. Since late November work has gone through separate branches, with pull requests towards the staging branch and mutual review.

## Status in December 2026

The steps of the local-primary plan are complete, and the CI counted 470 passing tests in November. The final installation is missing: the two planned environments, test and production, on Linux containers, have not been created yet.
