# Company website intrawelt.com: migration, rebuild and go-live

**Sector**: language services and professional translation company

**Period**: 07/2026 - ongoing

**Role**: Head of IT and co-author: infrastructure, environments, release and security; site translation in development

**Technologies**: Next.js, Payload CMS, PostgreSQL, TypeScript, Docker, Caddy, Proxmox VE, Microsoft Graph, Vitest, Playwright, WordPress (original site)

## From an external host to our own stack

The company website, [intrawelt.com](https://intrawelt.com/), ran on WordPress at an external host. The company decided to bring it under its own control and then rebuild it. It is team work: the application code, Next.js with Payload CMS, is mostly the development team's; I am a co-author and lead what sits between the code and production.

The first step was to move the WordPress site as it was to an internal virtual machine, in separate containers for web server, database and reverse proxy. That copy served as the reference for migrating the content: pages could be compared one by one without depending on the host we were leaving.

## Three branches, three machines

```mermaid
flowchart TD
    S["Development branches by topic"] --> T["Staging, LAN only"]
    T -->|"a single pull request"| M["Production branch"]
    M --> I["Image built in production"]
    I --> N["Next.js and Payload CMS"]
    C["Caddy"] --> N
    N --> D["PostgreSQL, local interface only"]
    N --> G["Microsoft Graph, form mail"]
    N --> B["Nightly backup"]
```

Staging is a preview reachable only from the local network; production is on a cloud server, with Caddy in front. The image is built directly on the production machine. I opened and merged the release pull requests, including the go-live one. After launch I set a rule: every fix is developed and tested on staging and reaches production through a single pull request. The production branch then tells what went out and when, with no intermediate commits to interpret.

## What Docker does to the firewall

Docker writes its own network rules for the ports it publishes, and those rules are evaluated before the system firewall. A port the firewall reports as closed can therefore still answer. I measured it instead of trusting the configuration, and bound the database to the local interface only, with the same check before and after.

The image also builds outside the development machine, runs as an unprivileged user and contains no environment file. I also brought in security updates for the stack: Next.js, React, sharp and Node.

## Mail, data and backups

Form mail goes through Microsoft Graph, authenticated with a certificate and with a permission limited to a single mailbox. The default application-level permission would cover every mailbox in the organization, too much for a contact form. Today traffic measurement does not recognise a visitor from one visit to the next. Collected data are kept for twelve months, newsletter data until unsubscription, and the nightly backup runs in a dedicated container towards network storage.

## Translation, in development

I am building the tool that exports the site's texts as XLIFF, the exchange format of translation software, and imports them back. The translation status stays in the CMS. The delicate part is the fixed text in the code, which contains placeholders: if a translation alters one the page breaks, so the tool protects them.

## Method and status as of December 2026

The repository has versioned memory, a decision log and automated tests with Vitest and Playwright on a separate test database. AI agents work under written rules, with commits and pushes always manual. The infrastructure decisions live in the network project I lead.

The new site has been live since 16/11/2026, with further releases up to December. It is served in Italian; the other languages and the translation tool will follow.
