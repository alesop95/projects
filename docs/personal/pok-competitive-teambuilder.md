# pok--competitive-teambuilder

Generatore di squadre competitive con regole deterministiche, in TypeScript.

- **Repository**: [alesop95/pok--competitive-teambuilder](https://github.com/alesop95/pok--competitive-teambuilder)
- **Tecnologie**: Node.js 20, TypeScript, @smogon/calc, Fastify, Vite, Vitest
- **Periodo**: 06/2026, fermo

Dato l'elenco dei Pokémon ammessi in una stagione di Pokémon Champions, questo programma propone squadre da sei per le lotte in doppio, con strumenti, mosse, statistiche e una spiegazione di dove la squadra è debole. Non simula partite: applica regole esplicite e un calcolo del danno vero. È in TypeScript, pubblico e con licenza MIT. Il codice è di giugno 2026 e il lavoro è fermo da allora, a parte il progetto di una seconda modalità.

## Il percorso di una squadra

```mermaid
flowchart TD
  S["Roster e legalità in JSON"] --> T["Ruoli da statistiche, abilità e mosse"]
  D["Dati e regole di Showdown"] --> T
  M["Minacce della stagione in YAML"] --> V["Punteggio di forza"]
  T --> V
  D --> V
  V --> G["Nucleo per archetipo e riempimento"]
  G --> B["Set completi e controllo di legalità"]
  B --> R["Motivazione testuale"]
  R --> C["Riga di comando"]
  R --> F["Server Fastify"]
  R --> W["Browser con Vite"]
```

I ruoli si assegnano con regole leggibili: un Pokémon con velocità base fino a 60 e un attacco da almeno 100, per esempio, è adatto alle squadre Trick Room. Il generatore prende il Pokémon più forte per ciascun ruolo dell'archetipo e riempie i posti liberi uno alla volta, cercando di non accumulare la stessa debolezza su tre membri.

La prima versione era pensata in Python. È passata a TypeScript prima di cominciare perché dati, tabella dei tipi e calcolatore di danno di Pokémon Showdown sono già pacchetti npm: da Python ogni chiamata avrebbe attraversato un processo Node.

## Cinque squadre con lo stesso Pikachu

Il primo generatore premiava chi aveva più ruoli e più resistenze. Risultato: Pikachu, Raichu, Slowbro e Ariados in tutte e cinque le proposte. I dati erano corretti; sbagliato era il criterio di scelta.

Ora ogni candidato riceve un punteggio di forza prima di entrare in gioco. Il 40% è il danno medio che infligge alle 17 minacce della stagione, calcolato con `@smogon/calc`; il resto pesa copertura difensiva, resistenza, somma delle statistiche e velocità. Un attaccante fragile come Pyroar risultava ancora troppo alto, ed è il motivo per cui resistenza e velocità sono entrate nella formula in un secondo momento. Chi è già comparso in una proposta perde punti nella successiva.

I pesi sono scelti a mano. Nessuno li ha tarati sui risultati di tornei veri, quindi il punteggio ordina le proposte e non prevede quante partite si vincono.

## Lo stesso motore senza server

Serviva un posto gratuito dove tenere l'applicazione. Un server gratuito si addormenta e perde i file a ogni rilascio, quindi il motore è stato spostato nel browser. L'unico ostacolo era la lettura dei file di stagione dal disco: ora passa da un'interfaccia con tre metodi, che in Node usa il filesystem e nel browser usa `fetch` e IndexedDB.

```ts
export interface DataSource {
  readText(relPath: string): Promise<string>;
  writeText(relPath: string, content: string): Promise<void>;
  list(relDir: string): Promise<string[]>;
}
```

La prova di fattibilità ha misurato tre squadre in circa 650 millisecondi e un pacchetto da 1,9 MB compressi, quasi tutti dati di gioco. L'interfaccia è rimasta in HTML e TypeScript senza React, perché quattro pagine già funzionanti non giustificavano una riscrittura. Il flusso di pubblicazione su GitHub Pages esiste, ma il 30 dicembre 2026 il sito non risultava attivo.

## Le regole di una stagione che nessuno aveva ancora scritto

La comunità di Showdown mantiene un modulo per Champions, ma al 30 giugno 2026 non ne aveva uno per il regolamento di quella stagione, l'M-B, rimasto in vigore fino al 2 settembre. L'elenco dei 208 Pokémon ammessi, in 283 forme, e gli strumenti legali arrivano quindi da Serebii con due script, da rileggere a mano. Le minacce vengono dalle statistiche d'uso di giugno. Cambiare stagione significa rigenerare i file JSON e YAML; il motore resta uguale.

C'è poi una differenza di unità. Champions distribuisce 66 punti statistica, 32 al massimo per voce, mentre Showdown ne usa 510 con un tetto di 252. Una sola coppia di funzioni converte nei due sensi, sia per il calcolo del danno sia per importare ed esportare squadre. La conversione arrotonda a multipli di otto, e un residuo di 4 punti in una squadra importata diventa 8.

## Che cosa manca

Le 40 prove Vitest coprono ruoli, calcolo, legalità, set, generazione e importazione; nell'ultima corsa registrata, del 30 giugno 2026, erano tutte verdi. La pubblicazione automatica compila ma non le esegue.

Il danno si calcola senza meteo quando si valuta il singolo Pokémon e ignora la riduzione delle mosse che colpiscono due bersagli. Alcune Mega recenti mancano nei dati a monte e non si possono proporre. Una motivazione scritta da un modello linguistico è prevista e non c'è: oggi il testo è composto da regole. La modalità Costruisci, dove si monta la squadra a mano e il motore suggerisce i posti vuoti, ha un documento di progetto e nessuna riga di codice.
