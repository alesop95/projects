# trader-bot

Prototipo di bot di trading per Interactive Brokers, mai messo in funzione.

- **Repository**: [alesop95/trader-bot](https://github.com/alesop95/trader-bot)
- **Tecnologie**: Python, Docker, IB Gateway, PostgreSQL, Prometheus, Grafana
- **Periodo**: 06/2026, fermo

Un bot che dovrebbe comprare e vendere azioni da solo attraverso Interactive Brokers. Il codice è del 15 e 16 giugno 2026 e non ha mai fatto un'operazione, nemmeno simulata: non esistono risultati, né buoni né cattivi. Rileggendolo a dicembre ho trovato che, così com'è, non potrebbe aprire una posizione. Lo racconto più sotto, perché è la parte più istruttiva.

## Una strategia divisa in sei ruoli

Il progetto separa le decisioni che di solito finiscono in un'unica funzione: quali titoli guardare, quando entrare, quanto comprare, quali segnali preferire se sono troppi, come mandare l'ordine, quando uscire. Ogni ruolo è un'interfaccia e `StrategyComposer` li mette in fila senza sapere che cosa fanno. Cambiare il modo di dimensionare una posizione non tocca la logica di ingresso, e ciascun pezzo si prova senza un broker.

La strategia scritta è una sola, volutamente scolastica: entra quando la media mobile esponenziale a 9 periodi supera quella a 21, se RSI e MACD sono d'accordo, su barre da cinque minuti. Lavora su 22 titoli fra Stati Uniti, Germania e Paesi Bassi. Italia e Francia sono escluse perché tassano ogni acquisto, e con operazioni brevi quella tassa peserebbe su ognuna.

```mermaid
flowchart TD
  Y["yfinance, storico iniziale"] --> M["Barre da 5 minuti"]
  G["IB Gateway, barre da 5 secondi"] --> M
  M -.-> I["Indicatori, non collegati"]
  I -.-> S["Segnale di ingresso"]
  F["Filtro dei titoli"] --> S
  S --> Q["Quantità e priorità"]
  Q --> R{"Controllo del rischio"}
  R -->|"bloccato"| N["Nessun ordine"]
  R -->|"approvato"| O["Ordine limit"]
  O --> E["Eseguito"]
  E --> P["Stop sul server del broker"]
  E --> D["PostgreSQL e Telegram"]
```

## Che cosa succede se il bot muore

È la domanda che ha deciso buona parte del disegno. IB Gateway si riavvia ogni notte, e un programma che tiene lo stop in memoria lascia la posizione scoperta proprio mentre è spento. Qui, appena un acquisto viene eseguito, parte un ordine di stop valido fino a revoca: vive sui server del broker e resta attivo anche a bot fermo. La riconnessione riprova a intervalli crescenti, da 30 secondi a 5 minuti.

Gli ordini della strategia sono sempre limit, a un prezzo dello 0,1% peggiore dell'ultimo, per mettere un tetto a quanto si paga in più. L'unica eccezione è lo script di emergenza, che chiude a mercato, gira in prova se non gli si dice altro e chiede una conferma scritta.

Prima dell'invio ogni ordine passa dal controllo del rischio, che lo blocca se la perdita del giorno o il numero di posizioni superano il limite e lo riduce se è troppo grande. Lo storico iniziale arriva da yfinance e non dal broker, che accetta 60 richieste ogni dieci minuti.

## Quaranta test verdi e un pezzo mancante

La funzione che calcola medie, RSI e MACD esiste, in `features/pipeline.py`. Nessuno la chiama. La strategia riceve le barre grezze, cerca la colonna `EMA_9`, non la trova e va in errore a ogni ciclo.

I test non se ne accorgono perché costruiscono da soli una tabella con gli indicatori già dentro: verificano la regola di ingresso e danno per fatto ciò che la alimenta. Non se ne accorgerebbe nemmeno l'interruttore di sicurezza, che dopo cinque errori dovrebbe fermare tutto. Il registro delle strategie cattura l'eccezione e la scrive nel log, quindi a chi conta gli errori non arriva niente. Ci sono 40 test su dimensionamento, rischio e segnali; ne manca uno che faccia passare delle barre vere da un capo all'altro.

La stessa lettura ha trovato un secondo difetto, più serio se il bot operasse: quando la strategia decide di uscire vende le azioni ma non cancella lo stop rimasto dal broker, che potrebbe scattare più tardi su titoli già venduti.

## Quello che c'è e quello che manca

Python 3.12 con `ib-async`, PostgreSQL con migrazioni Alembic, metriche per Prometheus e Grafana, sei servizi in Docker Compose. A ogni push GitHub Actions esegue i test e poi prova a pubblicare su un server che non è mai stato creato: nell'esecuzione del 22 dicembre 2026 i test passano e il rilascio fallisce.

Mancano un backtest, per cui `vectorbt` è dichiarato fra gli strumenti di sviluppo e mai usato, e le due settimane di conto simulato che il piano mette come condizione minima. Finché non ci sono, della strategia non si può dire se funzioni. Il primo lavoro, se lo riprendo, è collegare gli indicatori insieme al test che avrebbe dovuto accorgersene.
