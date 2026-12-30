# Internal generative artificial intelligence platform

**Sector**: SME providing business services

**Period**: 03/2025 - ongoing

**Role**: Head of IT, full-stack developer, R&D

**Technologies**: Ollama with open-source models on a GPU shared with other internal services, RAG with Qdrant and bge-m3 embeddings, n8n for workflow orchestration, Node.js backend, React frontend, Nginx as reverse proxy, Docker Compose, authentication through the company identity provider (SSO), Model Context Protocol (MCP) in the test environment

## The starting question

The company wanted an assistant that could answer questions on its own documentation without handing it to an external artificial intelligence service. The technical question was narrower: is a single GPU, on an internal machine, enough to serve a business application with acceptable waiting times?

```mermaid
flowchart TD
    U["Employee"] --> N["Nginx"]
    N --> F["React frontend"]
    N --> B["Node.js backend"]
    B --> I["External identity service"]
    B --> W["n8n agent"]
    W --> V["bge-m3 embedding"]
    W --> O["Ollama on a shared GPU"]
    V --> Q["Qdrant: document passages"]
    A["PDFs uploaded by administrators"] --> X["Indexing flow"]
    X --> V
```

## From the CPU to the rewrite

The first version, started in 2025, put together n8n, a local vector database and a model running on CPU. With the larger models the wait was long.

In 2026 the application was rewritten: Node.js backend, React frontend, Qdrant for the vectors, all in containers with Docker Compose behind Nginx. Inference moved off the application machine and is handled by Ollama, on another host of the internal network that has a GPU. Keeping the two apart has a practical advantage: the model, or the card, can be changed without touching the application. It also has a cost, because that GPU serves other internal services too, and how fast an answer comes back depends on what they are doing.

n8n stayed, with a more precise job. The backend deals with access and the interface, while the steps between search and model live in a workflow that can be opened and read like a diagram.

## What happens to a question

The question becomes a vector through bge-m3. Qdrant returns the passages of the documentation closest to it, and an n8n agent passes them to the model together with the question, so the answer starts from company texts. A second flow feeds the archive: administrators upload PDFs and the flow indexes them with the same embedding model. Using a different one at each end would make the vectors impossible to compare, and changing it means indexing everything again.

An architecture like this answers only as well as it searches. If the right passage does not come back from Qdrant, the model has no way of knowing, and a larger model does not fix it.

## What stays inside the network

Inference and the document archive are on the internal network. Sign-in is not: users log in with their company identity, which is managed by an external service. That is why I do not describe the platform as fully local. Documents and questions stay inside, authentication goes outside.

## Tools by department, still on trial

A separate test environment holds an MCP server, MCP being the protocol through which a model calls external tools. It exposes to each department only the tools that concern it, and the first use case is drafting sales emails. The filter sits in the server and not in the instructions given to the model, because a model can be talked into ignoring an instruction, whereas it cannot call a tool it never receives. That environment is switched off today and none of this is part of production.

## Status in December 2026

The chat over company documents is in production. The initial question has a partial answer: the service runs on a single shared GPU, but its behaviour under many simultaneous requests has not been measured. The comparison between CPU and GPU and across model sizes became a project of its own, with a whitepaper in preparation, described on the [benchmark](local-llm-benchmark.md) page.
