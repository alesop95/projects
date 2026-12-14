# Integration backend for a translation service

**Sector**: SME providing business services

**Period**: 11/2025 - ongoing

**Role**: IT Manager, repository creation, security review, endpoint authentication and fixes to the credit calculation

**Technologies**: Python, FastAPI, SQLite as the project state store, parsing of Excel reports and XLIFF bilingual files, HMAC signing of webhooks, pytest, integration with a third-party translation project management system, an artificial intelligence based machine translation engine and a configurable fallback mechanism for segments not returned

## Context

The customer-facing translation service relies on a third-party project management system to assign work and on a machine translation engine for the first draft. The two systems do not talk to each other natively in the flow the company needs: an integration layer was required to connect the customer portal to both, calculate quotes and cover the cases where the main engine does not return a translation.

## What was built

A REST backend in Python/FastAPI that connects the customer portal to the project management system and to the translation engine. The flow is split into three independent calls. The first creates an analysis-only project, reads its report and calculates the quote in credits; the second creates the actual translation project; the third starts, in the background, the export of the bilingual files, has the AI engine translate only the missing segments, falls back to a configurable fallback mechanism for those the engine does not return, re-imports the files and closes the tasks, leaving the review to the project manager when the customer chose additional services. For those projects completion is deferred: it arrives from a signed webhook and from a periodic check that survives service restarts.

The backend is a team effort. My contribution: creation of the repository, security review and cleanup, correction of the credit calculation, endpoint authentication and webhook verification.
## Result

The handover between portal, project management and translation engine is automatic from the quote to the delivery of the first draft, with human intervention only where the service foresees it, that is the review of projects with additional services. The service's test suite counted 164 passing tests on 13 August 2026 (21 test files, external calls simulated); on 2 December 2026, on a development branch, it counted 1570.
