# Benchmark of local language models on a GPU, with a whitepaper

**Sector**: SME providing business services

**Period**: 10/2026 - paused since early November 2026

**Role**: IT Manager, R&D, lead and main author of the current phase

**Technologies**: Python, LaTeX, Node.js, Ollama, NVIDIA CUDA, Linux, Windows, TLS with an internal certificate authority, pytest

## Context

To decide whether and how to serve language models locally instead of through an API, a reproducible measurement was needed of what a consumer-grade GPU really sustains, not the figures declared by manufacturers.

## What was done

A test bench for open source language models on a 16 GB consumer-grade GPU, with an experimental design written before the measurements and a LaTeX whitepaper, with a supplement and a catalogue of results. I carried out the earlier historical benchmark with a collaborator; the developments of this phase are mine. Every test keeps its configuration, sources and file fingerprints, so that a measurement can be repeated and verified.

In this phase I built the local document chain, the tracking of records with absences and dropouts, an experiment planner, a document access backend with signed identity and permissions enforced on the server side, the TLS link with an internal certificate authority towards a separate test environment, and a panel of internal and external evaluators with pseudonymous collection. The test policy is approved and tied to the runtime. The whitepaper is at version 4.8, with 61 citations and a catalogue of 414 entries. The scientific workstation was migrated to a Linux virtual machine keeping history and materials, with 3,594 file fingerprints verified; the main working location remains to be consolidated.

## Result

The load measurements are few and should be read for what they are. There is one thermal test of sequential inference, which completed 22 requests without sampled thermal throttling, and there is a mid-October observation of the GPU, shared with another service, in which 90 probes of the assistant ran without GPU offload: it is not a measurement of the benchmark and the stress is not qualified. A measurement campaign with concurrent load has not been started and that load is not qualified. The 17 panel tests pass on Linux, and the three documents, of 18, 43 and 47 pages, recompile without unresolved references. The project is paused, not concluded: the last commit is from 2 November and the documented next step is a reproducible test backend.
