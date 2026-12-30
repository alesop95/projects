# Benchmark of local language models on a GPU, with a whitepaper

**Sector**: SME providing business services

**Period**: 10/2026 - paused since early November 2026

**Role**: Head of IT, R&D, lead and main author of the current phase

**Technologies**: Python, LaTeX, Node.js, Ollama, NVIDIA CUDA, Linux, Windows, TLS with an internal certificate authority, pytest

## What we wanted to know

Before deciding whether to serve language models locally or through an API, a measurement made in-house was needed. Manufacturers' figures describe conditions of their own choosing; here the question is about a 16 GB consumer-grade GPU, with open source models and business use. That is what the bench measures, and it does so in a way that lets someone else repeat the test and find the same number, or notice that it does not add up.

```mermaid
flowchart TD
    D["Experimental design"] --> P["Planner"]
    P --> R["Test run"]
    Y["Approved test policy"] --> R
    R -->|"TLS, internal CA"| A["Separate test environment"]
    A --> K["Document access with permissions"]
    R --> C["Record: configuration, sources, fingerprints"]
    C --> V["Panel of evaluators"]
    C --> W["Whitepaper, supplement, catalogue"]
```

## Design first, measurements after

The experimental design was written before measuring. Anyone who picks the metrics after seeing the results ends up picking the ones that prove them right, even in good faith. From the design a planner derives the tests to run, and an approved test policy is tied to the runtime: that is where it decides what may start.

Every test keeps its own configuration, the sources used and the fingerprints of the files. The tracking also records what is missing, meaning absences and dropouts. An average taken only over the tests that reached the end nearly always looks better than the truth.

I carried out the historical benchmark this all started from with a collaborator. The October 2026 phase, the one described here, I led myself.

## Documents and human judgement

Testing an assistant that answers on documents takes something that serves those documents under the real rules. I built a backend with signed identity, where permissions are applied on the server: whoever queries it receives only what they may see, whatever the client asks for. The link to the test environment, which is separate, runs over TLS with an internal certificate authority.

Speed can be measured with a clock; the quality of an answer cannot. I therefore set up a panel of internal and external evaluators, with pseudonymous collection of their judgements. Its 17 tests pass on Linux.

## What was actually measured

Little, and that should be said before any conclusion. A thermal test with requests in sequence completed 22 of them with no thermal throttling in the samples collected. It says that the card sustains continuous work, one request at a time; it says nothing about several users at once.

There is also a mid-October observation of the same GPU, shared with another service, in which 90 probes of the assistant got an answer. It is not a measurement of the benchmark and the load was not qualified, so the work files it as an observation. The campaign with concurrent load, the one that would answer the initial question, has not been started.

## The documents

The whitepaper is written in LaTeX and stands at version 4.8, with 61 citations. It comes with a supplement and a catalogue of sources with 414 entries. The three documents run to 18, 43 and 47 pages and recompile without unresolved references.

The workstation was migrated to a Linux virtual machine together with its history and materials, checking 3,594 file fingerprints. Which of the two locations is the main one remains to be settled.

## Status in December 2026

The project is paused and not concluded. The last commit is from 2 November. The next documented step is a reproducible test backend; the concurrent campaign is still to be started.
