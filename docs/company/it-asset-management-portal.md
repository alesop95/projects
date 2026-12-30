# Portale di gestione asset IT e conformità ISO/IEC 27001

**Settore**: PMI di servizi alle imprese

**Periodo**: 06/2026 - in corso

**Ruolo**: Head of IT, product owner e sviluppatore full-stack

**Tecnologie**: Node.js e Fastify, React e Vite, TypeScript strict, PostgreSQL con Drizzle ORM, Redis e BullMQ, Keycloak, Caddy, Zod, Vitest e Playwright, Docker

## Perché un'applicazione e non un foglio

L'attuazione della ISO/IEC 27001:2022 chiede un inventario degli asset IT aggiornato, un ciclo di vita tracciabile per ciascuno, una gestione ordinata di incidenti e vulnerabilità, revisioni periodiche e un collegamento ai controlli dello standard. Tutto questo può stare in un foglio di calcolo, ma il foglio conserva l'ultimo valore scritto e non chi l'ha cambiato, quando e da che cosa. Il collegamento ai controlli, poi, resta un lavoro manuale da rifare a ogni revisione.

## Come è fatto

```mermaid
flowchart TD
    B["Browser"] --> C["Caddy"]
    C --> W["Applicazione React"]
    C --> A["API Fastify"]
    W -->|"accesso"| K["Keycloak"]
    A -->|"verifica identità"| K
    A --> P["PostgreSQL via Drizzle"]
    A --> Q["Code BullMQ su Redis"]
    P --> R["Registro di audit con catena hash"]
```

Ho progettato e sviluppato il portale come product owner e sviluppatore full-stack. Frontend e backend sono in TypeScript in modalità strict, ma i tipi di TypeScript spariscono alla compilazione: su ciò che arriva dalla rete non dicono niente. Per questo il backend Fastify valida ogni input a runtime, con Zod. Drizzle porta la stessa disciplina sul database, con lo schema PostgreSQL descritto in codice tipizzato. L'autenticazione sta fuori dall'applicazione, su Keycloak, e il portale non gestisce password proprie.

## Sette stati e un registro che si può solo allungare

Ogni asset attraversa un ciclo di vita a sette stati, da pianificato a eliminato, e ogni transizione viene registrata. Accanto all'inventario stanno incidenti, vulnerabilità, calendario delle revisioni periodiche e mapping verso i 93 controlli dell'Annex A.

Il registro di audit accetta soltanto aggiunte. Ogni voce è legata alla precedente da un hash, e la catena è firmata. Chi modificasse una riga vecchia direttamente nel database romperebbe la catena da quel punto in avanti; la firma serve perché, senza, gli hash si potrebbero ricalcolare. È una distinzione da tenere presente: il meccanismo rende l'alterazione rilevabile, non la impedisce.

I flussi critici hanno prove unitarie e di integrazione, e prove end-to-end con Playwright.

## Stato a dicembre 2026

Il portale è un pilota interno sulla rete aziendale e non è esposto all'esterno. L'obiettivo è ridurre il lavoro di preparazione agli audit; l'effetto non è ancora stato misurato.
