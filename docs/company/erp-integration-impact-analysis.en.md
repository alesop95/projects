# Impact analysis and integrations on the company ERP

**Sector**: SME providing business services

**Period**: 05/2025 - ongoing

**Role**: Head of IT, technical contact for the development supplier, code analyst and integration developer

**Technologies**: open-source ERP (Python, XML-RPC, JSON-RPC (study)), Node.js, Express, React with Vite, TypeScript, Docker Compose, PostgreSQL, Git, SIP and WebRTC (study)

## Whose code it is

The company ERP is customized by an external development supplier, who also runs the instance and its environment. My part is to understand what the customization code does before anyone touches it, to connect the company's other systems to the ERP, and to steer the supplier with precise requests. An update is also being evaluated, and every customization has to be found and assessed before that decision can be made.

## From a term to a line of code

Questions about the ERP nearly always arrive as a single word: a field, a rule, an entry one user sees and another does not. In a modular ERP that word may appear in the data definition, in a method that recomputes it, in an access rule and in a view, and anyone who stops at the first hit underestimates the change. So the tools I wrote start from the term and look for every occurrence in the source code, downloaded from versioned sources.

```mermaid
flowchart TD
    A["Versioned sources"] --> B["Read-only analysis copy"]
    Q["Term to look up"] --> C["Map of occurrences"]
    B --> C
    C --> D["File, line and introducing commit"]
    D --> E["Page by layer: data, logic, security, interface"]
    E --> F["Request to the supplier"]
    F --> G["Test environment"]
    G -->|"only on explicit request"| H["Production"]
```

Each occurrence carries a permanent link to the file, the line and the commit that introduced it. A link to the current branch would point at a different line after the first update; pinned to a commit, the reference stays what I actually read. The pages contain no names of people, clients or the supplier, so I can share them with the supplier without rewriting them.

Between late November and 11 December 2026 I used the method for a series of searches, among them the accounting and invoicing customizations, the year-end sequences, and the effects of the new Italian VAT consolidated act and of electronic invoicing on the company's flows.

## The translation portal prototype

The second strand connects a SaaS translation portal to the ERP. A React front end in TypeScript talks to a small Node.js service built with Express, which exposes two endpoints: one returns the metadata, that is contacts and products read from the ERP, and the other validates the incoming data and creates the sales order.

The alternative was to add custom controllers inside the ERP. A meeting in March 2026 settled on the standard APIs with a dedicated user: the caller stays subject to the permissions the ERP applies to that user, and there is no extra code to carry through each update. The cost sits outside, in one more service to run. The code is a prototype, declared not fit for production. It currently uses XML-RPC. The initial recommendation was to move to JSON-RPC, but the vendor has announced the removal of both protocols: before the prototype is resumed, the interface that replaces them has to be adopted.

## Studies and supplier work

For cloud telephony I compared two scenarios, SIP and WebRTC or a SIP trunk with the provider's switchboard, and I studied how to bring alerts and inventories from an RMM platform into the ERP's tickets. These are studies, with no code behind them. With the development supplier I handled quotes, the breakdown of the work, alignment tickets for the test instance and the flow analysis documents.

## Status as of December 2026

The analysis method is in use. The portal integration has stopped at the prototype, telephony and the RMM platform at study level, and the ERP update is still under evaluation.
