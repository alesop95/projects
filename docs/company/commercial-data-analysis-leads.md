# Analisi dei dati commerciali da due gestionali e dalla posta, con lead per il CRM

**Settore**: PMI di servizi alle imprese

**Periodo**: 11/2026 - in corso

**Ruolo**: Head of IT, proprietario e revisore, sviluppatore principale con un collega contributore

**Tecnologie**: Python 3.12, DuckDB, Parquet, SQL, Odoo XML-RPC, Microsoft Graph, Docker e MariaDB (copia isolata), Ollama (modello linguistico locale), GPG, pytest, Ubuntu 24.04 su Proxmox VE, SSH

## Due gestionali che non si parlano

I dati commerciali stavano in due gestionali, uno storico e uno in uso, con formati diversi, e in alcune caselle di posta. Nessuno poteva interrogarli insieme per capire quali clienti somigliano a quelli migliori e dove cercarne di nuovi.

## Il percorso dei dati

```mermaid
flowchart TD
    G1["Gestionale in uso"] -->|"XML-RPC, sola lettura"| E["Estrattori Python"]
    G2["Gestionale storico, copia isolata"] --> E
    P["Posta autorizzata"] -->|"Microsoft Graph"| E
    E --> D["DuckDB e Parquet, formato comune"]
    D --> V["Viste SQL"]
    D --> R["Riconciliazione dei clienti"]
    M["Modello linguistico locale"] -->|"propone"| R
    R --> V
    V --> C["Consultazione via tunnel SSH"]
    V --> L["File dei lead con anteprima"]
    L --> T["CRM, istanza di prova"]
```

Tutto gira su un server dedicato da cui i dati non escono: verso le postazioni passano solo aggregati o estratti mirati. Ogni sorgente si legge nel modo che la espone meno. Il client XML-RPC verso il gestionale in uso ammette soltanto metodi di lettura, quindi un errore nel codice non può scrivere un ordine. Lo storico non si interroga dal vivo: arriva da una copia isolata del suo database MariaDB, in un contenitore temporaneo. La posta passa da Microsoft Graph con un certificato, in sola lettura e solo sulle caselle autorizzate dal titolare del trattamento, e resta su un disco cifrato, con un archivio cifrato con GPG.

DuckDB lavora su file, senza un server di database da amministrare, e per interrogazioni analitiche lanciate da poche persone basta. Il codice usa quasi solo la libreria standard di Python più DuckDB.

## Un formato solo

Fra i due gestionali ho scelto come riferimento il formato di quello in uso, e lo storico viene tradotto in quello. Così un solo file di viste SQL serve entrambe le sorgenti per segmenti, gruppi, settori e lead. Con due formati affiancati ogni vista sarebbe esistita in due versioni, da correggere insieme.

Resta da capire quando due anagrafiche sono lo stesso cliente. Le regole di riconciliazione sono dichiarate, e il modello linguistico locale, servito da Ollama, si limita a proporre somiglianze e settori. Sopra la riconciliazione c'è il grafo della storia dei clienti.

L'accesso segue la stessa cautela della raccolta. Ogni colonna ha una regola d'uso in un file di policy e ogni sorgente ha un gruppo di sistema proprio. Dal browser si consulta in sola lettura attraverso un tunnel SSH, con un massimo di 500 righe per volta e un registro delle interrogazioni.

## L'unico passo che scrive

I lead arrivano al CRM con un file d'importazione, già assegnati ai commerciali con le loro attività. Il file ha un'anteprima, perché qui un errore finirebbe nel lavoro di altre persone. L'acquisizione dei contatti segue le regole di protezione dei dati stabilite dal titolare, e il flusso si ferma al lead.

## Chi ha fatto che cosa

Mi sono occupato dell'architettura e delle regole sui dati, degli estrattori, del formato comune, del rilascio, dell'irrobustimento della macchina e del generatore dei lead. Le viste di business sui lead doppi e per settore, gli strumenti di analisi e di ricerca web e parte delle prove sono del team, e passano dalla revisione delle pull request.

Il rilascio parte solo dal ramo principale e scrive sul server il commit e le impronte dei file: si può sempre controllare che cosa sta girando. Le prove sono più di cento e si lanciano con un comando solo, sulla postazione e sul server; i rilasci numerati sono oltre cinquanta. Gli interventi di irrobustimento della macchina stanno in un documento che si aggiorna a ogni passo, ognuno reversibile e verificato.

## Stato a dicembre 2026

Il generatore dei lead è rilasciato, ma finora i lead sono stati caricati solo su un'istanza di prova del gestionale. Nel CRM di produzione entreranno via API, con un utente dedicato, dopo l'evoluzione del gestionale da cui quel passaggio dipende. L'effetto commerciale quindi non è ancora misurabile.
