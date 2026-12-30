# Piattaforma interna di intelligenza artificiale generativa

**Settore**: PMI di servizi alle imprese

**Periodo**: 03/2025 - in corso

**Ruolo**: Head of IT, sviluppatore full-stack, R&D

**Tecnologie**: Ollama con modelli open source su GPU condivisa con altri servizi interni, RAG con Qdrant ed embedding bge-m3, n8n per l'orchestrazione dei workflow, backend Node.js, frontend React, Nginx come reverse proxy, Docker Compose, autenticazione con l'identità aziendale (SSO), Model Context Protocol (MCP) nell'ambiente di test

## La domanda di partenza

L'azienda voleva un assistente che rispondesse sulla propria documentazione senza consegnarla a un servizio di intelligenza artificiale esterno. La domanda tecnica era più stretta: una sola GPU, su una macchina interna, basta a servire un'applicazione aziendale con tempi di attesa accettabili?

```mermaid
flowchart TD
    U["Dipendente"] --> N["Nginx"]
    N --> F["Frontend React"]
    N --> B["Backend Node.js"]
    B --> I["Servizio di identità esterno"]
    B --> W["Agente n8n"]
    W --> V["Embedding bge-m3"]
    W --> O["Ollama su GPU condivisa"]
    V --> Q["Qdrant: passaggi dei documenti"]
    A["PDF caricati dagli amministratori"] --> X["Flusso di indicizzazione"]
    X --> V
```

## Dalla CPU alla riscrittura

La prima versione, avviata nel 2025, metteva insieme n8n, un database vettoriale locale e un modello eseguito su CPU. Con i modelli più grandi l'attesa era lunga.

Nel 2026 l'applicazione è stata riscritta: backend Node.js, frontend React, Qdrant per i vettori, tutto in container con Docker Compose dietro Nginx. L'inferenza è uscita dalla macchina dell'applicazione ed è affidata a Ollama, su un altro host della rete interna che ha una GPU. Separare le due cose ha un vantaggio pratico: si cambia il modello, o la scheda, senza toccare l'applicazione. Ha anche un costo, perché quella GPU serve pure altri servizi interni e la velocità di una risposta dipende da che cosa stanno facendo loro.

n8n è rimasto, con un compito più preciso. Il backend si occupa di accessi e interfaccia, mentre i passaggi fra ricerca e modello stanno in un workflow che si apre e si legge come uno schema.

## Che cosa succede a una domanda

La domanda diventa un vettore con bge-m3. Qdrant restituisce i passaggi della documentazione che le somigliano di più, e un agente n8n li passa al modello insieme alla domanda, così la risposta parte dai testi aziendali. Un secondo flusso alimenta l'archivio: gli amministratori caricano i PDF e il flusso li indicizza con lo stesso modello di embedding. Usarne uno diverso ai due capi renderebbe i vettori inconfrontabili, e cambiarlo obbliga a indicizzare di nuovo tutto.

Un'architettura del genere risponde bene quanto bene cerca. Se il passaggio giusto non arriva da Qdrant, il modello non ha modo di saperlo, e un modello più grande non rimedia.

## Che cosa resta dentro la rete

Inferenza e archivio dei documenti sono sulla rete interna. L'accesso no: gli utenti entrano con l'identità aziendale, che è gestita da un servizio esterno. Per questo non descrivo la piattaforma come interamente locale. I documenti e le domande restano dentro, l'autenticazione passa fuori.

## Gli strumenti per reparto, ancora in prova

In un ambiente di test separato c'è un server MCP, il protocollo con cui un modello richiama strumenti esterni. Espone a ciascun reparto soltanto gli strumenti che gli competono, e il primo caso d'uso è la preparazione di bozze di email commerciali. Il filtro sta nel server e non nelle istruzioni date al modello, perché un modello si può convincere a ignorare un'istruzione, mentre non può chiamare uno strumento che non riceve. Oggi quell'ambiente è spento e niente di tutto questo fa parte della produzione.

## Stato a dicembre 2026

La chat sui documenti aziendali è in produzione. Alla domanda iniziale la risposta è parziale: il servizio gira su una sola GPU condivisa, ma il comportamento con molte richieste insieme non è stato misurato. Il confronto fra CPU e GPU e fra modelli di taglia diversa è diventato un progetto a parte, con un whitepaper in preparazione, descritto nella pagina del [benchmark](local-llm-benchmark.md).
