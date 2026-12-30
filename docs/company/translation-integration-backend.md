# Backend di integrazione per un servizio di traduzione

**Settore**: PMI di servizi alle imprese

**Periodo**: 11/2025 - in corso

**Ruolo**: Head of IT, creazione del repository, revisione di sicurezza, autenticazione degli endpoint e correzioni sul calcolo dei crediti

**Tecnologie**: Python, FastAPI, SQLite come archivio dello stato dei progetti, parsing di report Excel e di file bilingui XLIFF, firma HMAC dei webhook, pytest, integrazione con un sistema di gestione progetti di traduzione di terze parti, un motore di traduzione automatica basato su intelligenza artificiale e un meccanismo di ripiego configurabile per i segmenti non restituiti

## Due sistemi che non si parlano

Il servizio di traduzione poggia su un sistema di gestione progetti, che assegna il lavoro e tiene i file, e su un motore di traduzione automatica che produce la prima bozza. Sono prodotti di terze parti e nessuno dei due conosce l'altro, almeno non nel flusso che serviva all'azienda. Questo backend REST in Python e FastAPI sta in mezzo: riceve le richieste del portale clienti, calcola il preventivo in crediti, pilota entrambi e gestisce il caso in cui il motore lascia dei segmenti senza traduzione.

```mermaid
flowchart TD
    P["Portale clienti"] --> A["1. Analisi e preventivo in crediti"]
    P --> B["2. Creazione del progetto"]
    P --> C["3. Traduzione in background"]
    A --> G["Sistema di gestione progetti"]
    B --> G
    C -->|"file bilingui"| G
    C --> M["Motore di traduzione AI"]
    M -->|"segmenti non restituiti"| F["Ripiego configurabile"]
    G -->|"webhook firmato"| H["Completamento differito"]
    V["Controllo periodico"] --> H
    H --> S["Stato dei progetti in SQLite"]
```

## Tre chiamate separate

La prima chiamata crea un progetto di sola analisi, legge il report Excel che ne esce e lo traduce in un preventivo. La seconda crea il progetto di traduzione vero e proprio. La terza avvia il lavoro. La divisione segue quello che fa il cliente: fra il preventivo e l'avvio c'è una sua decisione, che può arrivare dopo un minuto o non arrivare mai, e una chiamata unica dovrebbe restare appesa ad aspettarla.

La terza è l'unica lunga, quindi gira in background. Esporta i file bilingui XLIFF e manda al motore soltanto i segmenti ancora vuoti, perché quelli già tradotti hanno un testo che non va né pagato né sovrascritto. I segmenti che il motore non restituisce passano a un meccanismo di ripiego configurabile. Poi i file vengono reimportati e i task si chiudono.

Se il cliente ha scelto servizi aggiuntivi, il flusso si ferma prima: la bozza resta al project manager per la revisione.

## Quando il lavoro finisce fuori dal servizio

Per i progetti con revisione umana il backend non può sapere da sé quando il lavoro è concluso. Lo apprende per due strade. La prima è un webhook del sistema di gestione progetti, firmato con HMAC, che il backend verifica prima di dargli credito. La seconda è un controllo periodico che interroga lo stato e riprende da dove era rimasto anche dopo un riavvio del servizio.

Le due strade si coprono a vicenda. Il webhook arriva subito ma si può perdere, per esempio se il servizio è fermo in quel momento; il controllo periodico arriva in ritardo ma arriva. Ciò che rende possibile la ripresa è lo stato dei progetti, che sta su SQLite e non nella memoria del processo.

## La mia parte

Il backend è un lavoro di squadra. Io ho creato il repository e ne ho curato la revisione di sicurezza e la pulizia. Ho corretto il calcolo dei crediti, che è il punto in cui un errore di logica diventa una cifra sbagliata sul preventivo di qualcuno. Ho lavorato all'autenticazione degli endpoint e alla verifica dei webhook.

## Come si prova

La suite è in pytest e simula le chiamate ai sistemi esterni, così gira senza rete e senza consumare traduzioni. Contava 164 test verdi il 13 agosto 2026, in 21 file; il 2 dicembre, su un ramo di sviluppo, ne contava 1570. Il secondo numero descrive quel ramo e non la versione in esercizio. Il limite delle chiamate simulate è noto: provano che il backend reagisce bene alle risposte previste, mentre un cambiamento nel comportamento di un fornitore si vede solo provando contro il sistema vero.

## Stato a dicembre 2026

Il passaggio fra portale, gestione progetti e motore è automatico dal preventivo alla prima bozza. Le persone intervengono dove il servizio lo prevede, cioè nella revisione dei progetti con servizi aggiuntivi. Lo sviluppo è in corso.
