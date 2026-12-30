# gesture_glove_harmonizer

Web app che armonizza una tastiera MIDI seguendo il movimento della mano.

- **Repository**: [alesop95/gesture_glove_harmonizer](https://github.com/alesop95/gesture_glove_harmonizer)
- **Tecnologie**: JavaScript, Web Audio API, Web MIDI API, Web Bluetooth, Vue.js, Three.js, MATLAB
- **Periodo**: 03/2019 - 08/2019, concluso

Si suona una nota su una tastiera MIDI con una mano e con l'altra, inclinandola, si sceglie quali note aggiungere. La mano porta un BBC micro:bit, una piccola scheda con accelerometro che parla al browser via Bluetooth; il suono lo genera la pagina web. È un lavoro di gruppo del 2019 per il corso Advanced Coding Tools and Methodologies del Politecnico di Milano, anno accademico 2018/19, scritto anni prima degli assistenti AI per il codice. Il repository è la mia copia e non distingue chi ha scritto quale parte; il collegamento Bluetooth parte dal codice di un autore esterno, citato nel README.

## Dal gesto alla nota

```mermaid
flowchart TD
  B["micro:bit, accelerometro"] -->|"Bluetooth LE"| R["Roll e pitch in gradi"]
  R --> S["Soglia a 25 gradi"]
  R --> M["Mano 3D in Three.js"]
  S --> V["Fino a due voci aggiunte"]
  T["Tastiera MIDI"] --> N["Nota premuta"]
  N --> O["Un oscillatore per parziale"]
  V --> O
  A["Campioni analizzati in MATLAB"] -->|"copiati a mano"| P["Tabelle dei timbri"]
  P --> O
  O --> U["Inviluppo, uscita e spettro"]
```

I tre assi dell'accelerometro diventano due angoli. Oltre i 25 gradi a sinistra o a destra si accende una voce, oltre i 25 in su o in giù un'altra. A ciascuna delle quattro direzioni si assegna dai menu un intervallo, dalla seconda minore all'ottava, e uno spostamento di un'ottava sopra o sotto. Si possono avere quindi tre suoni per tasto: la nota e due voci. Il gesto si legge quando il tasto scende: muovere la mano dopo non cambia ciò che sta già suonando. Senza guanto la pagina resta un sintetizzatore da tastiera.

Dell'accelerometro si usano solo i valori grezzi. I pulsanti della scheda sarebbero serviti a spegnere i gesti senza spegnere tutto, ma due servizi Bluetooth insieme esaurivano la memoria del micro:bit.

## Un timbro è un elenco di numeri

Il suono è sintesi additiva: ogni timbro è una lista di frequenze relative e di ampiezze, e per ogni parziale la Web Audio API crea un oscillatore. Le liste vengono da suoni registrati. Uno script MATLAB prende un secondo del campione, calcola lo spettro, scarta ciò che sta sotto una soglia e in ogni finestra tiene soltanto il picco più alto, perché due picchi vicini avrebbero prodotto un battimento. Soglia e larghezza della finestra si impostano a mano, strumento per strumento, cercando un compromesso fra la somiglianza con il suono vero e ciò che il browser riesce a riprodurre.

Il risultato va da quattro parziali per il piano elettrico a 48 per la tromba. Fra gli strumenti ci sono anche le voci di due di noi, per prova. A molti timbri si aggiunge un filo di rumore rosa, perché la somma di seni da sola suona troppo pulita.

Il costo è nel numero di oscillatori. Il codice ne crea sempre il triplo dei parziali, anche quando non c'è nessuna voce aggiunta: una sola nota di tromba ne apre 144, due terzi dei quali muti. Creare solo quelli necessari sarebbe stata una modifica piccola.

## Che cosa si vede nel codice

Tutto il JavaScript sta in un file di 1.743 righe, senza moduli né prove automatiche. I quattro menu delle direzioni sono lo stesso blocco copiato quattro volte, e lo stato di audio, Bluetooth e interfaccia passa per variabili globali. Vue serve a tenere allineati cursori, etichette e disegno dell'inviluppo.

## Stato

Il codice è fermo dal 31 agosto 2019. Oggi la pagina non parte più: carica Vue dalla rete senza indicarne la versione, nel frattempo è uscita la 3 e il codice, scritto per la 2, si ferma alla prima istruzione. In una copia di prova con la versione 2 fissata, il 30 dicembre 2026, l'interfaccia torna, mano compresa; tastiera e guanto non sono stati riprovati. La correzione nel repository è ancora da fare. L'idea rimasta sulla carta era applicare lo stesso trattamento alla voce dal microfono, spostandone l'altezza in tempo reale.
