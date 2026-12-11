# ERP integration application and invoicing data parsing

**Sector**: SME providing business services

**Period**: 11/2024 - ongoing

**Role**: IT Manager: takeover of an application already in place, deployment on a virtual machine, rewrite of the conversion, test and production environments, hardening of the machine

**Technologies**: React with Material UI, Python with Flask, XML-RPC to an open-source ERP, openpyxl, nginx, systemd, Ubuntu on Proxmox VE

## Context

A monthly invoicing report was needed that the ERP does not produce on its own: the data required, namely quantities and rates for each order, sit on the order lines rather than on the order header, and rebuilding them by hand every month was slow and error-prone.

## What was done

The starting application already existed; I took it over and put it into service on an internal virtual machine, whereas it previously ran on a single workstation. The React frontend and the Python Flask backend take the reference period, read the matching order lines from the ERP over XML-RPC and return the file to be delivered.

I set up the release with nginx as a reverse proxy: it serves the static frontend build and forwards the application routes to the backend, which is now API-only. The environments are separate: production starts from the main branch, staging from a development branch with a dedicated backend, and the code reaches the machine through a Git pull. I added a cache on the ERP connection session, which cut conversion times by more than half.

I then rewrote the conversion. Before, the operator rebuilt the final file by hand from an intermediate export; now the application writes the values in place on the client's summary sheet, preserving formulas and structure, and directly produces the deliverable file with a control sheet that lists every value changed. I worked out the logic by comparing real pairs of starting and delivered files.

I cleaned up the repository and reduced the dependencies. I hardened the machine with documented, reversible interventions.
