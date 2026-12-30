# ERP integration application and invoicing data parsing

**Sector**: SME providing business services

**Period**: 11/2024 - ongoing

**Role**: Head of IT: takeover of an application already in place, deployment on a virtual machine, rewrite of the conversion, test and production environments, hardening of the machine

**Technologies**: React with Material UI, Python with Flask, XML-RPC to an open-source ERP, openpyxl, nginx, systemd, Ubuntu on Proxmox VE

## The report the ERP does not produce

A monthly invoicing report was needed, with quantities and rates for every order. In the ERP those figures sit on the order lines rather than on the order header, so no standard list returns them in the required form, and rebuilding them by hand each month was slow and error-prone. An application already existed, but it ran on a single workstation. I took it over, moved it to an internal virtual machine and later rewrote its conversion.

## How it works today

```mermaid
flowchart TD
    U["Operator's browser"] --> N["nginx"]
    N --> R["Static React build"]
    N --> F["Flask API"]
    F --> S["Session cache"]
    S -->|"XML-RPC"| G["ERP"]
    F --> X["Client's sheet, filled in"]
    X --> C["Control sheet"]
```

The operator enters the reference period, the backend reads the matching order lines from the ERP and returns the file to be delivered. With nginx in front, Flask no longer deals with pages: nginx serves the frontend build and forwards only the application routes to the backend, and each part can be updated without touching the other.

The slow part was the connection to the ERP. Caching the session, instead of opening a new one on each request, cut conversion times by more than half.

Production starts from the main branch, staging from a development branch with its own backend, so a trial never goes through the process the operators are using. The code reaches the machine through a Git pull.

## The rewritten conversion

The operator used to rebuild the final file by hand from an intermediate export. The application now writes the values in place, inside the client's summary sheet. Generating a new sheet would have been easier to code, but it would have lost the formulas and the structure the client expects to find.

I worked out the filling rules by comparing real pairs of starting and delivered files. Logic inferred from examples can go wrong on a case the examples did not contain. So the file comes out with a control sheet listing every value changed, so that whoever delivers it can check it without redoing the work.

## Status as of December 2026

The application is in service and directly produces the deliverable file. I cleaned up the repository, reduced the dependencies and hardened the machine with documented, reversible interventions.
