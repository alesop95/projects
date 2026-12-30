# civitanext

Piattaforma web di partecipazione civica per i giovani di una città.

- **Repository**: privato, non consultabile
- **Tecnologie**: Next.js 16, React 19, TypeScript, Prisma 7, PostgreSQL, Auth.js, Tailwind CSS 4, Cloudflare Workers (OpenNext), Vitest, Playwright, GitHub Actions
- **Periodo**: 07/2026 - in corso

CivitaNext è una piattaforma di partecipazione civica per i giovani di Civitanova Marche. I soci si iscrivono agli eventi, discutono nel forum, propongono idee e le votano, rispondono a quiz civici; gli amministratori moderano e gestiscono tesseramento e contenuti. Un prototipo di design ad alta fedeltà fa da riferimento visivo, il codice è stato scritto da capo da una sola persona. Il repository è privato e il sito non è ancora in linea, quindi questa pagina descrive il disegno e le ragioni delle scelte.

## Un'applicazione sola, senza API da mantenere

Tutto sta in un progetto Next.js 16 con TypeScript: 53 pagine, 33 modelli Prisma, 20 migrazioni. Le pagine sono Server Component e leggono PostgreSQL direttamente; le scritture passano da Server Action. Le rotte HTTP restano quattro: autenticazione, registrazione, digest settimanale e diagnostica. I componenti che spediscono JavaScript al browser sono tredici, fra cui la mappa Leaflet, l'editor dei quiz e l'interruttore delle notifiche.

```mermaid
flowchart TD
  B["Browser o PWA"] --> P["Pagine: Server Component"]
  B --> A["Server Action"]
  P --> G["Guardie di accesso"]
  A --> G
  P --> D["Regole di dominio in src/lib"]
  A --> D
  P --> C["Client Prisma per richiesta"]
  A --> C
  C --> DB["PostgreSQL"]
  A -.-> W["File su Cloudflare R2 e Web Push (previsti)"]
  DG["Digest: GitHub Actions e Resend (previsto)"] -.-> C
```

Le linee tratteggiate indicano codice già scritto che aspetta un account o una chiave.

Lo stato di un elenco vive nell'indirizzo. Nella gestione soci ricerca, filtri, ordinamento e pagina sono parametri dell'URL, letti da una funzione pura che accetta solo cinque chiavi di ordinamento e limita la dimensione della pagina. Filtri e paginazione girano in SQL, con l'id come secondo criterio: senza, due soci pari sul primo possono scambiarsi di posto fra una pagina e l'altra, e uno sparisce dall'elenco.

## Che cosa controlla il database e che cosa no

Iscrizioni, tentativi di quiz e voti hanno un vincolo di unicità nello schema, così un doppio clic non crea due righe. Nei sondaggi il vincolo vale per singola opzione: che un socio ne scelga una sola lo decide il codice. Il voto però è polimorfico: una sola tabella serve proposte e sondaggi, con il tipo di bersaglio e il suo id, e prevede già il forum, dove oggi non si vota. L'alternativa era una tabella quasi identica per ciascuno. Il prezzo è che manca la chiave esterna verso il bersaglio, quindi cancellare un sondaggio deve eliminarne i voti in modo esplicito, in transazione, e un test controlla che i voti su altri oggetti restino al loro posto.

Punti, livelli e badge non sono salvati da nessuna parte. Una funzione li ricava da presenze, quiz, proposte e voti a ogni lettura: costa qualche conteggio in più, e non esiste un contatore che possa disallinearsi.

Una proposta attraversa tre stati, e a ogni avanzamento l'autore riceve una notifica. Dopo l'approvazione l'attuazione si segue con una lista di passi, tenuta in una tabella propria invece che in un quarto stato.

```mermaid
stateDiagram-v2
  state "In revisione" as R
  state "In votazione" as V
  state "Approvata, con passi di attuazione" as A
  [*] --> R: un socio propone
  R --> V: l'admin ammette al voto
  R --> [*]: l'admin rifiuta, riga eliminata
  V --> A: l'admin chiude il voto
```

Il rifiuto elimina la proposta e non ne lascia traccia. È una semplificazione dichiarata, da rivedere se servirà uno storico.

## Chi può fare che cosa

Il ruolo e la tessera sono due campi separati, perché essere socio non dà poteri e un amministratore può non avere la tessera. La sessione è un token firmato che dura un'ora, con il ruolo riletto dal database ogni cinque minuti. La sessione su database avrebbe reso immediata una revoca, al costo di una lettura per ogni richiesta di ogni utente.

