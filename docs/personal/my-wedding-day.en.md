# my-wedding-day

React and Firebase web app for organising a real wedding, from guests to the evening.

- **Repository**: private, not browsable
- **Technologies**: React 18, TypeScript, Firebase (Firestore, Authentication, Cloud Functions, Hosting), Terraform, Playwright, GitHub Actions, Python
- **Period**: 04/2026 - ongoing

A web application that carries a real wedding from the invitation to the night of the party. Guests confirm they are coming, declare allergies and intolerances, suggest songs and upload photos. An admin panel handles guests, tables, menu, vendors and budget, while the restaurant, the band, the photographer and whoever prepares the pre-party buffet each get their own page. It is a one-person project: 1089 commits between April and December 2026. It runs in the development environment; production has yet to be released. The repository is private because it handles real people's data, so this page describes the design.

## An app with no server of its own

```mermaid
flowchart TD
    I["Guest"] --> SPA["React and TypeScript app"]
    P["Admin and vendor pages"] --> SPA
    SPA -->|"credentials"| FL["Login functions"]
    FL -->|"token with role"| SPA
    SPA --> R["Firestore rules"]
    R --> DB[("Firestore")]
    DB -->|"every change"| T["Trigger functions"]
    T -->|"reduced copies"| DB
    T --> X["Spotify and translation"]
    SPA -->|"guests' photos"| GD["Google Drive"]
    SPA -->|"errors"| TS["Error tunnel"]
    TS --> S["Sentry"]
```

The browser talks straight to Firestore, and the security rules are the only guard between the two: 746 lines that decide by role and by individual field. Whatever cannot live in the browser runs in Cloud Functions on Node 24, in a European region: login, confirmation emails, derived copies, table assignment.

| Choice | Rejected | Why |
|---|---|---|
| Static app on Firebase Hosting | Next.js with server rendering, hosting on Render | Firebase was already the backend, and one more server to run added nothing |
| Routing written in `App.tsx` | React Router | few routes, five of them loaded only by people working at the event |
| Photos from the browser to a shared Drive folder, under the guest's own account and with permission limited to files the app created | Firebase Storage | storage counts against whoever uploads, and no function sits in the path |
| Firebase 10 | Firebase 12 | 77.66 kB more, compressed, on first load, without closing a single security advisory in the browser |

Jotai holds shared state, TanStack Query handles part of the reads, fp-ts models outcomes that can fail. The English texts are downloaded only when needed. In November, moving out of the first load everything that could wait brought the main bundle from 540 down to 483 kB compressed.

## From a secret link to a role in the token

In the first version the personal address of the invitation was the credential: anyone it was forwarded to could get in. Today a function checks the credentials and issues a signed token carrying the role and the invitation code. The token decides which invitation is read, and an address that does not match it returns an error.

```mermaid
sequenceDiagram
    participant B as Browser
    participant F as Login function
    participant D as Firestore
    B->>F: username and password
    F->>D: reserve the attempt
    F->>D: read the password hash
    F->>F: compare with scrypt
    F-->>B: token with role and invitation
    B->>D: read own invitation
    D->>D: rules read the role
    D-->>B: allowed data only
```

The attempt is reserved before the check, inside a transaction, because if it were counted afterwards a hundred parallel requests would all pass the same counter while it still read zero. An unknown username still costs a dummy derivation, so the response time does not reveal who is on the list.

A session belongs to a single browser tab, and that produced a fault that took a while to understand: the admin panel would occasionally lose its permissions. The Firestore cache was shared across tabs, one of them held the connection for all, and with a guest page open next to it the panel's reads went out under the guest's identity. The cache now belongs to one tab.

## Reduced copies for vendors

The restaurant needs names, seats and kitchen choices; emails and private notes are none of its business. But for reads the rules grant or deny a whole document. So whenever a guest changes, a trigger writes a copy holding only the fields that vendor needs, and the restaurant reads that one. Allergies and intolerances go in only if the guest has given consent. Firestore events can arrive twice or out of order: the trigger treats the event as a signal, re-reads the current state in a transaction and recomputes from there.

The July 2026 audit found the most instructive defect. A rule checked that emails could only go to the family's own addresses, but the list sat in a field the guest could rewrite: the rule was correct and trusted the wrong data, so anyone with an invitation could have mailed whoever they liked. The list moved to the server, and later so did writing the emails.

## What the tests say

At the end of December 2026 there are 2413 tests on the app, 705 on the functions, 195 on the rules against the emulator and 27 full journeys with Playwright. The count alone means little, as I learned from an update lost in a panel component while 405 tests were green. Since then a generated matrix links modules to tests and shows which modules write to Firestore without any, and on the delicate parts a test is accepted only after it has been seen to fail with the defect put back. Of 36 rule clauses altered one at a time, ten made nothing fail: eight were real gaps in the tests.

Other defects only show up live. In December the first login after an idle period failed: 266 MiB used out of 256 available. Google's API library, imported at the top of two modules, was also being loaded by the login functions, which never use it. I turned down raising the memory, which would have left the trap set for the next heavy library, and moved the import inside the two functions that need it.

## From commit to environment

```mermaid
flowchart TD
    C["Commit"] --> CI["CI: app, functions, rules, journeys"]
    C --> PR["Preview: weight and headers"]
    CI --> K["Release checks"]
    K --> B["Build and bundle reading"]
    B --> OK{"Manual confirmation"}
    OK --> DEV["Development"]
    OK -.->|"planned"| PROD["Production"]
    DEV --> V["Live checks and log"]
    TF["Terraform"] --> DEV
    TF -->|"authentication only"| PROD
```

Every pull request gets a preview that expires after seven days, where first-load weight and security headers are measured, since no local test sees the latter. Releasing, on the other hand, was a sequence of commands, and a review showed that a bundle built for development could have ended up in production with no error on screen. A Python tool does it now: it demands a green CI on that exact commit, opens the built files and stops if they mention the other environment, asks for confirmation before each write and logs every step. On its first real run it found that the daily database backups, decided nine days earlier, had never been switched on by anyone.

Terraform describes authentication, hosting, data expiry and the App Check key. The resources already existed and were imported; a plan is applied only after someone has read it. The OAuth client and DNS are still done by hand.

## Health data

Allergies are health data, and explicit consent is demanded by the database rules as well as by the form: without it the write is rejected. Withdrawing consent deletes the data and stays possible even after replies have closed. The record of processing, the known gaps and the breach procedure are kept in a self-assessment file that no outside body has certified.

## What is missing

Production: Terraform covers only its authentication, and the first release and some live checks are still ahead. Email goes out through a Firebase extension that stops accepting new installations on 31 March 2027; the function that replaces it is written but switched off. The end-to-end tests run on Chromium only, and none compares pages against a reference image. A public repository with the cleaned-up technical documentation is planned. Reusing the app for other couples, with a separate installation for each, is an idea for now.
