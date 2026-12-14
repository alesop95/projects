# Analisi d'impatto e integrazioni sul gestionale aziendale

**Settore**: PMI di servizi alle imprese

**Periodo**: 05/2025 - in corso

**Ruolo**: IT Manager, referente tecnico verso il fornitore di sviluppo, analista del codice e sviluppatore dell'integrazione

**Tecnologie**: gestionale ERP open source (Python, XML-RPC, JSON-RPC (studio)), Node.js, Express, React con Vite, TypeScript, Docker Compose, PostgreSQL, Git, SIP e WebRTC (studio)

## Contesto

Il gestionale aziendale è personalizzato da un fornitore esterno di sviluppo e si valuta un aggiornamento. L'istanza e il suo ambiente sono del fornitore; a me spetta capire che cosa fa il codice delle personalizzazioni prima di toccarlo, collegare al gestionale gli altri sistemi dell'azienda e guidare il fornitore con richieste precise.

## Cosa è stato fatto

Ho costruito un metodo ripetibile per l'analisi d'impatto del codice dell'istanza: strumenti miei scaricano i sorgenti da fonti versionate, mappano ogni occorrenza di un termine con un link permanente a file, riga e commit introduttivo, e generano pagine con le sezioni per livelli, cioè dati, logica, sicurezza e interfaccia. Gli strumenti lavorano in sola lettura per impostazione, e ogni prova passa prima da un ambiente di test, con il passaggio alla produzione solo su richiesta esplicita. Tra fine novembre e l'11 dicembre 2026 ho condotto una serie di ricerche, fra cui personalizzazioni contabili e di fatturazione, sequenze di fine anno ed effetti del nuovo Testo unico IVA e della fatturazione elettronica sui flussi aziendali. Le pagine non contengono nomi di persone, di clienti o del fornitore, così da poterle condividere con lui.

Ho sviluppato l'integrazione di un portale SaaS di traduzione con il gestionale: un piccolo servizio Node.js con Express e un front-end React in TypeScript che legge dal gestionale anagrafiche e prodotti, convalida i dati e crea gli ordini di vendita, con due endpoint, uno per i metadati e uno per la creazione. La scelta, presa in una riunione di marzo 2026, è di usare le API standard con un utente dedicato, senza controller personalizzati, per restare dentro il modello di sicurezza del gestionale. Il codice è un prototipo dichiarato non adatto alla produzione. La raccomandazione è passare a JSON-RPC.

Ho inoltre valutato l'integrazione con la telefonia cloud, confrontando due scenari (SIP e WebRTC, e un trunk SIP con il centralino del fornitore), e studiato come portare avvisi e inventari di una piattaforma RMM nei ticket del gestionale. Verso il fornitore ho gestito preventivi, dettaglio delle lavorazioni, ticket di allineamento dell'istanza di test e i documenti di analisi dei flussi.

## Risultato

Le modifiche all'istanza si valutano su una mappa del codice con riferimenti verificabili invece che a memoria, e il fornitore riceve analisi che può usare. L'integrazione col portale è un prototipo, il lavoro sulla telefonia e sulla piattaforma RMM è a livello di studio, e l'aggiornamento del gestionale è ancora in valutazione.
