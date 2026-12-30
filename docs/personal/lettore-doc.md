# lettore-doc

Pipeline che ricava da documentazione locale un archivio Obsidian privato e prove anonime di competenza.

- **Repository**: [alesop95/lettore-doc](https://github.com/alesop95/lettore-doc)
- **Tecnologie**: Python, PowerShell, spaCy, python-docx, graphify, Obsidian
- **Periodo**: 05/2026 - in corso

Una pipeline locale che legge cartelle di documentazione tecnica in .docx, .txt e .md e ne ricava due prodotti separati: un archivio Obsidian privato, con una nota per documento e i collegamenti fra le note, e un insieme di evidenze anonime sulle competenze dimostrate. Il primo non esce dalla macchina. Il secondo ha alimentato il sito pubblico delle competenze fino al 2026; dal 10 dicembre quel sito si genera da una mappa scritta a mano e l'esportazione si rifiuta di partire.

## Due percorsi dagli stessi documenti

```mermaid
flowchart TD
    D["Documenti locali"] --> P["Lettura a tre livelli di dettaglio"]
    P --> E["Estrazione delle entità"]
    E --> G["Grafo pesato fra documenti"]
    G --> V["Archivio Obsidian privato"]
    D --> S["Scelta a mano e preparazione"]
    S --> K["graphify: grafo dei concetti"]
    K --> C["Classificazione sulle pagine di competenza"]
    C --> H["Revisione umana"]
    H --> F["Filtro dei dati sensibili"]
    F --> X["Esportazione, solo a vuoto da dicembre"]
```

Una cartella di cento documenti aziendali supera il milione di token, quindi nessun modello la riceve intera. La lettura procede per gradi: prima titoli e gerarchia di ogni file, poi inizio e fine delle sezioni, infine il testo completo della sola sezione che serve. I titoli si riconoscono dallo stile di Word oppure dalla numerazione scritta a mano, che in molti documenti italiani è l'unico indizio.

Il criterio che ha deciso lo stack è lasciare al modello linguistico soltanto il passaggio in cui serve capire il testo. Lettura, entità, grafo, classificazione e scrittura delle pagine sono script Python con stati intermedi in JSON, che si correggono a mano e si rilanciano senza consumare token. Nel percorso verso il sito l'unico passo interattivo è graphify, dentro Claude Code.

## Come nascono i collegamenti

Le entità si estraggono con espressioni regolari tarate sull'italiano amministrativo: sigle, ragioni sociali, codici di progetto, riferimenti normativi. Per i nomi propri interviene spaCy con il modello italiano `it_core_news_lg`; se manca si ripiega su regole più grezze e un avviso lo dice.

Il peso di un arco fra due documenti somma cinque segnali. Le entità in comune valgono 0,40, i riferimenti espliciti 0,30, mentre cartella, data e titolo valgono 0,10 ciascuno. Sotto 0,15 il collegamento non compare e ogni nota ne mostra al massimo otto. Ogni arco porta un'etichetta, da «riferisce esplicitamente» a «correlato debole», così chi legge distingue un rimando scritto nel testo da una somiglianza statistica. Una nuova esecuzione confronta le impronte dei file e rielabora soltanto quelli cambiati.

## Dove si sbaglia la classificazione

Un concetto finisce sulla pagina di competenza che copre la quota maggiore delle sue parole. È una regola povera, ma si può ispezionare, e proprio l'ispezione ha mostrato il difetto: quando due pagine avevano lo stesso punteggio vinceva la prima in ordine di menu. Lo script ora segna «da verificare» i casi con distacco sotto 0,05 e quelli decisi da una parola sola, indicando anche la seconda candidata. Provato su un ciclo reale, ha segnato dieci casi su trentuno e fra quei dieci c'erano tutti e cinque gli errori corretti poi a mano.

Due correzioni più ambiziose sono state misurate e buttate. Pesare le parole per rarità sistemava due errori su sei e ne introduceva uno nuovo; un dizionario italiano-inglese trasformava i casi senza risposta in risposte sbagliate e sicure.

Un altro errore è arrivato fino al sito. Quarantaquattro evidenze avevano lo stesso identico testo, perché l'anteprima si costruiva dall'inizio del documento e non dal punto in cui stava il concetto. Dalla fine di luglio 2026 si cerca il paragrafo che contiene più parole del concetto, con un aggancio nell'87% dei casi contro l'11% della ricerca esatta.

## Il confine con il pubblico

Un solo script può scrivere nel repository del sito, e lo fa dopo che aziende, persone, indirizzi e nomi di macchina sono stati sostituiti con segnaposto. A luglio il confronto prima del commit ha mostrato che i nomi dei file aggiravano la sostituzione, e quella pubblicazione è stata annullata. Da agosto un controllo passa file correnti, modifiche in attesa e storia git del repository pubblico, e un hook lo lancia a ogni commit.

Ogni evidenza porta un identificativo calcolato da concetto e pagina, quindi rilanciare l'esportazione non crea doppioni. Lo stesso meccanismo impediva però di correggere un testo già pubblicato, e sono serviti comandi espliciti per aggiornare, spostare e togliere.

## Stato

A fine luglio 2026 il sito contava otto domini, trentuno pagine e 239 evidenze, salite a 284 il 4 agosto. L'ultimo ciclo, su diciannove appunti di studio, è stato preparato a settembre e si è fermato prima di graphify. A dicembre l'esportazione è stata spenta: i testi pubblici si scrivono e si rileggono a mano. Restano disponibili l'archivio privato e la prova a vuoto della classificazione.

Mancano test automatici sulla pipeline: finora le modifiche si sono verificate rilanciando gli script sui corpus già elaborati. Gli embedding per la classificazione sono rimasti un'ipotesi.
