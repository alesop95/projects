# Translation quality verification with local and API-based LLMs

**Sector**: language services and professional translation company

**Period**: 10/2026 - ongoing

**Role**: IT Manager, full-stack developer

**Technologies**: Python, FastAPI, HTMX, Alpine.js, Jinja2, Ollama, Anthropic API, Microsoft Entra ID

## Context

Linguistic checking of the files exported from the computer-assisted translation system was done by hand, segment by segment, and project managers had neither a shared tool nor a way to keep the cost of automated checks under control.

## What was done

A shared web app on an internal server, used from the browser. The project manager uploads the export, the app splits segments into batches of about twenty, has a language model evaluate them in parallel and rebuilds an Excel report with outcome, severity, issue type, proposed correction and a note for every segment, with one-to-one coverage between input rows and report rows. The primary engine is a local model served by Ollama on a GPU machine; the API model is only a fallback and is never used for projects marked as confidential. Access goes through the corporate Microsoft Entra ID account, each job is visible only to whoever started it, administrators see everyone's costs but never the documents, the API key lives only on the server, and a single ledger splits the cost by person, model and language pair. Jobs are never written to disk: they stay in memory for eight hours.

## Result

Six of seven development phases completed, from file parsing to multi-user access with per-person cost; the final server installation, with a system service and HTTPS, remains.
