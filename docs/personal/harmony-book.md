# harmony-book

Toolchain tipografica e di build di un libro di armonia.

- **Repository**: [alesop95/harmony-book](https://github.com/alesop95/harmony-book)
- **Tecnologie**: LuaLaTeX (memoir), LilyPond, biblatex e biber, TinyTeX, Python, SQLite FTS5, Ollama
- **Periodo**: 06/2026 - in corso

Un libro di armonia in scrittura, e gli strumenti costruiti per scriverlo. Il repository è pubblico e contiene la composizione tipografica, la build, il metodo di ricerca e alcuni programmi di teoria musicale. Il manoscritto non c'è, perché il libro è destinato alla vendita: capitoli, spartiti, bibliografia e note di lettura stanno in cartelle che git ignora, e chi clona il repository compila un documento di prova al posto del libro.

## Dalla sorgente al PDF

```mermaid
flowchart TD
    M["Capitoli .lytex"] --> K["Controllo di inclusioni e citazioni"]
    B["Bibliografia .bib"] --> K
    M --> LB["lilypond-book"]
    S["Spartiti .ly"] --> LB
    LB --> L["LuaLaTeX, classe memoir"]
    B --> BB["biber"]
    L --> BB
    L --> I["Indice e glossario"]
    BB --> P["PDF"]
    I --> P
```

La prima ipotesi era più larga: Quarto e Pandoc per avere PDF, EPUB e web dalla stessa sorgente, con Docker e una build su GitHub. È stata rimandata perché aggiungeva uno strato fra il testo e la pagina quando serviva controllare la pagina. LuaLaTeX ha vinto su pdfLaTeX per i font OpenType e la microtipografia, LilyPond su MusiXTeX per la qualità degli spartiti e la comodità con cui si scrivono. Le sorgenti restano riusabili se un giorno servirà l'edizione web.

L'ambiente TeX è TinyTeX, installato da un elenco di pacchetti. Gli script esistono per Windows e per Linux, ma la build è stata provata soltanto su Windows. Prima di compilare, un controllo segue le inclusioni e segnala citazioni senza voce, chiavi duplicate e capitoli scritti e mai inseriti nel libro.

## Programmi che hanno cambiato il testo

Due script calcolano affermazioni del libro, e tutti e due hanno cambiato quello che il libro dice.

Il primo conta i tritoni contenuti nelle scale. L'idea di partenza era che la coppia di tritoni di una minore melodica bastasse a riconoscerla. Il conto dice di no: Do e Fa diesis minore melodica contengono la stessa coppia, Fa-Si e Mib-La. La ragione sta in una riga, perché un tritono divide l'ottava a metà e traslato di un tritono torna su sé stesso; nessun metodo basato sui soli tritoni potrà quindi distinguere una scala da quella a sei semitoni di distanza. Per le minori armoniche va peggio, quattro scale per ogni coppia.

Il secondo parte da una tonalità maggiore, trasforma in dominanti gli accordi di settima alterando una nota sola e legge la scala che ne risulta. Nella prima versione chiedeva a ogni dominante la quinta giusta, come fanno i manuali. Il libro sostiene invece che la dominante la fa il tritono fra terza e settima. Con la definizione del libro anche il settimo grado diventa dominante con una sola alterazione, e ne esce la scala napoletana minore, che fino a quel giorno era un argomento sospeso per mancanza di fonti. Da lì la regola: il codice usa le definizioni del libro, e un risultato strano si tratta prima come errore del programma e poi come scoperta.

## Che cosa vuol dire avere letto una fonte

Una parafrasi di uno studioso, trovata in un articolo altrui, era finita nelle note come se fossero parole sue. Da quell'errore vengono quattro livelli: letta per intero, letta in parte, verificata solo nei dati bibliografici, soltanto segnalata. Solo i primi due autorizzano a citare il contenuto; l'ultimo non dà diritto nemmeno alla voce in bibliografia.

```mermaid
flowchart TD
    C["Libri, in buona parte scansioni"] --> T{"Il PDF ha testo?"}
    T -->|"sì"| E["Estrazione del testo"]
    T -->|"no"| V["Lettura delle sole pagine utili"]
    T -->|"no"| O["OCR"]
    E --> N["Indice SQLite FTS5"]
    O --> N
    N --> G["Modello locale su GPU"]
    G --> A["Scheda automatica, non revisionata"]
    A --> R["Confronto con la pagina originale"]
    V --> F["Fonte con livello di verifica"]
    R --> F
```

Per cercare un argomento nei primi 29 libri è bastata quasi sempre l'estrazione del testo con `pdftotext`; sei hanno richiesto di guardare le pagine. Quando il compito è diventato leggere tutto il corpus è entrato un modello linguistico locale. Non riporta citazioni proprie: indica il numero di un frammento e il programma copia da lì il testo originale, così una citazione inventata non passa. L'interpretazione può comunque essere sbagliata, ed è successo, quindi le schede automatiche nascono non revisionate.

Il modello gira su una macchina con GPU condivisa, dove i testi non devono lasciare tracce. Tenerli in una cartella in memoria sembrava sufficiente finché non si è considerato lo swap, che la memoria la scrive su disco. Ora il servizio parte solo se swap e sospensione sono esclusi per il suo processo, e il kernel, attraverso Landlock, gli nega di scrivere sul disco.

## Stato

Il lavoro di ottobre e novembre 2026 è stato quasi tutto lettura. La sequenza decisa è finire il corpus, sistemare l'indice, poi riprendere la stesura un pezzo alla volta. L'ultimo punto di ripresa è del 12 novembre, con una fonte ancora aperta; da allora il repository ha ricevuto solo manutenzione. Quanto sia avanzato il testo non si vede da qui, ed è voluto.
