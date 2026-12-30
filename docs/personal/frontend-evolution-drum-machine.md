# frontend-evolution-drum-machine

Corso sull'evoluzione del frontend: la stessa drum machine scritta sedici volte, dallo script unico alla piattaforma del 2026.

- **Repository**: [alesop95/frontend-evolution-drum-machine](https://github.com/alesop95/frontend-evolution-drum-machine)
- **Tecnologie**: JavaScript, TypeScript, React, Next.js, Svelte, Web Audio API, Webpack, Vite, Node.js, SQLite
- **Periodo**: 12/2026, concluso

Una drum machine con sedici tasti, scritta sedici volte: dal singolo script del browser a un'applicazione con server e database. L'aspetto resta quello della prima versione, così l'unica cosa che cambia è il codice. Attorno c'è un corso in italiano di 27 moduli e 26 laboratori, che per ogni passaggio chiede quale limite ha superato e quale costo ha portato.

L'idea viene dal corso Advanced Coding Tools and Methodologies del Politecnico di Milano, anno accademico 2018/19, lo stesso del [guanto che armonizza una tastiera](gesture-glove-harmonizer.md): la drum machine di allora, in HTML, CSS e JavaScript puro, precede di anni gli assistenti AI per il codice. La tappa 0 segue il documento di quel corso. Il resto è recente: le tappe da 1 a 8 usano anche versioni di React e Next.js uscite dopo, le tappe 9 e 10 e le cinque macchine ponte sono di dicembre 2026.

## Che cosa ha portato ogni passaggio

La tabella prende sei delle sedici macchine. Il peso è il JavaScript compresso che arriva al browser.

| Macchina | Limite superato | Costo introdotto | Peso |
|---|---|---|---:|
| Tappa 0, script unico | nessuno, è la partenza | stato globale, vista aggiornata a mano | 5,7 kB |
| Tappa 4, moduli ES | dipendenze non analizzabili | una configurazione da mantenere | 2,7 kB |
| Tappa 5, React nel browser | vista aggiornata a mano | una libreria da scaricare prima | 49,0 kB |
| Tappa 7, Next.js statico | pagina vuota prima dello script | contenuto da rigenerare | 90,1 kB |
| Tappa 10, client e server | ritmo chiuso in un solo browser | conflitti, rete, sicurezza | 109,3 kB |
| Ponte E, senza build | catena di strumenti | vista di nuovo a mano | 9,0 kB |

I pesi li ho rimisurati perché il materiale di partenza dava circa 150 KB alla tappa con React e 80 a quella con Next.js: confrontava un valore non compresso con uno quasi compresso. Con la stessa unità il rapporto si rovescia. Anche il 2,7 della tappa 4 va letto con cautela, perché è minificata e la tappa 0 no.

## Il difetto che nessun framework toccava

Dalla tappa 0 alla 8 i colpi partono da `setInterval`, che aspetta il suo turno nella pagina. In una prova in Chrome con la pagina occupata a tratti, dopo 80 scatti il ritardo era di 1.252 millisecondi. La tappa 0 aveva anche un errore di aritmetica: trattava ogni passo come un battito intero e suonava quattro volte più lenta del tempo indicato.

La tappa 9 separa la domanda «che cosa suona» dalla domanda «quando».

```mermaid
flowchart TD
  U["Interfaccia React"] -->|"azione"| R["Riduttore puro"]
  R -->|"brano"| M["Motore audio"]
  T["Timer ogni 25 ms"] --> M
  M --> P["Pianificatore puro"]
  C["Orologio audio"] --> P
  P -->|"colpi dei prossimi 120 ms"| S["Sintesi Web Audio"]
  M -->|"passo che si sente"| U
```

Un timer impreciso si sveglia ogni 25 millisecondi e mette in calendario i colpi dei successivi 120 sull'orologio audio, che li esegue al momento giusto anche se la pagina è occupata. Una finestra più larga reggerebbe blocchi più lunghi, ma un passo spento all'ultimo suonerebbe lo stesso. Il pianificatore è una funzione che riceve il tempo come numero: si prova senza browser e senza aspettare. React resta fuori dal motore e si limita ad ascoltarlo.

## Due persone sullo stesso ritmo

La tappa 10 aggiunge un server Node.js con SQLite. Uno schema solo controlla i dati ricevuti dal server, dal client e dalla memoria del browser. Ogni salvataggio dichiara da quale versione parte, e il confronto sta nello stesso comando che scrive:

```sql
UPDATE ritmi SET nome = ?, brano = ?, versione = versione + 1, aggiornato = ?
WHERE id = ? AND versione = ? RETURNING *
```

Leggere prima e scrivere poi avrebbe lasciato un istante in cui un'altra scrittura poteva inserirsi. Se la versione è superata il server rifiuta, il client conserva il lavoro e propone di caricare l'altra versione. Non ci sono utenti, quindi il server ascolta soltanto sulla macchina locale.

## Come so che funziona

Le tappe originali restano con i loro difetti, che sono materia di studio; quattro hanno accanto una copia riparata. Un controllo confronta ogni estratto di codice citato nei moduli con il file da cui viene, e ogni laboratorio deve fallire senza soluzione e passare con la soluzione. GitHub Actions ripete tutto a ogni push su Linux, dove un file dimenticato o una maiuscola sbagliata si vedono.

Le prove della tappa 9 le ho messe alla prova a loro volta. Con 33 prove verdi ho rotto il codice in 18 modi: ne hanno scoperti 9. Aggiunte dodici prove, sono diventati 15. Oggi sono 50, più 108 nella tappa 10.

Il corso è completo e si avvia in locale; non c'è una versione in rete. Nel browser l'ho verificato solo in Chromium: mancano Firefox, Safari e un telefono vero.
