# Backend di integrazione per un servizio di traduzione

**Settore**: PMI di servizi alle imprese

**Periodo**: 11/2025 - in corso

**Ruolo**: IT Manager, creazione del repository, revisione di sicurezza, autenticazione degli endpoint e correzioni sul calcolo dei crediti

**Tecnologie**: Python, FastAPI, SQLite come archivio dello stato dei progetti, parsing di report Excel e di file bilingui XLIFF, firma HMAC dei webhook, pytest, integrazione con un sistema di gestione progetti di traduzione di terze parti, un motore di traduzione automatica basato su intelligenza artificiale e un meccanismo di ripiego configurabile per i segmenti non restituiti

## Contesto

Il servizio di traduzione rivolto ai clienti si appoggia a un sistema di gestione progetti di terze parti per l'assegnazione del lavoro e a un motore di traduzione automatica per la prima bozza. I due sistemi non comunicano nativamente nel flusso richiesto dall'azienda: serviva un livello di integrazione che collegasse il portale clienti a entrambi, calcolasse i preventivi e coprisse i casi in cui il motore principale non restituisce una traduzione.

## Cosa è stato fatto

Backend REST in Python/FastAPI che collega il portale clienti al sistema di gestione progetti e al motore di traduzione. Il flusso è diviso in tre chiamate indipendenti. La prima crea un progetto di sola analisi, ne legge il report e calcola il preventivo in crediti; la seconda crea il progetto di traduzione vero e proprio; la terza avvia in background l'esportazione dei file bilingui, fa tradurre dal motore AI i soli segmenti mancanti, ricorre a un meccanismo di ripiego configurabile per quelli che il motore non restituisce, reimporta i file e chiude i task, lasciando al project manager la revisione quando il cliente ha scelto servizi aggiuntivi. Per questi progetti il completamento è differito: arriva da un webhook firmato e da un controllo periodico che sopravvive ai riavvii del servizio.

Il backend è un lavoro di squadra. Il mio contributo: creazione del repository, revisione di sicurezza e pulizia, correzione del calcolo dei crediti, autenticazione degli endpoint e verifica dei webhook.
## Risultato

Il passaggio fra portale, gestione progetti e motore di traduzione è automatico dal preventivo alla consegna della prima bozza, con intervento umano solo dove il servizio lo prevede, cioè la revisione dei progetti con servizi aggiuntivi. La suite di test del servizio contava 164 test verdi al 13 agosto 2026 (21 file di test, chiamate esterne simulate); al 2 dicembre 2026, su un ramo di sviluppo, ne contava 1570.
