# Analisi dei dati commerciali da due gestionali e dalla posta, con lead nel CRM

**Settore**: azienda di servizi linguistici e traduzione professionale

**Periodo**: 11/2026 - in corso

**Ruolo**: IT Manager, sviluppatore principale, con un collega

**Tecnologie**: Python 3.12, DuckDB, Parquet, SQL, Odoo XML-RPC, Microsoft Graph, Ubuntu 24.04, SSH

## Contesto

I dati commerciali stavano in due gestionali, uno storico e uno in uso, con formati diversi, e in alcune caselle di posta. Nessuno poteva interrogarli insieme per capire quali clienti somigliano a quelli migliori e dove cercarne di nuovi.

## Cosa è stato fatto

Una pipeline ETL su un server dedicato, da cui i dati non escono. Gli estrattori leggono il gestionale in uso via XML-RPC e la posta via Microsoft Graph con certificato, in sola lettura e solo sulle caselle autorizzate dal titolare, mentre lo storico arriva da una copia isolata del suo database; tutto confluisce in DuckDB e Parquet, con la posta su disco cifrato. Il gestionale storico è reso omogeneo nel formato di quello in uso, e un solo file di viste SQL serve entrambe le sorgenti per segmenti, gruppi, settori e lead. Sopra stanno la riconciliazione dei clienti fra le due sorgenti, un modello linguistico locale per somiglianza e settori, e l'ultimo passo, che non è in sola lettura: un file d'importazione che porta i lead nel CRM, già assegnati ai commerciali con le loro attività. La consultazione passa da SSH con la chiave personale di ciascuno, il rilascio dal ramo principale porta le impronte dei file e il commit sul server, e il lavoro in due passa da revisioni con pull request.

## Risultato

Il codice usa solo la libreria standard di Python più DuckDB, e le prove girano con un comando solo sulla postazione e sul server. Il progetto produce lead già caricati e assegnati nel CRM.
