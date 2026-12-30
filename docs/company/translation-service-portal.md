# Scenia®: portale SaaS multilingua per un servizio di traduzione

!!! tip "Prodotto pubblico e marchio registrato"
    Scenia® è in produzione su [scenia.it](https://scenia.it/) ed è un marchio registrato dell'azienda: a differenza degli altri progetti in questa sezione, il nome del prodotto e l'indirizzo pubblico non sono soggetti ad anonimizzazione. Restano generiche solo le informazioni interne (integrazioni con sistemi terzi, processi) che non compaiono già sul sito pubblico.

**Settore**: azienda di servizi linguistici e traduzione professionale

**Periodo**: 10/2024 - in corso

**Ruolo**: Head of IT del progetto; dal 2026 anche sviluppo, sicurezza, rilascio e decisioni architetturali

**Tecnologie**: Next.js (App Router), React, TypeScript strict, Prisma su MariaDB, Zod, JWT su cookie httpOnly, Tailwind CSS, MJML e SMTP per le email transazionali, upload in streaming, Jest, pnpm workspace, Node.js, PM2, Nginx e systemd su VPS; backend Python FastAPI separato per analisi e stima

## Il percorso di un incarico

Prima del portale il cliente passava da una richiesta manuale. Oggi carica i documenti, riceve una stima in crediti, avvia l'incarico e ne segue lo stato dalla stessa interfaccia. Dietro quella sequenza il portale dialoga con altri sistemi: la gestione dei progetti di traduzione e un backend Python che fa analisi e stima. Un terzo collegamento, quello con il gestionale aziendale, è stato progettato e poi sospeso.

```mermaid
flowchart TD
    C["Cliente nel browser"] --> R["Rotte: validano e autorizzano"]
    R --> S["Servizi: ruoli e visibilità dei dati"]
    A["Composition root, uno per richiesta"] --> S
    S --> D["core: dominio senza framework"]
    S --> I["infra: implementazioni"]
    I --> M["MariaDB via Prisma"]
    I --> T["Gestione progetti di traduzione"]
    I --> E["Backend Python di stima"]
    I -.-> G["Gestionale: sospeso"]
```

## Come è fatto

Il portale è un prodotto di squadra, e l'architettura a livelli descritta qui è quella del team. Il dominio sta in `core` e non conosce Next.js; le implementazioni verso il database e i servizi esterni stanno in `infra`; le rotte in `app` validano l'ingresso, autorizzano e chiamano un servizio. Un solo composition root assembla i servizi a ogni richiesta e crea le integrazioni lente soltanto quando qualcuno le usa, così una pagina che legge dal database non aspetta il collegamento con un sistema esterno.

I ruoli sono cinque, dal cliente al super-amministratore, e le regole su chi vede che cosa stanno nel livello di servizio. La posizione conta: lo stesso dato si raggiunge da più rotte, e una regola ripetuta in ciascuna prima o poi diverge. Clienti privati, aziende e team sono ricondotti a un unico concetto, il «consumer», che possiede crediti prepagati di due tipi. Chi scrive la fatturazione lavora quindi su una sola entità e non su tre casi.

## L'integrazione con il gestionale, progettata e sospesa

Fra maggio e luglio 2026 ho esteso al gestionale lo schema a porte e adattatori già presente e ho deciso le regole di dominio, ciascuna registrata in un ADR. I crediti si scalano all'utente che avvia l'incarico, mentre la fattura va alla sua azienda. L'ordine di vendita nasce solo per i servizi premium, e nasce in bozza. Una guardia impedisce di avviare due volte lo stesso incarico, e l'annullo restituisce i crediti. Il riferimento dell'ordine sta sulle transazioni di credito già esistenti, senza un'entità nuova da tenere allineata.

Quel codice non è mai andato in produzione. È stato ritirato dall'ambiente di collaudo e ho scelto di tenerlo sospeso finché il modello di fatturazione non è consolidato: collegare un gestionale a regole che stanno ancora cambiando significa riscrivere l'integrazione a ogni cambiamento.

## La stima e l'accesso al backend

L'analisi preliminare di un progetto lavora sul documento sorgente, che è lo stesso per tutte le lingue di arrivo. Ho quindi fissato la regola che si faccia una volta sola per progetto, e l'ho legata a prove che confrontano il risultato del calcolo con il foglio di logica usato in azienda. Il foglio resta il riferimento, il codice deve dare gli stessi numeri.

Sul backend Python ho progettato il controllo d'accesso come middleware globale. Una rotta aggiunta domani è coperta senza che chi la scrive debba ricordarsene, cosa che un controllo dichiarato rotta per rotta non dà. I token sono separati per le chiamate del portale, per le callback e per gli aggiornamenti di avanzamento, ognuno con il proprio ambito.

## Esercizio, rilascio e documentazione

Il portale gira su una VPS con Nginx, PM2 e systemd. Da ottobre 2026 mi occupo della sua manutenzione in produzione: controlli d'accesso, limiti di frequenza, aggiornamento delle dipendenze. Il rilascio segue una procedura ripetibile, con sonde in sola lettura che fotografano lo stato del server prima e dopo; siccome non scrivono nulla, si possono lanciare anche senza un rilascio in corso.

Ho introdotto nel progetto un sistema di documentazione versionato insieme al codice, fatto di ADR, schede tecniche e memoria di lavoro. Ne fa parte una scheda degli obblighi esterni, che collega le parti del prodotto all'AI Act, a ISO/IEC 42001 e a NIS2.

## Stato a dicembre 2026

Il portale è in produzione su [scenia.it](https://scenia.it/). Il mio lavoro riguarda soprattutto sicurezza, manutenzione e rilascio. L'integrazione con il gestionale resta sospesa e non ha una data di ripresa.
