# crosswords

Costruttore di cruciverba all'italiana che gira nel browser, senza server.

- **Repository**: [alesop95/crosswords](https://github.com/alesop95/crosswords)
- **Tecnologie**: TypeScript, Vite, Web Worker
- **Periodo**: 07/2026, concluso

Un programma per costruire cruciverba all'italiana che gira tutto nel browser: si disegna lo schema, lo si fa riempire, si scrivono le definizioni e si stampano griglia e soluzione. È online su [alesop95.github.io/crosswords](https://alesop95.github.io/crosswords/), non ha un server e non manda da nessuna parte ciò che si scrive. L'ho costruito fra il 4 e il 14 luglio 2026; la versione 1 è chiusa.

## Riempire una griglia è un problema di vincoli

Ogni riga o colonna di caselle bianche è una variabile, i suoi valori possibili sono le parole del dizionario di quella lunghezza, e ogni incrocio impone che due parole abbiano la stessa lettera. Le lettere scritte a mano sono fisse. Una griglia 13x13 di prova ha 60 parole da trovare, tutte diverse, in un dizionario di 349.027 voci.

La rappresentazione decide la velocità. Per ogni lunghezza, posizione e lettera c'è una maschera di bit che dice quali parole hanno quella lettera lì. «Parole di quattro lettere con la S al terzo posto» diventa un AND fra maschere, 32 parole per operazione.

```mermaid
flowchart TD
  G["Griglia con lettere fisse"] --> P["Una variabile per parola"]
  D["Dizionario a maschere di bit"] --> P
  P --> A["Consistenza d'arco"]
  A -->|"dominio vuoto"| X["Nessuna soluzione"]
  A --> V["Parola con meno candidati"]
  V -->|"tutte assegnate"| R["Griglia piena"]
  V --> C["Candidato che lascia più scelte"]
  C --> F["Propagazione sugli incroci"]
  F -->|"coerente"| V
  F -->|"dominio vuoto"| B["Annulla e prova il successivo"]
  B --> C
  B -->|"troppi annullamenti"| N["Riparte con un altro seme"]
  N --> P
```

La ricerca comincia sempre dalla parola con meno candidati, dove un errore si scopre prima. Fra i candidati sceglie quello che lascia più possibilità agli incroci, con un piccolo premio alle parole frequenti e un po' di caso. Dopo ogni scelta la restrizione si propaga: le lettere ancora possibili in una parola tagliano i candidati di quelle che la incrociano, che a loro volta tagliano le successive, finché non cambia più nulla.

```ts
for (let c = 0; c < 26; c++) {
  const letterBits = index.byPosLetter[arc.pos][c].clone().andInPlace(variable.domain);
  if (!letterBits.isEmpty()) mask.orInPlace(otherIndex.byPosLetter[arc.otherPos][c]);
}
```

Quest'ultimo passaggio costa, e l'ho aggiunto quando il controllo dei soli incroci diretti non reggeva una griglia di prova con cinque colonne intere affiancate. L'ho rimisurato il 30 dicembre 2026 sulla 13x13, con dieci semi diversi e quaranta secondi ciascuno. Con la propagazione completa finisce nove volte su dieci, in 435 passi di ricerca al massimo; senza, sei volte su dieci e mai in meno di 55.000 passi. Sopra i 4.000 candidati viene saltato, perché una parola così libera ammette quasi ogni lettera e il calcolo non scarterebbe niente.

Se una ricerca si impantana conviene ripartire: il primo tentativo si arrende dopo 250 annullamenti, i successivi raddoppiano il limite. Allo scadere del tempo resta il riempimento migliore trovato.

## Scelte

Avevo considerato `ingrid_core`, un motore in Rust compilabile in WebAssembly. Le griglie italiane hanno molte caselle nere e quindi parole più corte e problemi più piccoli, e il calcolo delle lettere possibili mi serviva comunque in TypeScript: mentre si disegna, una casella diventa rossa se nessuna lettera ci può stare e arancio se ne restano due o meno. Il motore sta dietro un protocollo di messaggi, così sostituirlo non toccherebbe l'interfaccia.

Gira in un Web Worker, ma la ricerca è sincrona e non può ascoltare un messaggio di stop. «Ferma» quindi uccide il worker e ne avvia un altro; il riempimento parziale si perde.

Nessun framework: la parte difficile dell'interfaccia è una griglia SVG con cursore e tastiera, da scrivere a mano in ogni caso. Il formato è uno solo, ipuz, usato per i file e per il salvataggio automatico.

## Il dizionario ha dato più lavoro del previsto

Non ho trovato una lista italiana con punteggi pensata per i cruciverba, quindi la genera uno script a partire da Morph-it!, per le forme flesse, e dalle frequenze di itWaC. Provandola è uscito CONSIDERASSER: Morph-it! contiene i troncamenti poetici dei verbi, e la frequenza del lemma li spingeva in alto. Escludere i verbi che finiscono in consonante ha tolto circa 46.000 voci. FACENDOGLIELA ereditava il punteggio pieno di «fare» e ora paga una penalità per i pronomi attaccati.

Un altro difetto si vedeva solo nel browser. Il server di sviluppo consegna il file `.gz` già decompresso, GitHub Pages no; ora il programma guarda i primi due byte e decide.

## Prove e limiti

68 test in otto file girano prima di ogni pubblicazione, e uno pretende che la 13x13 si riempia entro cinque secondi con almeno quattro semi su cinque. L'interfaccia non ha test automatici.

Il risolutore sa distinguere «non ho trovato» da «non esiste», ma lo dice male: se la prova di impossibilità arriva dopo avere piazzato almeno una parola, il messaggio parla di riempimento parziale. L'ho scoperto su una griglia 2x2. Le griglie americane e il formato `.puz` restano idee. Il repository contiene anche un'analisi delle regole italiane su diritto d'autore e compensi per chi vende schemi alle riviste, con i punti incerti marcati: è una ricerca, non un parere.
