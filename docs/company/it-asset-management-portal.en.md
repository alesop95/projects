# IT asset management portal and ISO/IEC 27001 compliance

**Sector**: SME providing business services

**Period**: 06/2026 - ongoing

**Role**: Head of IT, product owner and full-stack developer

**Technologies**: Node.js and Fastify, React and Vite, TypeScript strict, PostgreSQL with Drizzle ORM, Redis and BullMQ, Keycloak, Caddy, Zod, Vitest and Playwright, Docker

## Why an application and not a spreadsheet

Putting ISO/IEC 27001:2022 into practice calls for an up-to-date IT asset inventory, a traceable lifecycle for each asset, orderly handling of incidents and vulnerabilities, periodic reviews and a link to the standard's controls. All of it fits in a spreadsheet, but a spreadsheet keeps the last value written, not who changed it, when, or from what. The link to the controls also remains manual work, to be redone at each review.

## How it is built

```mermaid
flowchart TD
    B["Browser"] --> C["Caddy"]
    C --> W["React application"]
    C --> A["Fastify API"]
    W -->|"sign-in"| K["Keycloak"]
    A -->|"identity check"| K
    A --> P["PostgreSQL via Drizzle"]
    A --> Q["BullMQ queues on Redis"]
    P --> R["Audit log with hash chain"]
```

I designed and developed the portal as product owner and full-stack developer. Frontend and backend are written in strict-mode TypeScript, but TypeScript's types disappear at compile time and say nothing about what arrives over the network. The Fastify backend therefore validates every input at runtime, with Zod. Drizzle brings the same discipline to the database, with the PostgreSQL schema described in typed code. Authentication sits outside the application, on Keycloak, and the portal handles no passwords of its own.

## Seven states and a log that only grows

Each asset goes through a seven-state lifecycle, from planned to disposed, and every transition is recorded. Alongside the inventory are incidents, vulnerabilities, the schedule of periodic reviews and the mapping to the 93 controls of Annex A.

The audit log accepts additions only. Each entry is tied to the previous one by a hash, and the chain is signed. Anyone changing an old row directly in the database would break the chain from that point on; the signature is there because without it the hashes could be recomputed. The distinction matters: the mechanism makes tampering detectable, it does not prevent it.

The critical flows have unit and integration tests, and end-to-end tests with Playwright.

## Status as of December 2026

The portal is an internal pilot on the company network and is not exposed externally. The goal is to reduce the work of preparing for audits; the effect has not been measured yet.
