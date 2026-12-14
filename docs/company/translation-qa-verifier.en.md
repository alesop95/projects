# Translation quality verification with local and API-based LLMs

**Sector**: SME providing business services

**Period**: 10/2026 - ongoing

**Role**: IT Manager, project lead for the local-primary direction, the governance of the external backup and the per-language test bench

**Technologies**: Python, FastAPI, HTMX, Alpine.js, Jinja2, Ollama, Anthropic API, Microsoft Entra ID, SQLite, pytest, Ruff, Mypy, GitHub Actions

## Context

The linguistic check of the files exported from the computer-assisted translation system was done by hand, segment by segment, and the project managers had neither a shared tool nor a way to keep the cost of automatic checks under control.

## What was done

A web app shared on an internal server, used from the browser by the project managers. The project manager uploads the export, the application splits the segments into batches of about twenty, has a language model evaluate them in parallel and rebuilds an Excel report with outcome, severity, problem type, proposed correction and a note for every segment, with one-to-one coverage between input rows and report rows. Access goes through the company Microsoft Entra ID account, each job is visible only to whoever launched it, administrators see everyone's costs but never the documents, the API key lives only on the server and a single ledger splits the cost by person, model and language pair. Jobs are not saved to disk: they stay in memory for eight hours.

The starting application, with file reading, batching, the model client, the report, the interface and the multi-user layer, was written by others, and the code was copied into the repository in mid-October. From there the work is mine. I decided on the direction with the local model as the primary engine, served by Ollama on a machine with a GPU, and I wrote the layer that makes the application neutral with respect to the model: a common protocol for the local client and the API one, and a fallback chain with a single decision point. The API model is only a reserve: it is never used for projects marked as confidential, and for the others it starts only with the explicit authorization of the project manager, recorded before the call and kept with a delivery receipt. I added two separate concurrency limiters, one for the external API and one for the GPU, deterministic checks on numbers and units that enter as hints and never as evaluations, and the delivery of technical events to a log collector.

I also built a per-language test bench: a corpus of correct and defective sentences for sixteen languages, with injected defects, which decides which language pairs the local engine may serve. The first run, with a local model of 14 billion parameters, caught 32 defects out of 32 among numbers and units and 10 out of 32 among omissions. Only two language pairs out of sixteen were admitted to the local engine, and the other fourteen remain with the authorised external service. With eleven sentences per language the bench cannot tell apart variations below fifteen points, and I stated that: the prompt change I tried stays below that threshold, and the next lever is the model size. I also set up the CI with lint and type checking at zero findings, a synthetic fixture to test without customer documents, and the project registers. Since late November each developer works on their own branches with pull requests towards the staging branch, with mutual review.

## Result

From that point the work is mine. The steps of the local-primary plan are complete, with 470 passing tests in the CI (November measurement). The final installation remains: two separate environments, for testing and for production, are planned on Linux containers and have not been created yet.
