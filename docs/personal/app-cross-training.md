# app-cross-training

App mobile Flutter per programmare allenamenti di cross-training.

- **Repository**: privato, non consultabile
- **Tecnologie**: Flutter, Dart
- **Periodo**: 06/2026, fermo

Un'app Flutter che costruisce programmi di cross-training combinando esercizi di pesistica, ginnastica e locomozione senza riproporre la stessa combinazione. L'idea e il materiale di partenza sono di un allenatore: una presentazione PowerPoint e un foglio Excel con macro. Il mio lavoro è stato ricavarne dieci documenti di specifica, tre dataset JSON e uno scaffold in Dart. Il progetto è fermo da luglio 2026 e l'app non è mai stata compilata, perché Flutter non era installato sulla macchina dove l'ho scritta.

## Dal foglio Excel a una classe Dart

Il foglio era nato per tutt'altro, cioè estrarre abbinamenti di cantanti, ma il meccanismo era quello che serviva. Ogni candidato ha un flag di ammissibilità, le combinazioni valide ricevono un indice da 1 a N, e a ogni giro `RANDBETWEEN` pesca in un intervallo che si accorcia di uno mentre l'indice estratto esce dal mucchio. È una variante di Fisher-Yates scritta con le formule.

In `CombinationGenerator` lo stesso effetto si ottiene con un mazzo mescolato e un cursore: si mescola una volta, si consuma in ordine, si rimescola soltanto quando le carte finiscono. I mazzi sono tre, uno per cardinalità, perché il ciclo alterna giorni da uno, due e tre esercizi: il primo per la tecnica e la forza, il secondo per coppie a round, il terzo per circuiti lunghi. Il seme del generatore casuale si può passare dall'esterno, così un programma si rigenera identico e i test danno sempre lo stesso esito.

```mermaid
flowchart TD
  C["Catalogo: 40 esercizi"] -.->|"previsto"| F["Filtro: attrezzi, livello, famiglie"]
  D["Dati di esempio: 10 esercizi"] --> F
  F --> S["Campionamento, max 200 per mazzo"]
  S --> M1["Mazzo da 1"]
  S --> M2["Mazzo da 2"]
  S --> M3["Mazzo da 3"]
  M1 --> G["Giorno 1, 2, 3, 1, 2, 3..."]
  M2 --> G
  M3 --> G
  G --> R["Ciclo di combinazioni"]
  W["Wizard in 5 passi"] -.->|"previsto"| F
  R -.->|"previsto"| P["Schermata Programma"]
```

L'ordine conta, perché nelle specifiche pesi-ginnastica-corsa e ginnastica-pesi-corsa sono due allenamenti diversi. Con 40 esercizi le terne ordinate sono 59.280, e generarle tutte per usarne qualche decina non aveva senso: il codice ne estrae al massimo 200 distinte per mazzo, che bastano per 600 giorni di ciclo. Il limite sta nel mazzo da uno: 40 esercizi singoli finiscono al giorno 120, quindi in una stagione di sei mesi il giorno dedicato alla tecnica si ripete.

## Il modello dati

Ogni esercizio ha un codice stabile (`P1`-`P18`, `G1`-`G18`, `L1`-`L4`) che fa da chiave ovunque: nelle combinazioni, nei massimali dell'atleta, nei collegamenti ai video. Catalogo, modalità di allenamento e tabella ripetizioni-percentuale stanno in file JSON versionati, separati dalla logica. Nelle specifiche il carico di un blocco si calcola dal massimale dell'atleta e dalla percentuale che la tabella associa alle ripetizioni, per esempio l'85% per quattro o cinque.

```mermaid
erDiagram
  PROGRAMMA_CICLO ||..|{ WORKOUT : "previsto"
  WORKOUT ||..|{ BLOCCO : "previsto"
  BLOCCO ||..|| COMBINAZIONE : "previsto"
  COMBINAZIONE }o--|{ ESERCIZIO : "da 1 a 3, ordinati"
  BLOCCO }o..|| MODALITA : "previsto"
  ATLETA ||..|| MASSIMALI : "previsto"
  MASSIMALI }o..o{ ESERCIZIO : "previsto, per codice"
  ESERCIZIO {
    string codice
    string gruppo
    string livello
    list attrezzi
  }
```

Le linee continue sono ciò che esiste in Dart. Le altre entità sono specificate nei documenti, mentre le schermate mostrano per ora dati dimostrativi scritti nel codice.

## Che cosa si vede rileggendolo

Una rilettura del codice contro il catalogo completo trova tre difetti che i dati di esempio nascondono. Il filtro pretende tutti gli attrezzi elencati per un esercizio, ma nel catalogo quell'elenco contiene alternative: lo stacco si fa con bilanciere, manubri o kettlebell. Con il solo bilanciere, dei dodici esercizi di pesistica che lo ammettono ne passa uno. Il wizard scrive «Bilanciere» e il catalogo «bilanciere», quindi il confronto fallisce comunque. E il catalogo non ha il campo del livello, che il filtro usa.

Anche la separazione fra dominio e interfaccia ha un buco. Il generatore doveva essere Dart puro, però importa l'enumerazione delle famiglie, che contiene i colori dei badge e si porta dietro la libreria dei widget. Il colore va spostato nel tema.

I test sono quattro e coprono l'alternanza dei giorni, la riproducibilità con lo stesso seme, la cardinalità e il filtro per livello. Manca proprio quello sulla proprietà che dà senso al progetto, cioè nessuna ripetizione finché il mazzo non è esaurito, che la specifica elencava fra i test minimi.

## Stato

Ci sono circa 3.400 righe di Dart in 36 file: dieci schermate, un timer Tabata da otto round con venti secondi di lavoro e dieci di recupero, e cinque direzioni grafiche che si scambiano dall'app perché colori, caratteri e forme stanno in token e le schermate leggono solo quelli. Per arrivare a un prototipo usabile servono, in quest'ordine, la prima compilazione con i test, il catalogo caricato dai JSON con il filtro corretto e il wizard collegato al generatore. Il modulo per la dieta a zona è rimasto una specifica, perché manca la tabella degli alimenti.
