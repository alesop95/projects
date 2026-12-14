# pok--competitive-teambuilder

Generatore di squadre competitive con regole deterministiche, in TypeScript.

- **Repository**: [alesop95/pok--competitive-teambuilder](https://github.com/alesop95/pok--competitive-teambuilder)
- **Tecnologie**: Node.js 20, TypeScript, Fastify, Vite
- **Periodo**: 06/2026, fermo

Uno strumento in Node.js e TypeScript che genera proposte di squadre Pokémon competitive per il formato Pokémon Champions, a partire dal roster disponibile in una stagione. Ragiona sulla composizione della squadra con tagging e scoring deterministici, senza simulare le lotte: i ruoli si deducono da statistiche, abilità e movepool, i candidati si valutano per sinergia e copertura dei tipi rispetto ai metadati correnti, e l'output riporta per ogni squadra una motivazione, le debolezze previste e i probabili counter. Dati di gioco, tabella dei tipi e calcolo del danno vengono dall'ecosistema open source di Pokémon Showdown (`@pkmn/dex`, `@smogon/calc`), e le regole del formato dalla mod Champions mantenuta dalla community di Showdown.

La logica di gioco è separata dai dati di stagione, così che una nuova stagione si supporti aggiornando i file JSON e YAML senza toccare il motore. Il motore di tagging e generazione funziona da CLI e, per l'uso locale, dietro un server Fastify; un secondo livello opzionale, che arricchirebbe la motivazione tramite l'API di Claude, è previsto ma non implementato: per ora resta il testo deterministico. Una versione web statica costruita con Vite esegue il motore interamente nel browser, salva lo storico delle squadre in IndexedDB ed è predisposta per l'hosting su GitHub Pages. Lo scoring con il calcolo del danno raffinato è ancora da completare, e una modalità di costruzione manuale della squadra, con suggerimenti del motore per gli slot vuoti, è progettata ma non realizzata.
