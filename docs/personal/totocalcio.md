# totocalcio

Brief di ricerca, senza codice, per un dataset storico del Totocalcio.

- **Repository**: [alesop95/totocalcio](https://github.com/alesop95/totocalcio)
- **Tecnologie**: nessuna ancora: brief di ricerca senza codice
- **Periodo**: 06/2026, fermo

Un'idea messa per iscritto a giugno 2026 e lasciata lì. Non c'è codice e non c'è un dataset: c'è un documento che riordina degli appunti sul Totocalcio e dice che cosa andrebbe costruito per controllarli con i numeri. Non produce pronostici, e niente di quello che segue fa vincere.

## La domanda

Chi gioca un sistema parte da tutte le colonne possibili e ne toglie una parte con delle condizioni, per esempio un numero minimo di pareggi. I programmi che ho guardato lo fanno con quadri AND e OR e dicono quante colonne restano. Quello gratuito preso a riferimento non mostra quali, né quanto spesso la condizione si è verificata davvero.

Il brief chiede di mettere accanto le due misure: quante colonne taglia una condizione e in quale percentuale dei concorsi passati era vera. Se una condizione tiene il 40% delle colonne e si avvera il 40% delle volte, ha ridotto la spesa e la probabilità nella stessa misura, e non ha dato alcun vantaggio. È il primo confronto da fare su ogni idea degli appunti.

## Su quali partite si può contare

Nelle formule attuali una parte delle partite è uguale per tutti e il resto lo sceglie il giocatore. Una statistica sulla colonna intera mescolerebbe quindi schedine diverse: ha senso solo sulle partite comuni.

| Formula | Partite comuni | A scelta | Combinazioni sulle comuni |
|---|---|---|---|
| 13 | 8 | 5 | 6.561 |
| 11 | 7 | 4 | 2.187 |
| 9 | 6 | 3 | 729 |
| Classico a 14 | 14 | nessuna | 4.782.969 |

I bollettini ufficiali sono disponibili da gennaio 2022, circa uno a settimana. Sono poche centinaia di concorsi contro migliaia di combinazioni: la frequenza di una singola colonna non dice niente, e si possono studiare soltanto proprietà aggregate, come il numero di pareggi o la somma dei segni.

```mermaid
flowchart TD
  B["Bollettini ufficiali dal 2022"] -.-> D["Dataset dei concorsi, previsto"]
  D -.-> S["Statistica sulle partite comuni, prevista"]
  C["Condizione scelta"] -.-> T["Colonne tagliate, previsto"]
  C -.-> S
  S -.-> K["Confronto fra taglio e frequenza, previsto"]
  T -.-> K
  K -.-> V["Vista delle colonne rimaste, prevista"]
```

## Dove si è fermato

Prima dello schema del dataset, che è il primo passo. Restano aperti anche due punti del brief: capire alcuni metodi su Excel citati da fonti esterne e poco spiegati, e verificare se la schedina classica a 14 si gioca ancora. Da allora nel repository sono cambiati solo gli strumenti di lavoro.
