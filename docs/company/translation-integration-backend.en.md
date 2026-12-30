# Integration backend for a translation service

**Sector**: SME providing business services

**Period**: 11/2025 - ongoing

**Role**: Head of IT, repository creation, security review, endpoint authentication and fixes to the credit calculation

**Technologies**: Python, FastAPI, SQLite as the project state store, parsing of Excel reports and XLIFF bilingual files, HMAC signing of webhooks, pytest, integration with a third-party translation project management system, an artificial intelligence based machine translation engine and a configurable fallback mechanism for segments not returned

## Two systems that do not talk

The translation service rests on a project management system, which assigns the work and holds the files, and on a machine translation engine that produces the first draft. Both are third-party products and neither knows about the other, at least not in the flow the company needed. This REST backend in Python and FastAPI sits in between: it takes requests from the customer portal, calculates the quote in credits, drives both systems and handles the case where the engine leaves some segments untranslated.

```mermaid
flowchart TD
    P["Customer portal"] --> A["1. Analysis and quote in credits"]
    P --> B["2. Project creation"]
    P --> C["3. Translation in background"]
    A --> G["Project management system"]
    B --> G
    C -->|"bilingual files"| G
    C --> M["AI translation engine"]
    M -->|"segments not returned"| F["Configurable fallback"]
    G -->|"signed webhook"| H["Deferred completion"]
    V["Periodic check"] --> H
    H --> S["Project state in SQLite"]
```

## Three separate calls

The first call creates an analysis-only project, reads the Excel report that comes out of it and turns it into a quote. The second creates the actual translation project. The third starts the work. The split follows what the customer does: between the quote and the start there is a decision of theirs, which may come a minute later or never, and a single call would have to hang there waiting for it.

The third is the only long one, so it runs in the background. It exports the XLIFF bilingual files and sends the engine only the segments that are still empty, because the ones already translated hold text that should be neither paid for again nor overwritten. Segments the engine does not return go to a configurable fallback. The files are then re-imported and the tasks closed.

If the customer chose additional services, the flow stops earlier: the draft is left to the project manager for review.

## When the work ends outside the service

For projects with human review the backend cannot tell by itself when the work is finished. It learns this in two ways. One is a webhook from the project management system, signed with HMAC, which the backend verifies before trusting it. The other is a periodic check that queries the status and picks up where it left off even after the service restarts.

Each covers for the other. The webhook is immediate but can be missed, for instance if the service is down at that moment; the periodic check is late but gets there. What makes resuming possible is the project state, kept in SQLite rather than in the memory of the process.

## My part

The backend is a team effort. I created the repository and took care of its security review and cleanup. I corrected the credit calculation, which is where a logic error becomes a wrong figure on someone's quote. I worked on endpoint authentication and on webhook verification.

## How it is tested

The suite is written in pytest and simulates the calls to external systems, so it runs without a network and without using up translations. It counted 164 passing tests on 13 August 2026, in 21 files; on 2 December, on a development branch, it counted 1570. The second number describes that branch and not the version in service. Simulated calls have a known limit: they prove that the backend reacts properly to the expected responses, while a change in a supplier's behaviour only shows up when testing against the real system.

## Status in December 2026

The handover between portal, project management and engine is automatic from the quote to the first draft. People step in where the service calls for it, which is the review of projects with additional services. Development is ongoing.
