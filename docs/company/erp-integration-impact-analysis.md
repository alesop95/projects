# Analisi d'impatto e integrazioni sul gestionale aziendale

**Settore**: PMI di servizi alle imprese

**Periodo**: 05/2025 - in corso

**Ruolo**: Head of IT, referente tecnico verso il fornitore di sviluppo, analista del codice e sviluppatore dell'integrazione

**Tecnologie**: gestionale ERP open source (Python, XML-RPC, JSON-RPC (studio)), Node.js, Express, React con Vite, TypeScript, Docker Compose, PostgreSQL, Git, SIP e WebRTC (studio)

## Di chi è il codice

Il gestionale aziendale è personalizzato da un fornitore esterno di sviluppo, che gestisce anche l'istanza e il suo ambiente. A me spetta capire che cosa fa il codice delle personalizzazioni prima che qualcuno lo tocchi, collegare al gestionale gli altri sistemi dell'azienda e guidare il fornitore con richieste precise. In questo periodo si valuta anche un aggiornamento, e ogni personalizzazione è una cosa da ritrovare e giudicare prima di decidere.

## Dal termine alla riga di codice

Una domanda sul gestionale arriva quasi sempre come una parola: un campo, una regola, una voce che un utente vede e un altro no. In un ERP modulare quella parola può comparire nella definizione del dato, in un metodo che la ricalcola, in una regola di accesso e in una vista, e chi guarda solo il primo punto sottovaluta la modifica. Per questo gli strumenti che ho scritto partono dal termine e cercano tutte le occorrenze nei sorgenti, scaricati da fonti versionate.

```mermaid
flowchart TD
    A["Sorgenti versionati"] --> B["Copia di analisi in sola lettura"]
    Q["Termine da cercare"] --> C["Mappa delle occorrenze"]
    B --> C
    C --> D["File, riga e commit introduttivo"]
    D --> E["Pagina per livelli: dati, logica, sicurezza, interfaccia"]
    E --> F["Richiesta al fornitore"]
    F --> G["Ambiente di test"]
    G -->|"solo su richiesta esplicita"| H["Produzione"]
```

Ogni occorrenza porta un link permanente a file, riga e commit che l'ha introdotta. Un link al ramo corrente punterebbe a una riga diversa dopo il primo aggiornamento; ancorato al commit, il riferimento resta quello che ho letto. Le pagine non contengono nomi di persone, di clienti o del fornitore, così posso condividerle con lui senza doverle riscrivere.

Tra fine novembre e l'11 dicembre 2026 ho usato il metodo per una serie di ricerche: fra le altre, le personalizzazioni contabili e di fatturazione, le sequenze di fine anno e gli effetti del nuovo Testo unico IVA e della fatturazione elettronica sui flussi aziendali.

## Il prototipo con il portale di traduzione

Il secondo filone collega al gestionale un portale SaaS di traduzione. Un front-end React in TypeScript parla con un piccolo servizio Node.js con Express, che espone due endpoint: il primo restituisce i metadati, cioè anagrafiche e prodotti letti dal gestionale, il secondo convalida i dati ricevuti e crea l'ordine di vendita.

L'alternativa era aggiungere controller personalizzati dentro il gestionale. In una riunione di marzo 2026 si è scelto di usare le API standard con un utente dedicato: chi chiama resta soggetto ai permessi che il gestionale applica a quell'utente, e non si aggiunge altro codice da mantenere a ogni aggiornamento. Il costo sta fuori, in un servizio in più da far girare. Il codice è un prototipo, dichiarato non adatto alla produzione. Oggi usa XML-RPC. La raccomandazione iniziale era passare a JSON-RPC, ma il produttore ha annunciato il ritiro di entrambi i protocolli: prima di riprendere il prototipo va scelta l'interfaccia che li sostituisce.

## Gli studi e il rapporto col fornitore

Per la telefonia cloud ho confrontato due scenari, SIP e WebRTC oppure un trunk SIP con il centralino del fornitore, e ho studiato come portare avvisi e inventari di una piattaforma RMM nei ticket del gestionale. Sono studi, senza codice. Verso il fornitore di sviluppo ho gestito preventivi, dettaglio delle lavorazioni, ticket di allineamento dell'istanza di test e documenti di analisi dei flussi.

## Stato a dicembre 2026

Il metodo di analisi è in uso. L'integrazione col portale è ferma al prototipo, telefonia e piattaforma RMM al livello di studio, e l'aggiornamento del gestionale è ancora in valutazione.
