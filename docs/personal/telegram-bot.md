# telegram-bot

Prototipo di bot Telegram in Python con persistenza su SQLite in locale e PostgreSQL in cloud.

- **Repository**: [alesop95/telegram-bot](https://github.com/alesop95/telegram-bot)
- **Tecnologie**: Python, API Bot di Telegram
- **Periodo**: 09/2025, fermo

Un prototipo di bot Telegram in Python, nato per avere senza abbonamento qualche comodità di Telegram Premium: messaggi composti con bottoni, testi riutilizzabili, preferenze per utente. Il codice è di settembre 2025 ed è entrato in git a giugno 2026 senza ricevere altre modifiche. Com'è scritto oggi non parte, né in locale né nella versione per il cloud: questa pagina racconta il disegno e gli errori che lo fermano.

## Due avvii, gli stessi comandi

```mermaid
flowchart TD
    T["Telegram"] --> L["main.py: locale"]
    T --> C["main_cloud.py: cloud"]
    L --> H["BotHandlers: comandi e bottoni"]
    C --> H
    C --> F["FastAPI: salute e metriche"]
    H -->|"chiamate dirette"| S[("SQLite")]
    H -->|"manca await"| P[("PostgreSQL")]
```

La libreria è python-telegram-bot 20.7. L'ambiente si sceglie dal file che si avvia e non da una variabile letta a metà strada: `main.py` apre un file SQLite e non chiede altro, `main_cloud.py` pretende PostgreSQL, espone un controllo di salute con FastAPI e conta richieste e tempi con Prometheus. Il prezzo è la duplicazione, perché i cinque gestori di foto, video, audio, documenti e sticker sono copiati nei due file.

I comandi registrati sono otto e stanno tutti in `BotHandlers`, che riceve il gestore del database dal costruttore. Lo schema ha cinque tabelle: utenti, impostazioni, modelli di messaggio, messaggi programmati, statistiche. In PostgreSQL le stesse tabelle guadagnano colonne JSONB, cancellazione a cascata e un indice parziale sui soli messaggi ancora da spedire.

## Dove si rompe la versione cloud

I due gestori del database hanno metodi con lo stesso nome, e la documentazione parla di un'interfaccia unica. Non lo è: quello SQLite è sincrono, quello PostgreSQL è fatto di coroutine. I comandi li chiamano tutti senza `await`, quindi con PostgreSQL la scrittura non parte e la lettura restituisce una coroutine al posto delle impostazioni. L'involucro che misura i tempi ha lo stesso difetto: è dichiarato `async` e nessuno lo attende, così alla libreria arriva una coroutine dove serviva una funzione.

Altri due errori riguardano anche l'avvio locale. Il codice usa `filters.DOCUMENT` e `filters.STICKER`, nomi che nella 20.7 non esistono, e chiama con `await` un metodo sincrono, `run_polling`, da dentro un ciclo di eventi già attivo. Sono conclusioni tratte leggendo il codice accanto al sorgente della libreria, senza eseguire il bot.

## Sette test che non sono mai partiti

I test ci sono, sette, tutti sul gestore PostgreSQL. Il flusso di GitHub Actions li lancia contro un database vero in un container, e solo se passano costruisce l'immagine Docker e pubblica su Railway e Render. Delle 65 esecuzioni registrate fra giugno e dicembre 2026 nessuna è verde. Il registro dell'ultima dice perché: Python non trova il pacchetto `src` e pytest si ferma alla raccolta. Accanto cade ogni volta anche il controllo di sicurezza, legato a una versione ritirata di un'azione di GitHub. Il blocco ha fatto il suo mestiere, i passi di pubblicazione risultano saltati in tutte e 65.

Un test, inoltre, passerebbe comunque. Verifica che la pulizia dei dati vecchi non tocchi quelli recenti, ma la query di pulizia contiene un `COUNT` dentro `RETURNING`, che PostgreSQL rifiuta, e il metodo cattura l'eccezione e la scrive nel registro. I dati recenti restano al loro posto perché non viene cancellato nulla.

## Che cosa c'è davvero dietro i menu

La scelta fra cinque temi viene salvata, però nessun messaggio cambia aspetto: la funzione che applica lo stile esiste in `formatters.py`, un modulo che nessun altro importa. Per creare un modello il bot suggerisce il comando `/save_template`, che non è registrato. I messaggi programmati hanno la tabella e un interprete delle date, e manca chi li spedisce. Redis è fra le dipendenze e nel file di Docker Compose senza una riga che lo usi.

## Da dove ripartire

L'ordine è obbligato: far trovare `src` ai test, rendere asincrono anche il ramo SQLite così che i comandi abbiano un contratto solo, correggere filtri e avvio, poi aggiungere un test su almeno un comando. Prima di quel punto parlare di pubblicazione non ha senso. Il progetto è fermo.
