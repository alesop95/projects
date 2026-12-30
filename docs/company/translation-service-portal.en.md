# Scenia®: multilingual SaaS portal for a translation service

!!! tip "Public product and registered trademark"
    Scenia® is in production at [scenia.it](https://scenia.it/) and is a registered trademark of the company: unlike the other projects in this section, the product name and public address are not anonymized. Only internal information (third-party integrations, processes) that does not already appear on the public site stays generic.

**Sector**: language services and professional translation company

**Period**: 10/2024 - ongoing

**Role**: Head of IT of the project; since 2026 also development, security, release and architectural decisions

**Technologies**: Next.js (App Router), React, TypeScript strict, Prisma on MariaDB, Zod, JWT in httpOnly cookies, Tailwind CSS, MJML and SMTP for transactional email, streaming uploads, Jest, pnpm workspace, Node.js, PM2, Nginx and systemd on a VPS; a separate Python FastAPI backend for analysis and estimates

## The life of a job

Before the portal, customers had to send a manual request. Now they upload their documents, get an estimate in credits, start the job and follow it from the same interface. Behind that sequence the portal talks to other systems: the one that manages translation projects, and a Python backend that does the analysis and the estimate. A third connection, to the company ERP, was designed and then suspended.

```mermaid
flowchart TD
    C["Customer in the browser"] --> R["Routes: validate and authorise"]
    R --> S["Services: roles and data visibility"]
    A["Composition root, one per request"] --> S
    S --> D["core: framework-free domain"]
    S --> I["infra: implementations"]
    I --> M["MariaDB via Prisma"]
    I --> T["Translation project management"]
    I --> E["Python estimation backend"]
    I -.-> G["ERP: suspended"]
```

## How it is built

The portal is a team product, and the layered architecture described here is the team's. The domain lives in `core` and knows nothing about Next.js; the implementations for the database and external services live in `infra`; the routes in `app` validate the input, authorise the caller and hand over to a service. A single composition root assembles the services on every request and creates the slow integrations only when something uses them, so a page that reads from the database never waits for an external system to connect.

There are five roles, from customer to super-administrator, and the rules on who sees what sit in the service layer. The location matters: the same data can be reached from several routes, and a rule repeated in each of them drifts sooner or later. Private customers, companies and teams are all treated as one concept, the "consumer", which owns two kinds of prepaid credits. Billing code therefore deals with one entity instead of three cases.

## The ERP integration, designed and suspended

Between May and July 2026 I extended the existing ports-and-adapters scheme to the ERP and settled the domain rules, each recorded in an ADR. Credits are taken from the user who starts the job, while the invoice goes to that user's company. A sales order is created only for premium services, and it is created as a draft. A guard stops the same job from being started twice, and cancelling gives the credits back. The order reference is stored on the credit transactions that already existed, with no new entity to keep in step.

That code never reached production. It was withdrawn from staging, and I chose to keep it suspended until the billing model settles: wiring an ERP to rules that are still moving means rewriting the integration at every change.

## Estimates and access to the backend

The preliminary analysis of a project works on the source document, which is the same for every target language. I therefore set the rule that it runs once per project, and tied it to tests that compare the result with the logic sheet used in the company. The sheet is the reference; the code has to produce the same numbers.

On the Python backend I designed access control as a global middleware. A route added tomorrow is covered without its author having to remember it, which a check declared route by route cannot offer. Tokens are separate for calls from the portal, for callbacks and for progress updates, each with its own scope.

## Operation, release and documentation

The portal runs on a VPS with Nginx, PM2 and systemd. Since October 2026 I have looked after its maintenance in production: access controls, rate limits, dependency updates. Releases follow a repeatable procedure, with read-only probes that capture the state of the server before and after; since they write nothing, they can also be run when no release is under way.

I introduced a documentation system versioned alongside the code, made up of ADRs, technical sheets and working memory. It includes a sheet of external obligations that maps parts of the product to the AI Act, ISO/IEC 42001 and NIS2.

## Status in December 2026

The portal is in production at [scenia.it](https://scenia.it/). My work is mostly security, maintenance and release. The ERP integration is still suspended, with no date for picking it up again.
