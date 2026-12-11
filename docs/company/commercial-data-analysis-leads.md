# Analisi dei dati commerciali da due gestionali e dalla posta, con lead per il CRM

**Settore**: PMI di servizi alle imprese

**Periodo**: 11/2026 - in corso

**Ruolo**: IT Manager, proprietario e revisore, sviluppatore principale con un collega contributore

**Tecnologie**: Python 3.12, DuckDB, Parquet, SQL, Odoo XML-RPC, Microsoft Graph, Docker e MariaDB (copia isolata), Ollama (modello linguistico locale), GPG, pytest, Ubuntu 24.04 su Proxmox VE, SSH

## Contesto

I dati commerciali stavano in due gestionali, uno storico e uno in uso, con formati diversi, e in alcune caselle di posta. Nessuno poteva interrogarli insieme per capire quali clienti somigliano a quelli migliori e dove cercarne di nuovi.

## Cosa è stato fatto

Una pipeline ETL su un server dedicato, da cui i dati non escono: verso le postazioni passano solo aggregati o estratti mirati. Gli estrattori leggono il gestionale in uso via XML-RPC, con un client che ammette soltanto metodi di lettura, e la posta via Microsoft Graph con certificato, in sola lettura e solo sulle caselle autorizzate dal titolare del trattamento, mentre lo storico arriva da una copia isolata del suo database, ospitata in un contenitore temporaneo; tutto confluisce in DuckDB e Parquet, con la posta su disco cifrato e un archivio cifrato con GPG. Il gestionale storico è reso omogeneo nel formato di quello in uso, e un solo file di viste SQL serve entrambe le sorgenti per segmenti, gruppi, settori e lead. Ogni colonna ha una regola d'uso dichiarata in un file di policy, ogni sorgente ha un gruppo di sistema proprio, e la consultazione da browser, che passa da un tunnel SSH, è in sola lettura, limitata a 500 righe e con un registro delle interrogazioni.

Sopra stanno la riconciliazione dei clienti fra le due sorgenti, con regole dichiarate e un modello linguistico locale che si limita a proporre somiglianze e settori, e il grafo della storia dei clienti. Le viste di business sui lead doppi e per settore, gli strumenti di analisi e di ricerca web e parte delle prove sono del team, e passano dalla revisione delle pull request. Io mi sono occupato dell'architettura e delle regole sui dati, degli estrattori, del formato comune, del rilascio, dell'irrobustimento della macchina e del generatore dei lead.

L'ultimo passo non è in sola lettura: un file d'importazione con anteprima porta i lead nel CRM, già assegnati ai commerciali con le loro attività. L'acquisizione dei contatti segue le regole di protezione dei dati stabilite dal titolare e il flusso si ferma al lead nel CRM. Il rilascio parte solo dal ramo principale, con le impronte dei file e il commit scritto sul server; la macchina ha una base di sicurezza misurata e un documento vivo che registra gli interventi di irrobustimento, ognuno reversibile e verificato.

## Risultato

Il codice usa quasi solo la libreria standard di Python più DuckDB, e le prove, più di cento, girano con un comando solo sulla postazione e sul server; i rilasci numerati sulla macchina sono oltre cinquanta. Il generatore dei lead è rilasciato ma i lead sono stati caricati finora solo su un'istanza di prova del gestionale, non nel CRM di produzione: il passaggio alla produzione dipende dalla evoluzione del gestionale, dopo la quale i lead entreranno via API con un utente dedicato.
