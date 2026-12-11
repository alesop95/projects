# Scenia®: multilingual SaaS portal for a translation service

!!! tip "Public product and registered trademark"
    Scenia® is in production at [scenia.it](https://scenia.it/) and is a registered trademark of the company: unlike the other projects in this section, the product name and public address are not anonymized. Only internal information (third-party integrations, processes) that does not already appear on the public site stays generic.

**Sector**: language services and professional translation company

**Period**: 10/2024 - ongoing

**Role**: IT Manager of the project; since 2026 also development, security, release and architectural decisions

**Technologies**: Next.js (App Router), React, TypeScript strict, Prisma on MariaDB, Zod, JWT in httpOnly cookies, Tailwind CSS, MJML and SMTP for transactional email, streaming uploads, Jest, pnpm workspace, Node.js, PM2, Nginx and systemd on a VPS; a separate Python FastAPI backend for analysis and estimates

## Context

The customer-facing translation service needed its own SaaS portal: customers upload documents, get an estimate in credits, start the job and follow its status without a manual request. The portal talks to the translation project management system, to an analysis and estimation backend and to the company ERP.

## How it is built

The portal is a team product. The application framework belongs to the rest of the team, who write most of the code: a layered, domain-first architecture, with a framework-independent domain (`core`), implementations towards the database and external services (`infra`) and thin routes that only validate, authorise and call a service (`app`). A single composition root assembles the services for each request and creates slow integrations lazily. Data visibility rules live in the service layer rather than in the routes, with five roles from customer to super-administrator. The "consumer" concept unifies private customers, companies and teams, and billing uses two kinds of prepaid credits.

## My contribution

I have followed the project as IT Manager since it started. Since 2026 I also work on the code and on design decisions, in five areas.

**ERP integration (2026-05 - 2026-07).** I extended the ports-and-adapters scheme introduced for the ERP and made the domain decisions behind it, each recorded as an ADR: credits charged to the user while the invoice goes to the company, a sales order only for premium services and as a draft, a guard against starting a job twice and cancellation with a refund, and the order reference tracked on credit transactions without new entities. The integration never reached production: after it was withdrawn from staging I suspended it with an explicit decision, because the billing model had to be settled first.

**Estimation backend.** I set the rule that the preliminary analysis of a project runs once on the source rather than once per language, with tests that compare the calculation with the company's logic sheet. On the Python backend I designed access control as a global middleware, so that every incoming request goes through a single point, and I separated the tokens for calls, callbacks and progress updates, each with its own scope.

**Security and maintenance in production (2026-10 - today).** Work on security and on maintenance in production: access controls, rate limits, dependency updates, repeatable release.

**Release.** A repeatable release, with read-only probes that check the server state before and after.

**Project governance.** I introduced the documentation system with ADRs, technical sheets and versioned memory, later adopted by the team, and the sheet of external obligations that maps the product to the AI Act, ISO/IEC 42001 and NIS2.

## Result

A self-service portal in production at [scenia.it](https://scenia.it/), where business customers upload documents, get an estimate in credits and start the job. Today my work on the product is mostly security, maintenance and release; the ERP integration remains suspended.
