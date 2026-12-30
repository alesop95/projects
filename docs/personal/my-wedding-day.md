# my-wedding-day

Web app React e Firebase per organizzare un matrimonio reale, dagli invitati alla serata.

- **Repository**: privato, non consultabile
- **Tecnologie**: React 18, TypeScript, Firebase (Firestore, Authentication, Cloud Functions, Hosting), Terraform, Playwright, GitHub Actions, Python
- **Periodo**: 04/2026 - in corso

Applicazione web che accompagna un matrimonio reale dall'invito fino alla sera della festa. Gli invitati confermano la presenza, dichiarano allergie e intolleranze, propongono canzoni, caricano foto. Dal pannello si gestiscono invitati, tavoli, menù, fornitori e budget, mentre ristorante, band, fotografo e chi prepara il rinfresco hanno ciascuno la propria pagina. È un progetto individuale: 1089 commit fra aprile e dicembre 2026. Gira sull'ambiente di sviluppo e la produzione è ancora da pubblicare. Il repository è privato perché tratta dati di persone vere: questa pagina ne racconta il disegno.

## Un'app senza server proprio

```mermaid
flowchart TD
    I["Invitato"] --> SPA["App React e TypeScript"]
    P["Pannello e pagine fornitori"] --> SPA
    SPA -->|"credenziali"| FL["Funzioni di accesso"]
    FL -->|"token con ruolo"| SPA
    SPA --> R["Regole Firestore"]
    R --> DB[("Firestore")]
    DB -->|"ogni modifica"| T["Funzioni trigger"]
    T -->|"copie ridotte"| DB
    T --> X["Spotify e traduzione"]
    SPA -->|"foto degli ospiti"| GD["Google Drive"]
    SPA -->|"errori"| TS["Tunnel errori"]
    TS --> S["Sentry"]
```

Il browser parla direttamente con Firestore, e le regole di sicurezza sono l'unico guardiano fra i due: 746 righe che decidono per ruolo e per singolo campo. Ciò che non può stare nel browser vive in Cloud Functions su Node 24, in una regione europea: accesso, email di conferma, copie derivate, assegnazione dei tavoli.

| Scelta | Scartata | Perché |
|---|---|---|
| Applicazione statica su Firebase Hosting | Next.js con rendering sul server, hosting su Render | il backend era già Firebase, un server in più da gestire non portava niente |
| Instradamento scritto in `App.tsx` | React Router | poche rotte, cinque delle quali caricate solo da chi lavora all'evento |
| Foto dal browser a una cartella Drive condivisa, con l'account dell'ospite e il permesso sui soli file creati dall'app | Firebase Storage | lo spazio occupato è di chi carica e nessuna funzione sta nel percorso |
| Firebase 10 | Firebase 12 | 77,66 kB compressi in più al primo caricamento, senza chiudere nessun avviso di sicurezza nel browser |

Jotai tiene lo stato condiviso, TanStack Query una parte delle letture, fp-ts gli esiti che possono fallire. L'inglese si scarica solo se serve. A novembre, togliendo dal primo caricamento ciò che poteva aspettare, il pacchetto principale è sceso da 540 a 483 kB compressi.

## Dall'indirizzo segreto al ruolo nel token

Nella prima versione l'indirizzo personale dell'invito faceva da credenziale: chi lo riceveva inoltrato entrava. Oggi le credenziali le controlla una funzione, che rilascia un token firmato con il ruolo e il codice dell'invito. Quale invito leggere lo decide il token, e un indirizzo che non gli corrisponde dà errore.

```mermaid
sequenceDiagram
    participant B as Browser
    participant F as Funzione di accesso
    participant D as Firestore
    B->>F: nome utente e password
    F->>D: prenota il tentativo
    F->>D: legge l'hash della password
    F->>F: confronto con scrypt
    F-->>B: token con ruolo e invito
    B->>D: legge il proprio invito
    D->>D: le regole leggono il ruolo
    D-->>B: solo i dati ammessi
```

Il tentativo si prenota prima della verifica, dentro una transazione, perché contandolo dopo cento richieste parallele passerebbero tutte dallo stesso contatore ancora a zero. Un nome inesistente paga comunque una derivazione a vuoto, così il tempo di risposta non rivela chi è in lista.

La sessione vale per una sola scheda del browser, e questo ha prodotto un guasto lento da capire: il pannello ogni tanto perdeva i permessi. La cache di Firestore era condivisa fra le schede, una sola teneva la connessione per tutte, e con un invitato aperto accanto le letture del pannello partivano con la sua identità. Ora la cache appartiene a una scheda.

