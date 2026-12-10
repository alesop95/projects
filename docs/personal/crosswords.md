# crosswords

Costruttore di cruciverba all'italiana che gira nel browser, senza server.

- **Repository**: [alesop95/crosswords](https://github.com/alesop95/crosswords)
- **Tecnologie**: TypeScript, Vite, Web Worker
- **Periodo**: 07/2026, concluso

Costruttore di cruciverba all'italiana che gira nel browser, senza server: tutto il lavoro resta sulla macchina dell'utente. Si disegna lo schema (caselle nere libere, simmetria facoltativa, da 5x5 a 25x25), si riempie la griglia in automatico o parola per parola, si scrivono le definizioni, si salva in formato ipuz e si stampano schema e soluzione in A4. L'app è online su [alesop95.github.io/crosswords](https://alesop95.github.io/crosswords/) e si ripubblica con GitHub Actions a ogni push.

Il riempimento automatico è un risolutore a vincoli (backtracking con euristica MRV, forward checking e consistenza d'arco) eseguito in un Web Worker, così l'interfaccia resta reattiva e il riempimento si può interrompere. Il dizionario, circa 350.000 voci, è generato da Morph-it! e pesato con le frequenze di itWaC, così il risolutore preferisce le parole comuni. Il repository documenta anche il quadro normativo e fiscale italiano per la vendita di cruciverba alle riviste. La versione 1 è chiusa.
