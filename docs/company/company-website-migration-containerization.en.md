# Company website intrawelt.com: migration, rebuild and go-live

**Sector**: language services and professional translation company

**Period**: 07/2026 - ongoing

**Role**: IT Manager and co-author: infrastructure, environments, release and security; site translation in development

**Technologies**: Next.js, Payload CMS, PostgreSQL, TypeScript, Docker, Caddy, Proxmox VE, Microsoft Graph, Vitest, Playwright, WordPress (original site)

## Context

The company website, [intrawelt.com](https://intrawelt.com/), ran on WordPress at an external host. The company decided to bring it under its own control and then rebuild it on its own stack. It is team work: the application code is mostly the development team's, I am a co-author and I lead everything between the code and production.

## What I did

**Migration.** I moved the WordPress site 1:1 from the external host to an internal virtual machine, containerized with separate web server, database and reverse proxy. That copy stays read-only as the reference for migrating content.

**Environments and release.** Three branches tied to three machines: topic development branches, staging as a preview reachable only from the LAN, and production on a cloud server with Caddy in front and the image built on the production machine. I opened and merged the release pull requests, including the go-live one, and after launch I set the rule that every fix is developed and tested on staging and reaches production through a single pull request.

**Security.** I measured that the system firewall does not protect ports published by Docker and bound the database to the local interface only, with a before-and-after check. I brought in the stack security updates (Next.js, React, sharp, Node) and made the image reproducible outside the development machine, with an unprivileged user and no environment file inside.

**Mail, data and backups.** Form mail goes through Microsoft Graph with a permission limited to a single mailbox and a certificate. Traffic measurement does not recognise a visitor from one visit to the next, collected data is kept for twelve months (the newsletter until unsubscription), and a nightly backup runs in a dedicated container towards network storage.

**Site translation, in development.** I am building the tool that exports and re-imports the texts as XLIFF, keeps the translation status in the CMS and protects the placeholders of the fixed texts in the code.

**Method.** The repository works with versioned memory, a decision log, automated tests (Vitest and Playwright, on a separate test database) and AI agents under written rules, with commits and pushes always manual. The site's infrastructure decisions live in the network project I lead.

## Result

The new site has been live on intrawelt.com since 16/11/2026, with further releases up to the security update of 11/12/2026. It is served in Italian today; the other languages and the translation tool will follow.
