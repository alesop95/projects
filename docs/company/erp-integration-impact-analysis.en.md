# Impact analysis and integrations on the company ERP

**Sector**: SME providing business services

**Period**: 05/2025 - ongoing

**Role**: IT Manager, technical contact for the development supplier, code analyst and integration developer

**Technologies**: open-source ERP (Python, XML-RPC, JSON-RPC (study)), Node.js, Express, React with Vite, TypeScript, Docker Compose, PostgreSQL, Git, SIP and WebRTC (study)

## Context

The company ERP is customized by an external development supplier and an update is under evaluation. The instance and its environment belong to the supplier; my part is to understand what the customization code does before touching it, to connect the company's other systems to the ERP, and to steer the supplier with precise requests.

## What was done

I built a repeatable method for the impact analysis of the instance's code: my own tools download the sources from versioned sources, map every occurrence of a term with a permanent link to file, line and introducing commit, and generate pages with sections by layer, that is data, logic, security and interface. The tools are read-only by default, and every trial goes through a test environment first, with the move to production only on explicit request. Between late November and 11 December 2026 I ran a series of searches, including accounting and invoicing customizations, year-end sequences and the effects of the new VAT consolidated act and of electronic invoicing on the company flows. The pages contain no names of people, clients or the supplier, so that they can be shared with the supplier.

I developed the integration of a SaaS translation portal with the ERP: a small Node.js service with Express and a React front end in TypeScript that reads contacts and products from the ERP, validates the data and creates sales orders, with two endpoints, one for metadata and one for creation. The choice, made in a meeting in March 2026, is to use the standard APIs with a dedicated user, with no custom controllers, to stay within the ERP's security model. The code is a prototype, declared not fit for production. The recommendation is to move to JSON-RPC.

I also assessed integration with cloud telephony, comparing two scenarios (SIP and WebRTC, and a SIP trunk with the supplier's switchboard), and studied how to bring alerts and inventories from an RMM platform into the ERP's tickets. With the supplier I handled quotes, the breakdown of the work, alignment tickets for the test instance and the flow analysis documents.

## Result

Changes to the instance are assessed against a map of the code with verifiable references instead of from memory, and the supplier receives analyses it can use. The portal integration is a prototype, the work on telephony and on the RMM platform is at study level, and the update of the ERP is still under evaluation.
