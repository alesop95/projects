# Scenia®: portale SaaS multilingua per un servizio di traduzione

!!! tip "Prodotto pubblico e marchio registrato"
    Scenia® è in produzione su [scenia.it](https://scenia.it/) ed è un marchio registrato dell'azienda: a differenza degli altri progetti in questa sezione, il nome del prodotto e l'indirizzo pubblico non sono soggetti ad anonimizzazione. Restano generiche solo le informazioni interne (integrazioni con sistemi terzi, processi) che non compaiono già sul sito pubblico.

**Settore**: azienda di servizi linguistici e traduzione professionale

**Periodo**: 10/2024 - in corso

**Ruolo**: IT Manager del progetto; dal 2026 anche sviluppo, sicurezza, rilascio e decisioni architetturali

**Tecnologie**: Next.js (App Router), React, TypeScript strict, Prisma su MariaDB, Zod, JWT su cookie httpOnly, Tailwind CSS, MJML e SMTP per le email transazionali, upload in streaming, Jest, pnpm workspace, Node.js, PM2, Nginx e systemd su VPS; backend Python FastAPI separato per analisi e stima

## Contesto

Il servizio di traduzione rivolto ai clienti aveva bisogno di un portale SaaS proprio: il cliente carica i documenti, riceve una stima in crediti, avvia l'incarico e ne segue lo stato, senza passare da una richiesta manuale. Il portale dialoga con il sistema di gestione dei progetti di traduzione, con un backend di analisi e stima e con il gestionale aziendale.

## Come è fatto

Il portale è un prodotto di squadra. L'impianto applicativo è del resto del team, che scrive la maggior parte del codice: un'architettura a livelli orientata al dominio, con il dominio indipendente dal framework (`core`), le implementazioni verso database e servizi esterni (`infra`) e rotte sottili che si limitano a validare, autorizzare e chiamare un servizio (`app`). Un composition root unico assembla i servizi per ogni richiesta e istanzia in modo lazy le integrazioni lente. Le regole di visibilità dei dati stanno nel livello di servizio e non nelle rotte, con cinque ruoli, dal cliente al super-amministratore. Il concetto di "consumer" unifica clienti privati, aziende e team, e la fatturazione funziona a crediti prepagati di due tipi.

## Il mio contributo

Seguo il progetto come IT Manager dal suo avvio. Dal 2026 lavoro anche sul codice e sulle scelte di progetto, in cinque aree.

**Integrazione con il gestionale (2026-05 - 2026-07).** Ho esteso lo schema a porte e adattatori introdotto per il gestionale e ho preso le decisioni di dominio che lo reggono, ciascuna registrata come ADR: l'addebito dei crediti sull'utente con la fatturazione sull'azienda, l'ordine di vendita solo per i servizi premium e in bozza, la guardia contro il doppio avvio di un incarico e l'annullo con rimborso, il tracciamento del riferimento d'ordine sulle transazioni di credito senza entità nuove. L'integrazione non è mai andata in produzione: dopo il ritiro dall'ambiente di collaudo l'ho sospesa con una decisione esplicita, perché il modello di fatturazione andava prima consolidato.

**Calcolo e integrazione con il backend di stima.** Ho fissato la regola per cui l'analisi preliminare di un progetto si fa una volta sola sul sorgente e non a ogni lingua, con le prove che confrontano il calcolo con il foglio di logica aziendale. Sul backend Python ho progettato il controllo d'accesso come middleware globale, così che ogni richiesta in ingresso passi da un unico punto, e ho separato i token per chiamate, callback e avanzamento, ognuno con il proprio ambito.

**Sicurezza e manutenzione in produzione (2026-10 - oggi).** Lavoro sulla sicurezza e sulla manutenzione in produzione: controlli d'accesso, limiti di frequenza, aggiornamento delle dipendenze, rilascio ripetibile.

**Rilascio.** Un rilascio ripetibile, con sonde in sola lettura che verificano lo stato del server prima e dopo.

**Governo del progetto.** Ho introdotto il sistema di documentazione con ADR, schede tecniche e memoria versionata, poi adottato dal team, e la scheda degli obblighi esterni che collega il prodotto all'AI Act, a ISO/IEC 42001 e a NIS2.

## Risultato

Un portale self-service in produzione su [scenia.it](https://scenia.it/), con cui i clienti aziendali caricano i documenti, ricevono una stima in crediti e avviano l'incarico. Oggi il mio lavoro sul prodotto è soprattutto di sicurezza, manutenzione e rilascio; l'integrazione con il gestionale resta sospesa.
