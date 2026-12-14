# retrogame-mod-pok-dev

Ricerca e codice per trasferire dati di gioco fra console e generazioni diverse.

- **Repository**: [alesop95/retrogame-mod-pok-dev](https://github.com/alesop95/retrogame-mod-pok-dev)
- **Tecnologie**: Python, C# con PKHeX.Core, formati di salvataggio delle generazioni 1-3
- **Periodo**: 08/2026 - in corso

Ricerca tecnica, codice e procedure per leggere, verificare e trasformare dati Pokémon fra console e generazioni diverse, con l'obiettivo di completare una collezione in Pokémon Home partendo da cartucce e console possedute. Il repository è diviso in undici sottoprogetti che avanzano in parallelo, dal modding del Nintendo 3DS e dal dump delle cartucce alla sostituzione della batteria, dal trading wireless locale con Nintendo Switch alla ricreazione delle distribuzioni e degli eventi storici.

La parte tecnica centrale è una referenza byte per byte dei formati delle prime tre generazioni, con strutture di box e squadra, codifiche dei nomi, checksum, cifratura e protocollo del cavo Link, insieme alla libreria Python pokebridge, che legge e scrive strutture e salvataggi di quelle generazioni e ha prove di simmetria byte per byte e un modulo che sintetizza il passaggio dei dati dalla terza alla quarta generazione, tenuto come referenza e non più usato per produrre lotti (ADR-082), che ora passano da PKHeX.Core. Il caso di un salvataggio di Pokémon Smeraldo documenta la correzione di un inventario corrotto, con ricomposizione degli slot, ricalcolo dei checksum di sezione e verifica della scrittura per rilettura. Cataloghi e tabelle sono generati da strumenti riproducibili, e i lotti più recenti sono generati e controllati con la libreria PKHeX.Core.

Un registro unico delle fonti indica per ciascuna che cosa documenta e con quale affidabilità, e distingue le fonti lette da quelle soltanto catalogate. Il progetto è attivo: a dicembre 2026 il controllo prima di Bank conta 8525 esemplari passati a HOME, con un altro giro ancora da produrre. I salvataggi e i dump personali restano fuori da git.
