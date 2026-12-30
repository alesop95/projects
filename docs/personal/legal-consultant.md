# legal-consultant

Server MCP locale per la ricerca sul diritto italiano da Claude Desktop.

- **Repository**: [alesop95/legal-consultant](https://github.com/alesop95/legal-consultant)
- **Tecnologie**: Python, server MCP, SQLite FTS5 (BM25), Claude Desktop, API Open Data di Normattiva
- **Periodo**: 06/2026 - in corso

Un server MCP (Model Context Protocol, il protocollo con cui un'applicazione offre strumenti a un modello linguistico) in Python che dà a Claude Desktop la legislazione italiana come fonte da interrogare, con atto e articolo citabili. Il ragionamento resta nell'abbonamento già pagato, la ricerca gira su un indice SQLite locale e verso il modello escono solo la domanda e gli estratti trovati. È uno strumento informativo, senza valore di parere legale; l'obiettivo dichiarato è presentarlo agli studi legali.

## Dal testo di legge alla citazione

```mermaid
flowchart TD
    A["Clone di italia-corpus"] --> P["Parser: un'unità per articolo"]
    B["API Open Data di Normattiva"] --> S["Supplemento locale: leggi, codici, testi unici"]
    S --> P
    P --> I["Indice SQLite FTS5"]
    I --> R["BM25 pesato e riordino"]
    R --> M["Server MCP: tre strumenti"]
    M <--> C["Claude Desktop"]
    T["Attività pianificata delle 6:00"] --> A
    T --> B
    V["Controllo di completezza"] --> I
    V --> B
```

Il server parla su stdio ed espone `cerca_normativa`, `leggi_atto` e `info_corpus`. Le descrizioni degli strumenti chiedono al modello di cercare prima di rispondere e di citare articolo e URN; il prompt allegato gli vieta il web e gli fa dichiarare quando una norma manca dal corpus. Alla prima prova `info_corpus` contava le righe dell'indice a ogni chiamata e in Claude Desktop, a cache fredda, superava i quattro minuti: da allora legge le statistiche scritte su file a fine indicizzazione.

L'alternativa scartata era un'interfaccia propria con l'API a consumo. Costava per ogni domanda, mentre qui si accettano i limiti d'uso del piano e un controllo minore sulle istruzioni di sistema.

## Un indice senza embedding

L'unità indicizzata è l'articolo, e gli allegati numerati fanno unità a sé: senza questa regola le diciotto disposizioni transitorie della Costituzione sarebbero state citate come articolo 139. Misurato a ottobre 2026, l'indice contiene 997.660 unità di 193.109 atti distinti e occupa 3,23 GB. Conserva una seconda copia del testo perché servono sia l'estratto evidenziato sia la lettura dell'articolo intero; toglierla lo porterebbe a circa 1,2 GB, ma si perderebbe `snippet()`.

La ricerca è BM25 e basta. Gli embedding di BGE-M3 sono stati esclusi perché calcolarli su CPU per oltre 280.000 atti era troppo pesante per il computer di un utente comune. In cambio la formula va guidata: la rubrica dell'articolo pesa 12, il titolo dell'atto 3, numero e testo 1. Le parole vuote italiane si tolgono dalla query, perché «concorso di persone nel reato» con le preposizioni dentro agganciava 455.831 righe.

Un secondo passaggio riordina un campione largo, premiando le rubriche che coprono la domanda e i codici generali.

```python
oversample = max(limit * 50, 400) if dedup else limit
...
rows = sorted(
    rows,
    key=lambda r: r["score"]
    + _rubrica_bonus(r["rubrica"] or "", query_tokens)
    + _CODICE_GENERALE_BONUS.get(r["urn"], 0.0),
)
```

Il minimo di 400 righe viene da un errore trovato usando il server dal vivo. L'usura, articolo 644 del codice penale, era settantasettesima su 472 risultati grezzi; il campione cresceva con il numero di risultati chiesti e con una sola risposta si fermava a 50 righe. Il benchmark ne chiedeva sempre otto e non poteva accorgersene.

## Quanto trova, e su quali domande

La misura è uno script con 26 domande, ciascuna con l'atto e l'articolo attesi, lanciato sull'indice reale e sui soli atti non abrogati.

| Configurazione | Primo risultato | Primi 5 | Primi 8 |
|---|---|---|---|
| BM25 uniforme | non registrato | 13/26 | 15/26 |
| Colonne pesate | 10/26 | 15/26 | 19/26 |
| Pesi, parole vuote e riordino | 14/26 | 19/26 | 19/26 |

Il perimetro è stretto: dodici risposte attese stanno nel codice civile, nove nel penale, le altre cinque in procedura civile, consumo e ambiente. I numeri sono rimasti uguali dopo l'aggiunta delle leggi ordinarie recuperate, quindi dicono che nulla è peggiorato e tacciono su quanto si trovino bene quelle leggi. Sette domande su 26 restano fuori dai primi otto. L'articolo 110 del codice penale dice «concorrono» e chi cerca scrive «concorso»; l'articolo 2087 del codice civile, sulla sicurezza nel lavoro, finiva 458esimo. Nell'uso il danno si riduce perché il modello spesso conosce il numero dell'articolo e lo apre con `leggi_atto`. Una ricerca ibrida con embedding è la strada annotata, ancora da costruire.

## Il buco che la copertura totale nascondeva

A luglio 2026 un altro progetto che usava il server si è accorto che mancava la legge 194 del 1978. Interrogata sull'interruzione di gravidanza, la ricerca dava quattro norme sul tema, compreso l'articolo che modifica quella legge, e mai la legge. La copertura complessiva risultava del 92,9%, eppure mancavano 9.313 leggi ordinarie non abrogate su 13.730, 1.584 decreti-legge su 1.636 e la Costituzione: italia-corpus replica le collezioni preconfezionate di Normattiva, che non le contengono.

Le lacune si colmano a valle, dall'API ufficiale, con esportazioni asincrone in Akoma Ntoso a lotti di 400 atti al massimo e mezz'ora per notte, perché il servizio respinge chi interroga troppo spesso. Scaricare un atto per volta avrebbe richiesto circa 22.000 richieste. A metà dicembre il supplemento contava 2.951 file, quindi il recupero è ancora in corso.

Il controllo di completezza ora confronta i conteggi per tipo di atto con quelli della fonte e verifica un elenco di atti sentinella. Un esame per materia sulla compravendita immobiliare ha guardato diciassette atti: tre mancavano, due sono stati recuperati e la legge 448/1998, che la fonte non restituisce, resta dichiarata assente. A dicembre sono entrati i testi unici IVA e imposte sui redditi, di cui c'era solo il decreto di approvazione.

## Stato

L'installatore per Windows lavora senza privilegi di amministratore e registra l'aggiornamento quotidiano, ma ha girato solo sulla macchina di sviluppo. I 32 test coprono parser, indice, aggiornamento e client della fonte. «Vigente» nei risultati significa fuori dalla collezione degli atti abrogati e va verificato su Normattiva prima di usarlo. La giurisprudenza è rimasta uno studio di fattibilità: la Cassazione è esclusa per un divieto scritto di chi detiene la banca dati, la Corte costituzionale è rimandata.