Le guardie di accesso esistono in due versioni, una per le pagine e una per le action, per un difetto che 308 test verdi non vedevano. A sessione scaduta, un'action rimandava alla pagina di accesso ma il menu dell'utente restava sullo schermo: Next naviga dal lato client e non ridisegna il layout comune. La correzione è invalidare il layout prima del rinvio, operazione che Next ammette in un'action e vieta durante il rendering di una pagina. La decisione resta calcolata in un punto solo; cambia ciò che segue al diniego.

La cancellazione dell'account rende anonima la riga dell'utente ed elimina davvero token OAuth e sottoscrizioni push. Thread e proposte restano, firmati «Utente cancellato», perché altri soci possono aver risposto.

## Portare Prisma su Cloudflare Workers

La scelta era fra Workers con PostgreSQL su Neon e due combinazioni basate su Vercel. Contro Vercel ha pesato il piano gratuito, limitato all'uso non commerciale. Workers però non esegue Node, e quasi tutti i problemi seri sono nati lì.

Il primo: Prisma 7 compila WebAssembly a runtime e `workerd`, il motore di Workers, lo vieta. L'ipotesi iniziale, un limite degli strumenti su Windows, è caduta quando la CI su Linux ha dato lo stesso errore. Generare il client per il runtime Cloudflare ha risolto, e ha fatto fallire in blocco 203 test su 321, perché Vite non conosce quella forma di import. Due client, uno per i test e uno per la produzione, avrebbero tolto l'errore e anche il senso della prova. È rimasto un client solo, con un piccolo plugin nella configurazione di Vitest.

Il secondo è arrivato con un aggiornamento di Next.js. Il Worker è passato da circa 14 a 57 MiB senza che un controllo diventasse rosso: il bundler tracciava 63.298 file e trascinava dentro la riga di comando di Prisma. Ora quei pacchetti sono esclusi, il Worker pesa 15 MiB e la CI si ferma oltre 25. Nello stesso giro Next 16.4.0 si impacchettava bene e poi rispondeva 500 a ogni richiesta, per un'incompatibilità con l'adattatore OpenNext. La versione è tornata alla 16.3.8, e da allora ogni aggiornamento si prova avviando il Worker.

## Contro che cosa è verde la suite

I 353 test Vitest, in 48 file, usano un PostgreSQL vero e nessun database simulato. Trenta di quei file si saltano da soli se la connessione manca: comodo per chi sviluppa, pericoloso in un commit, dove una suite saltata sembra riuscita. Per questo un controllo preliminare pretende un database locale raggiungibile prima di partire. È servito il giorno dopo averlo scritto: il PC si era riavviato, Docker era spento e i test non sono partiti.

```mermaid
flowchart TD
  C["Commit"] --> H["Controllo DB, lint, tipi, 353 test"]
  H --> N["CI Node: build, test, percorso e2e"]
  N --> K["CI workerd: build OpenNext"]
  K --> S["Peso sotto 25 MiB"]
  S --> E["Stesso percorso e2e sul Worker"]
  E -.-> T["Staging (previsto)"]
  T -.-> Q["Produzione (prevista)"]
```

Playwright copre un solo percorso: accesso, iscrizione a un evento, voto, quiz. Gira due volte, su Node e su `workerd`. Le pagine asincrone non si rendono in Vitest, quindi il resto dell'interfaccia si controlla a mano, ed è a occhio che è emerso un errore di fuso orario negli eventi: Prisma scriveva in UTC, lo script dei dati di prova in ora locale.

## A che punto è

Le funzioni previste sono scritte e in buona parte verificate nel browser; galleria, documenti, webinar e notifiche push aspettano i servizi esterni. A ottobre 2026 lo staging aveva la configurazione ma non i segreti, e non era mai stato pubblicato; la produzione non ha ancora un percorso di rilascio. Manca anche un piano per i backup.

Il dubbio più grosso è la CPU. Il piano gratuito di Workers concede 10 ms per richiesta e un solo hash bcrypt ne ha chiesti 65 su un PC. Abbassare il costo dell'hash è stato scartato, perché indebolirebbe le password. Il primo deploy serve a misurare il login sul servizio reale e a scegliere fra piano a pagamento e altra piattaforma. Quel limite andava misurato prima: una giornata era già andata nel ridurre il peso del Worker, che non era il vincolo decisivo.
