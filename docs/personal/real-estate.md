# real-estate

Valutazione dell'acquisto di un immobile in Italia, con workbook Excel a formule vive.

- **Repository**: [alesop95/real-estate](https://github.com/alesop95/real-estate)
- **Tecnologie**: Python, TypeScript, React, Cloudflare Workers, Excel
- **Periodo**: 08/2026 - in corso

Strumento locale per decidere se comprare un immobile residenziale in Italia, per abitarci, affittarlo o investire. Una riga di comando in Python tiene il registro degli immobili in valutazione e genera un workbook Excel di ventuno fogli e una scheda di una pagina per la trattativa; una trattazione in LaTeX deriva le formule. Da settembre 2026 lo stesso modello è anche un'applicazione web, scritta e provata in locale, non ancora in rete. Progetto e codice sono miei.

## Un modello scritto tre volte

Le stesse imposte, la stessa rata e lo stesso rendimento esistono in Python, nelle formule di Excel e in TypeScript. Quasi tutto il lavoro di verifica serve a impedire che le tre versioni dicano numeri diversi.

```mermaid
flowchart TD
  P["parametri.py: aliquote con fonte e data"] --> M["Motore Python"]
  P --> X["Generatore openpyxl"]
  X --> W["Workbook Excel a formule vive"]
  M --> G["genera-motore.py"]
  P --> G
  G -->|"parametri"| T["Motore TypeScript nel browser"]
  G -->|"casi di riscontro"| V["Prove Vitest"]
  V --> T
  W -->|"valori letti da Excel"| Y["Prove pytest"]
  Y --> M
  R["Interfaccia React"] --> T
  R --> K["Worker Hono"]
  K --> D[("D1")]
  A["Cloudflare Access (previsto)"] -.-> K
```

La prima interfaccia è un foglio di calcolo perché uno strumento del genere serve a fare domande. Con le formule vive si cambia il prezzo o il tasso e si vede subito l'effetto; con i soli risultati andrebbe rilanciato Python a ogni ipotesi. Streamlit avrebbe dato la stessa interattività al prezzo di un processo sempre acceso. Pandas e un database sono rimasti fuori: gli immobili sono poche decine, e un CSV si apre e si corregge a mano.

I rendimenti hanno come denominatore il costo totale e non il prezzo, perché imposte, notaio e provvigione non tornano alla rivendita. Sul caso di prova quei costi valgono quasi un decimo del prezzo, e i risultati escono più bassi che negli annunci.

## Gli errori che non si vedono

openpyxl scrive le formule senza valutarle. Un nome non risolto si scopre solo aprendo il file, perciò uno script lancia Excel via COM, forza il ricalcolo ed elenca le celle in errore. Gli sbagli peggiori passano anche quel controllo.

Il primo foglio, il Cruscotto, prendeva il verdetto fra comprare e affittare da una cella indicata per coordinata. Le righe si erano spostate e quella cella era diventata il patrimonio finale di chi compra, quasi sempre positivo: il Cruscotto diceva «conviene comprare» mentre il foglio di dettaglio concludeva il contrario. Da allora i riferimenti fra fogli passano per nome definito: un nome sbagliato produce `#NOME?`, una coordinata sbagliata produce un numero credibile.

Anche il prezzo massimo da offrire era sbagliato: si otteneva dividendo per l'incidenza percentuale dei costi accessori, che però cresce quando il prezzo scende, perché notaio e imposte fisse restano fermi. Sul caso di prova usciva una cifra quasi tre volte troppo bassa. Ora si risolve un'equazione di primo grado, e una cella accanto ricalcola il rendimento a quel prezzo e mostra lo scarto, che deve essere zero.

## Chi ha ragione quando due motori divergono

Il motore Python è il riferimento, e `genera-motore.py` ne ricava ciò che serve al TypeScript: le aliquote, lette per introspezione così la legge di bilancio si aggiorna in un file solo, e 413 casi di riscontro. I 211 del motore di base coprono le combinazioni che cambiano ramo nel codice, più i limiti come tasso a zero o mutuo pari al prezzo. La tolleranza, un miliardesimo, è stata fissata prima di guardare gli scarti. Alla prima corsa il generatore si è fermato su una divisione per zero nel tasso interno di rendimento, raggiunto da una funzione Python che nessuno chiamava.

I casi generati dimostrano che i due motori concordano, non che abbiano ragione. Per questo esiste il terzo testimone: i valori letti da Excel, fissati nelle prove. A dicembre il confronto ha trovato errori da entrambe le parti. Il motore scaricava sull'inquilino una quota di condominio anche negli affitti brevi, dove un inquilino stabile non c'è. Il foglio leggeva il debito finale come minimo della colonna, falso quando il tasso sale tanto che la rata non copre più gli interessi.

La simulazione del rischio usa mille scenari estratti con un seme dichiarato. La funzione casuale di Excel cambia a ogni ricalcolo, e Python e JavaScript non estraggono gli stessi numeri: le estrazioni sono quindi un ingresso, congelate in un foglio nascosto e salvate accanto ai casi di riscontro. L'ultimo confronto con Excel, il 27 dicembre 2026, ha dato uno scarto relativo massimo di 5,6e-12 su 324 valori.

## L'applicazione web

Il calcolo gira nel browser; il Worker conserva gli input e non i risultati. Le aree sono sei, dall'immobile al portafoglio, e ogni organizzazione vede solo i propri immobili. Una rotta sui dati si registra solo dichiarando il ruolo che richiede, e il suo codice riceve un contesto già autorizzato. Chi amministra la piattaforma crea le organizzazioni e non ne legge gli immobili. Un salvataggio porta la versione da cui è partito. Se nel frattempo un collega ha scritto, il server risponde 409 e l'interfaccia unisce le due versioni campo per campo, senza risalvare da sola.

| Alternativa a Cloudflare | Perché è stata scartata |
|---|---|
| Firebase | il piano gratuito non esegue codice lato server |
| Supabase | sospende i progetti gratuiti dopo una settimana ferma |
| Vercel | il piano gratuito esclude l'uso commerciale |

Il criterio era che oltre la soglia gratuita arrivasse un errore e mai un addebito. Ha retto a metà: il controllo degli accessi di Cloudflare chiede un metodo di pagamento anche sul piano gratuito.

## A che punto è

Il 29 dicembre 2026 passano 350 prove Python e 526 dell'applicazione, di cui 91 dentro il runtime di Cloudflare con un database D1 locale. Mancano la messa in rete e l'uso reale al posto del foglio. Il servizio esterno per i dati catastali è stato provato soltanto su risposte costruite. Le aliquote sono riviste al 28 agosto 2026, quindi la legge di bilancio 2027 e il nuovo testo unico dei redditi sono ancora da recepire. Per uffici e negozi solo l'IMU segue la regola giusta.

Il registro degli immobili e i documenti di trattativa restano fuori dal repository. Il prelievo di un annuncio rispetta `robots.txt`, e se il file non si legge rinuncia. Il testo lo può strutturare un modello su Ollama, tenuto in casa perché quali immobili si guardano, e a che prezzo, è già un'informazione riservata.
