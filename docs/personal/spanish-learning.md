# spanish-learning

Tutoraggio di spagnolo costruito su Claude Code e su una knowledge base locale.

- **Repository**: [alesop95/spanish-learning](https://github.com/alesop95/spanish-learning)
- **Tecnologie**: Claude Code, Python, base di conoscenza locale; previsto: Anki
- **Periodo**: 07/2026, fermo

Un tutor di spagnolo con un solo studente, che sono io. Non c'è un'applicazione: ci sono tre agenti di Claude Code, tre comandi, due script Python e un catalogo di fonti. L'ho messo in piedi il 6 e 7 luglio 2026 ed è fermo alla prima delle undici unità previste.

## Tre agenti che non fanno lo stesso mestiere

Un modello linguistico lo spagnolo lo sa già, e proprio per questo può spiegare qualunque cosa senza dire da dove viene. Qui il tutor non può insegnare a memoria. Chiede gli estratti a `kb-retriever`, che ha soltanto strumenti di lettura e deve dichiarare quando i libri non coprono la domanda, e costruisce la lezione su quelli, citando la voce di `SOURCES.md` da cui arrivano. A fine unità passa la mano a `examiner`, che fa una domanda di produzione, mai a scelta multipla, e aspetta la risposta prima di spiegare.

`examiner` separa anche due tipi di errore. Chi non ricorda una parola ha bisogno di ripassarla; chi la ricorda e la usa nel momento sbagliato ha bisogno di altra pratica, e una scheda in più non lo aiuta. Un'unità senza questa verifica non si può segnare come completata.

```mermaid
flowchart TD
  S["Studente"] -->|"/learn"| T["Agente tutor"]
  T --> K["Agente kb-retriever"]
  T --> E["Agente examiner"]
  T --> F["Catalogo SOURCES.md<br/>SESSION-LOG.md"]
  K --> C["Cache Markdown con indice"]
  L["Libri e documenti, fuori da git"] --> D["doc-ingest.py"]
  D --> C
  E -->|"domanda e correzione"| S
  E -.-> A["Anki, previsto"]
```

I tre agenti e i comandi arrivano da un pacchetto del mio template per progetti con agenti. Di questo progetto sono il catalogo delle fonti, l'obbligo di citarlo, il registro delle sessioni con la durata reale e il mazzo per Anki.

## I libri si leggono una volta sola

`doc-ingest.py` converte PDF, documenti e fogli in Markdown sul computer, senza chiamare un modello, e tiene un'impronta SHA-256 di ogni file per non riconvertire quelli invariati. L'agente apre prima l'indice e poi la sola sezione che serve. Avevo valutato un recupero semantico con vettori e grafo, `knowledge-mcp`: per undici libri digitali l'ho rimandato, perché chiedeva un ambiente in più da mantenere e l'indice bastava. Un volume era una scansione e restituiva testo vuoto; sotto i 200 caratteri estratti lo script passa all'OCR con Tesseract in inglese e spagnolo.

Il repository è pubblico e i libri sono protetti da copyright, quindi in git entra soltanto il catalogo con titoli, autori ed edizioni. Per lo stesso motivo non c'è il mazzo compilato: c'è lo script che lo genera, con la lista dei falsi amici dentro.

Quel mazzo l'ho scritto perché su AnkiWeb non ne ho trovato uno per chi parte dall'italiano. Contiene 18 falsi amici, come `burro` che è l'asino e `guardar` che significa conservare, e 4 interferenze grammaticali. Non tutte le schede sono buone: `aula` e `presunto` significano quasi la stessa cosa nelle due lingue, e `squadra` in spagnolo non esiste. Vanno sostituite prima di usarlo.

## La prima lezione

Saluti e presentazioni, in una sessione da 10-15 minuti, su estratti di tre libri della raccolta. La verifica ha trovato tre errori, tutti di applicazione: la grammatica era giusta, la formula stava nel punto sbagliato della conversazione. Il secondo passaggio ha usato una situazione diversa, di mattina e in registro formale, per controllare che non stessi ripetendo la risposta appena corretta. Superato quello, l'unità è stata chiusa.

È l'unica prova che il ciclo funziona, ed è una prova su una persona e su un'unità.

## Che cosa manca

Anki non è mai stato collegato: il server MCP è configurato, ma l'applicazione e il suo plugin non sono installati. Senza, la cadenza del ripasso la decide lo studente, e la ripetizione dilazionata resta sulla carta. L'unità sui falsi amici è preparata e non svolta.

C'è poi un guasto che ho trovato rileggendo il progetto a dicembre 2026. A ottobre ho aggiornato `doc-ingest.py` dal template senza portare il modulo che gestisce la cache, e da allora lo script si ferma al primo file. Anche la cache di luglio non è più sul disco: per riprendere bisogna prima ripristinare quel modulo e rigenerarla.
