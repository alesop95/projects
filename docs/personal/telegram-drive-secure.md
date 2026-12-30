# telegram-drive-secure

Personalizzazione di Telegram-Drive, app desktop che archivia file su Telegram.

- **Repository**: [alesop95/telegram-drive-secure](https://github.com/alesop95/telegram-drive-secure)
- **Tecnologie**: Tauri, Rust, React (codice di terzi)
- **Periodo**: 07/2026, fermo

Una copia personale di [Telegram-Drive](https://github.com/caamer20/Telegram-Drive), applicazione desktop open source di un altro autore, che usa un account Telegram come archivio di file. L'idea era cifrare i file sul computer prima di spedirli, così che a Telegram arrivassero solo blocchi illeggibili. Il codice dell'applicazione è tutto dell'autore originale. Di questo progetto sono l'importazione, il modello di minaccia, il disegno della cifratura e una prima lettura della configurazione. La cifratura non è stata scritta: oggi il programma si comporta come l'originale.

## Dove dovrebbe entrare la cifratura

L'originale, alla versione importata 1.9.7, ha un'interfaccia in React e un nucleo in Rust tenuti insieme da Tauri, circa 12.400 righe di Rust e 16.700 di TypeScript. Le cartelle dell'utente sono canali privati e il trasporto passa da Grammers, un client Rust per il protocollo di Telegram.

```mermaid
flowchart TD
    F["File locale"] --> G["Caricamento con Grammers"]
    U["File da un indirizzo web"] --> G
    A["REST API locale"] --> G
    X["Cifratura a blocchi (previsto)"] -.-> G
    G --> T["Telegram: canali come cartelle"]
    T --> L["Letture a blocchi"]
    Y["Decifratura (previsto)"] -.-> L
    L --> S["Streaming locale"]
    L --> D["Download, anteprime, archivi"]
```

Il documento di progetto mette la cifratura «nel percorso pre-upload», al singolare. Il codice ne ha tre: il file scelto dall'utente, quello preso da un indirizzo web e quello ricevuto dalla REST API, ciascuno con la propria chiamata a Grammers. Le letture a blocchi sono nove, sparse fra download, streaming, transcodifica, archivi e metadati video. Prima del modulo crittografico serve quindi un passaggio unico, altrimenti basta dimenticare un ramo per spedire un file in chiaro.

Lo streaming è il caso più delicato. Il server locale allinea le richieste a 512 KB, perché altrimenti Telegram può restituire dati spostati, e poi taglia i byte in eccesso. Ogni blocco cifrato porta con sé un'etichetta di autenticazione: le posizioni nel file cifrato e in quello originale non coincidono più, e quel calcolo va rifatto.

## Il disegno delle chiavi

Dalla passphrase si ricava una chiave principale con Argon2id, che rende costosi i tentativi a forza bruta. Ogni file ha poi una chiave casuale propria, avvolta da quella principale, e il contenuto si cifra a blocchi con un algoritmo autenticato della famiglia XChaCha-Poly1305, con AES-256-GCM come alternativa ancora aperta. Nomi e struttura delle cartelle vanno in un indice cifrato, perché un nome di file dice già molto. Chi perde la passphrase e la chiave di recupero perde i dati.

Il documento dichiara anche che cosa resta scoperto: un computer compromesso mentre l'archivio è aperto espone le chiavi in memoria.

Rileggendolo, un punto non torna. Il vantaggio promesso è cambiare passphrase riavvolgendo le sole chiavi dei file. Il formato però mette la chiave avvolta nell'intestazione di ogni file caricato, quindi il cambio costringerebbe a ricaricarli tutti. Le chiavi avvolte devono stare nell'indice, oppure la chiave principale deve essere casuale e protetta a sua volta dalla passphrase.

## Perché mi sono fermato lì

A luglio 2026 sulla macchina di sviluppo mancava il compilatore Rust. La prima fase richiede vettori di prova e un giro completo di cifratura e decifratura, e il codice importato non contiene test. Scrivere crittografia senza poterla compilare avrebbe prodotto file dall'aspetto finito e di nessun valore, perciò la decisione registrata è stata di rimandare e lavorare su ciò che si poteva controllare leggendo.

Rispetto all'importazione sono cambiate tre righe dell'applicazione: identificativo, nome del prodotto e titolo della finestra. L'aggiornamento automatico punta ancora ai rilasci dell'autore originale, con la sua chiave di firma: una versione compilata da qui si aggiornerebbe tornando a essere l'originale. Vanno tolti anche i riquadri pubblicitari. Le schede del progetto, che cercavano AdMob, non ne avevano trovati; l'interfaccia desktop ne carica di un'altra rete.

## Importazione e licenza

Il codice è entrato con un'importazione pulita e non con un fork di GitHub, per tenerlo nel repository che conteneva già il documento di progetto. Il prezzo è aver perso la storia dell'originale; `NOTICE.md` registra autore, commit di partenza ed esclusioni.

La versione importata dichiarava la licenza MIT nel README senza un file di licenza. A dicembre 2026 l'originale ha aggiunto quel file, e la scelta è GPL-3.0. Nel frattempo è arrivato alla versione 4.7. Riprendere il lavoro significherebbe ripartire da lì, con i termini nuovi, e non dal codice di luglio. Il progetto è fermo.
