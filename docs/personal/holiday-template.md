# holiday-template

Template di web app per pianificare un viaggio in due, sincronizzato con Firebase.

- **Repository**: [alesop95/holiday-template](https://github.com/alesop95/holiday-template)
- **Tecnologie**: JavaScript (moduli ES), Firebase Firestore e Hosting, Leaflet, Python, FastAPI
- **Periodo**: 06/2026 - in corso

Una web app per organizzare un viaggio in due: itinerario, mappa, ristoranti, lista della valigia e spese condivise, con lo stato sincronizzato fra i due telefoni. L'ho fatta per uso privato e con un vincolo di partenza, costo zero. Contiene due viaggi dell'estate 2026 e, accanto, quattro servizi in Python che cercano voli, alloggi e cose da vedere.

## Un viaggio è una cartella

La parte che si vede è JavaScript in moduli ES nativi, senza framework né passo di compilazione. Il codice comune non contiene niente di un viaggio specifico: legge da `trip.config.js` le tappe, i punti sulla mappa, la valuta e l'identificativo del viaggio.

La prima idea era un ramo Git per viaggio, scartata perché avrebbe nascosto gli altri. Ogni viaggio ha invece la sua cartella sotto `trips/`, con una copia del codice comune e un proprio sito su Firebase Hosting. Copiare è una duplicazione voluta: una correzione va riportata a mano in ogni cartella, ma pubblicare un viaggio non può rompere un altro. Il sito dedicato è arrivato dopo, quando mi sono accorto che il secondo viaggio avrebbe sovrascritto il primo allo stesso indirizzo. Il progetto Firebase resta unico, con i dati divisi per identificativo, così un viaggio nuovo non richiede di crearne un altro.

```mermaid
flowchart TD
  T["trip.config.js: contenuto del viaggio"] --> S["Pagina web, moduli ES"]
  S <--> F["Firestore: spunte, note, costi"]
  F <--> S2["Secondo telefono"]
  S --> O["OSRM: ordine delle tappe"]
  S --> P["trip-planner"]
  P --> V["flight-search"]
  P --> A["stay-search"]
  P --> I["poi-search"]
  V --> GF["Google Flights"]
  A --> AB["Airbnb"]
  I --> OSM["Overpass, OpenStreetMap"]
```

Su Firestore sta soltanto ciò che cambia durante il viaggio. Nella prima versione, all'apertura iniziale, ci finiva anche l'itinerario, e ogni correzione fatta dopo nel file restava invisibile finché qualcuno non cancellava i documenti a mano. È successo più volte. Ora il contenuto si legge sempre dal file.

## Fonti che spariscono

I tre servizi di ricerca hanno la stessa struttura: un adattatore per fonte, uno schema comune in uscita, una cache in memoria che dura cinque minuti per i voli, dieci per gli alloggi e un'ora per i luoghi. L'adattatore per fonte si è ripagato presto. Quello per Amadeus era scritto quando ho scoperto che il portale gratuito avrebbe chiuso il 17 luglio 2026, quello per Kiwi Tequila ha fatto la stessa fine una settimana dopo. Li ho cancellati entrambi prima di una sola ricerca reale, senza toccare il resto. Oggi c'è una fonte per servizio, e per voli e alloggi si passa dal sito, perché un'API aperta non esiste.

Il quarto servizio, `trip-planner`, chiama gli altri tre in parallelo. Se uno non risponde restituisce comunque gli altri due risultati, con l'errore indicato a parte. Il salvataggio di un risultato lo fa il browser: farlo dal server avrebbe richiesto una chiave di servizio Firebase da custodire, e così i quattro servizi restano senza segreti e senza dati personali.

Anche qui le librerie hanno riservato sorprese. In quella per Airbnb le funzioni pubbliche cercavano i risultati nel punto sbagliato della risposta e il prezzo totale valeva sempre zero, quindi l'adattatore chiama le funzioni interne e prende l'ultima voce del dettaglio prezzi.

## Cento secondi di risveglio

La prima prova dalla pagina pubblicata è fallita subito, perché una pagina HTTPS non può chiamare un servizio HTTP sul computer di casa. Da lì la pubblicazione su Render, nel piano gratuito, che però addormenta un servizio dopo circa quindici minuti. In locale una ricerca richiedeva pochi secondi, su Render fra 32 e 56, e con il limite di 30 secondi la prima prova completa ha restituito tre errori. Con tutti e quattro i servizi addormentati la stima del caso peggiore era di circa cento secondi.

La correzione ha richiesto tre giri. Riprovare una volta dopo 6 secondi non bastava, due volte per 28 secondi totali nemmeno, tre volte a 15, 30 e 45 secondi sì. La correzione più utile è stata un'altra: aprendo la scheda di ricerca la pagina sveglia già i servizi, e il tempo passato a scegliere date e aeroporti copre buona parte dell'attesa. Il ritardo resta, ed è il prezzo del costo zero.

## Prove e stato

I servizi hanno 65 test, rilanciati il 29 dicembre 2026 e tutti verdi. Usano risposte finte con la forma di quelle reali, quindi non dicono se una fonte ha cambiato formato nel frattempo. L'interfaccia non ha test automatici.

L'ultima funzione aggiunta è del 7 agosto 2026, la stampa in PDF di ogni scheda con il dialogo del browser al posto di una libreria. Finito il viaggio per cui serviva, il lavoro si è fermato. Restano aperti un controllo delle ricerche voli sul servizio pubblicato e la scrittura simultanea: le spunte della valigia si aggiornano una per una, mentre spese e cose da fare si riscrivono per intero, e se due persone le modificano nello stesso istante vince l'ultima. L'app si apre dal browser e senza rete non funziona.