## Copie ridotte per i fornitori

Al ristorante servono nomi, posti e scelte per la cucina; email e note private sono di troppo. Le regole però concedono o negano un documento intero in lettura. Per questo un trigger scrive, a ogni modifica di un invitato, una copia con i soli campi che servono a quel fornitore, e il ristorante legge quella. Allergie e intolleranze ci entrano soltanto se l'invitato ha dato il consenso. Gli eventi di Firestore possono arrivare due volte o in ordine sparso: il trigger usa l'evento come segnale, rilegge lo stato attuale in transazione e da lì ricalcola.

L'audit di luglio 2026 ha trovato il difetto più istruttivo. Una regola controllava che le email partissero solo verso gli indirizzi della famiglia, ma l'elenco stava in un campo che l'invitato poteva riscrivere: la regola era giusta e si fidava del dato sbagliato, quindi chiunque avesse un invito poteva spedire a chi voleva. L'elenco è passato al server, poi anche la composizione delle email.

## Che cosa dicono le prove

A fine dicembre 2026 le prove sono 2413 sull'app, 705 sulle funzioni, 195 sulle regole contro l'emulatore e 27 percorsi completi con Playwright. Il numero da solo conta poco, e me lo ha insegnato un aggiornamento perso in un componente del pannello mentre 405 prove erano verdi. Da allora una matrice generata collega moduli e prove e mostra quali moduli scrivono su Firestore senza averne, e sulle parti delicate una prova si accetta solo dopo averla vista cadere rimettendo il difetto. Su 36 clausole delle regole alterate una alla volta, dieci non facevano cadere niente: otto erano buchi veri nelle prove.

Altri difetti si vedono solo dal vivo. A dicembre il primo accesso dopo una pausa falliva: 266 MiB usati su 256 disponibili. La libreria delle API di Google, importata in cima a due moduli, si caricava anche nelle funzioni di accesso, che non la usano. Ho scartato l'aumento della memoria, che avrebbe lasciato la trappola alla prossima libreria pesante, e l'ho spostata dentro le due funzioni che ne hanno bisogno.

## Dal commit all'ambiente

```mermaid
flowchart TD
    C["Commit"] --> CI["CI: app, funzioni, regole, percorsi"]
    C --> PR["Anteprima: peso e intestazioni"]
    CI --> K["Controlli di rilascio"]
    K --> B["Build e lettura del pacchetto"]
    B --> OK{"Conferma a mano"}
    OK --> DEV["Sviluppo"]
    OK -.->|"previsto"| PROD["Produzione"]
    DEV --> V["Verifica dal vivo e registro"]
    TF["Terraform"] --> DEV
    TF -->|"sola autenticazione"| PROD
```

Ogni richiesta di unione ha un'anteprima che scade dopo sette giorni, dove si misurano il peso del primo caricamento e le intestazioni di sicurezza, che nessuna prova locale vede. Pubblicare, invece, era una sequenza di comandi, e una revisione ha mostrato che un pacchetto costruito per lo sviluppo sarebbe potuto finire in produzione senza nessun errore a video. Ora lo fa uno strumento in Python: pretende la CI verde su quel commit esatto, apre i file costruiti e si ferma se nominano l'altro ambiente, chiede conferma prima di ogni scrittura, registra ogni passo. Alla prima prova vera ha scoperto che le copie giornaliere del database, decise nove giorni prima, non le aveva attivate nessuno.

Terraform descrive autenticazione, hosting, scadenze dei dati e chiave di App Check. Le risorse esistevano già e sono state importate; un piano si applica solo dopo averlo letto. Il client OAuth e il DNS restano a mano.

## Dati di salute

Le allergie sono dati sulla salute, e il consenso esplicito lo pretendono le regole del database oltre al modulo: senza, la scrittura viene rifiutata. La revoca cancella i dati e resta possibile anche quando le risposte sono chiuse. Registro dei trattamenti, lacune e procedura per una violazione stanno in un dossier di autovalutazione, che nessun ente ha certificato.

## Che cosa manca

La produzione: Terraform ne descrive solo l'autenticazione, e mancano il primo rilascio e le verifiche dal vivo ancora aperte. L'invio delle email usa un'estensione di Firebase che dal 31 marzo 2027 non accetta nuove installazioni; la funzione che ne prende il posto è scritta ma spenta. Le prove end-to-end girano solo su Chromium e nessuna confronta le pagine con un'immagine di riferimento. È prevista una repository pubblica con la documentazione tecnica ripulita. Riusare l'app per altre coppie, con un impianto separato per ciascuna, per ora è un'idea.
