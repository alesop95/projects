# civitanext

Civic participation web platform for a city's young people.

- **Repository**: private, not browsable
- **Technologies**: Next.js 16, React 19, TypeScript, Prisma 7, PostgreSQL, Auth.js, Tailwind CSS 4, Cloudflare Workers (OpenNext), Vitest, Playwright, GitHub Actions
- **Period**: 07/2026 - ongoing

CivitaNext is a civic participation platform for young people in Civitanova Marche. Members sign up for events, talk in the forum, put forward ideas and vote on them, and take civic quizzes; administrators moderate and look after membership and content. A high-fidelity design prototype serves as the visual reference, and the code was written from scratch by one person. The repository is private and the site is not live yet, so this page describes the design and the reasons behind it.

## One application, no API to maintain

Everything lives in a single Next.js 16 project in TypeScript: 53 pages, 33 Prisma models, 20 migrations. Pages are Server Components and read PostgreSQL directly; writes go through Server Actions. Only four HTTP routes remain: authentication, registration, weekly digest and diagnostics. Thirteen components ship JavaScript to the browser, among them the Leaflet map, the quiz editor and the notification toggle.

```mermaid
flowchart TD
  B["Browser or PWA"] --> P["Pages: Server Components"]
  B --> A["Server Actions"]
  P --> G["Access guards"]
  A --> G
  P --> D["Domain rules in src/lib"]
  A --> D
  P --> C["Per-request Prisma client"]
  A --> C
  C --> DB["PostgreSQL"]
  A -.-> W["Files on Cloudflare R2 and Web Push (planned)"]
  DG["Digest: GitHub Actions and Resend (planned)"] -.-> C
```

Dashed lines mark code that is already written and is waiting for an account or a key.

The state of a list lives in its address. In member management, search, filters, sorting and page number are URL parameters, read by a pure function that accepts only five sort keys and caps the page size. Filtering and paging happen in SQL, with the id as a tiebreaker: without it, two members who tie on the first criterion can swap places between pages, and one of them drops out of the list.

## What the database checks and what it doesn't

Event sign-ups, quiz attempts and votes carry a uniqueness constraint in the schema, so a double click doesn't create two rows. In polls the constraint applies to each option: it is the code that limits a member to one choice. Votes are also polymorphic: one table serves proposals and polls, storing the type of target and its id, and already allows for the forum, where there is no voting today. The alternative was a nearly identical table for each. The price is that there is no foreign key to the target, so deleting a poll has to remove its votes explicitly, inside a transaction, and a test checks that votes on other things stay put.

Points, levels and badges aren't stored anywhere. A function derives them from attendance, quizzes, proposals and votes on every read: it costs a few extra counts, and there is no counter that can drift.

A proposal goes through three states, and its author is notified each time it moves forward. Once it is approved, implementation is tracked with a list of steps, kept in its own table rather than as a fourth state.

```mermaid
stateDiagram-v2
  state "Under review" as R
  state "Open for voting" as V
  state "Approved, with implementation steps" as A
  [*] --> R: a member submits it
  R --> V: admin admits it to the vote
  R --> [*]: admin rejects it, row deleted
  V --> A: admin closes the vote
```

Rejecting a proposal deletes it and leaves no trace. That is a deliberate shortcut, to be revisited if a history is ever needed.

## Who can do what

Role and membership card are two separate fields, because being a member grants no powers and an administrator may not hold a card. The session is a signed token that lasts one hour, with the role reread from the database every five minutes. Database sessions would have made revocation immediate, at the cost of a read on every request from every user.

The access guards come in two versions, one for pages and one for actions, because of a defect that 308 passing tests couldn't see. When a session had expired, an action redirected to the sign-in page but the user's menu stayed on screen: Next navigates on the client and doesn't redraw the shared layout. The fix is to invalidate the layout before redirecting, which Next allows in an action and forbids while a page is rendering. The decision is still computed in one place; what differs is what happens after a refusal.

Deleting an account anonymises the user's row and really does erase OAuth tokens and push subscriptions. Threads and proposals stay, signed "Utente cancellato" (deleted user), because other members may have replied.

## Getting Prisma onto Cloudflare Workers

The choice was between Workers with PostgreSQL on Neon and two combinations built on Vercel. What counted against Vercel was its free plan, restricted to non-commercial use. But Workers doesn't run Node, and nearly all the serious problems started there.

The first: Prisma 7 compiles WebAssembly at runtime, and `workerd`, the engine behind Workers, forbids it. The initial guess, a limitation of the tooling on Windows, fell apart when CI on Linux hit the same error. Generating the client for the Cloudflare runtime fixed it, and made 203 of 321 tests fail at once, because Vite doesn't understand that form of import. Two clients, one for tests and one for production, would have removed the error and the point of testing with it. There is still a single client, plus a small plugin in the Vitest configuration.

The second came with a Next.js upgrade. The Worker went from about 14 to 57 MiB without a single check turning red: the bundler was tracing 63,298 files and pulling in Prisma's command-line tool. Those packages are now excluded, the Worker weighs 15 MiB and CI stops above 25. In the same round, Next 16.4.0 bundled cleanly and then answered every request with a 500, because of an incompatibility with the OpenNext adapter. The version went back to 16.3.8, and since then every upgrade is tested by actually starting the Worker.

## A green suite, but against what?

The 353 Vitest tests, in 48 files, use a real PostgreSQL and no mocked database. Thirty of those files skip themselves when there is no connection: handy during development, dangerous at commit time, when a skipped suite looks like a passing one. So a preliminary check demands a reachable local database before anything runs. It proved useful the day after it was written: the PC had restarted, Docker was off, and the tests did not start.

```mermaid
flowchart TD
  C["Commit"] --> H["DB check, lint, types, 353 tests"]
  H --> N["Node CI: build, tests, e2e path"]
  N --> K["workerd CI: OpenNext build"]
  K --> S["Size under 25 MiB"]
  S --> E["Same e2e path on the Worker"]
  E -.-> T["Staging (planned)"]
  T -.-> Q["Production (planned)"]
```

Playwright covers a single path: sign-in, event sign-up, vote, quiz. It runs twice, on Node and on `workerd`. Asynchronous pages can't be rendered in Vitest, so the rest of the interface is checked by hand, and it was by eye that a time zone error in the events came to light: Prisma was writing in UTC, the sample data script in local time.

## Where it stands

The planned features are written and mostly verified in the browser; gallery, documents, webinars and push notifications are waiting for the external services. As of October 2026 staging had its configuration but not its secrets, and had never been deployed; production has no release path yet. There is no backup plan either.

The biggest doubt is CPU. The free Workers plan allows 10 ms per request, and a single bcrypt hash took 65 on a PC. Lowering the cost of the hash was ruled out, because it would weaken the passwords. The first deploy is meant to measure sign-in on the real service and to choose between a paid plan and another platform. That limit should have been measured earlier: a day had already gone into slimming down the Worker, whose size was not the deciding constraint.
