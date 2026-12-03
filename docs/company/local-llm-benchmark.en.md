# Benchmark of local language models on a GPU, with a whitepaper

**Sector**: language services and professional translation company

**Period**: 10/2026 - 11/2026

**Role**: IT Manager, R&D

**Technologies**: Python, LaTeX, NVIDIA CUDA, Linux, Windows

## Context

Deciding whether and how to serve language models locally instead of through an API required a reproducible measure of what a consumer-grade GPU actually sustains, not the vendors' declared figures.

## What was done

A test bench for open-source language models on a 16 GB NVIDIA GPU, with an experimental design written before the measurements, monitored load and thermal tests, and a LaTeX whitepaper with a supplement and a catalogue of results. Every test keeps configuration, sources and file hashes, so that a measurement can be repeated and verified; the move of the workstation from Windows to a Linux virtual machine preserved the whole test history.

## Result

A thermal test of sequential inference completed 22 requests with peaks of 76 °C on the GPU and 83 °C on the CPU, with no sampled thermal throttling; the Linux migration preserved 3,594 file hashes, with the 17 panel checks green and the three documents, of 18, 43 and 47 pages, rebuilt with no unresolved references. The project is paused after this phase.
