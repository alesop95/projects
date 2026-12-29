# frontend-evolution-drum-machine

Corso sull'evoluzione del frontend: la stessa drum machine scritta sedici volte, dallo script unico alla piattaforma del 2026.

- **Repository**: [alesop95/frontend-evolution-drum-machine](https://github.com/alesop95/frontend-evolution-drum-machine)
- **Tecnologie**: JavaScript, TypeScript, React, Next.js, Svelte, Web Audio API, Webpack, Vite, Node.js, SQLite
- **Periodo**: 12/2026, concluso

Il progetto nasce al Politecnico di Milano nell'anno accademico 2018/19, nel corso Advanced Coding Tools and Methodologies, lo stesso del [guanto che armonizza una tastiera](gesture-glove-harmonizer.md): una drum machine in HTML, CSS e JavaScript puro, scritta anni prima degli assistenti AI per il codice. Nel 2026 è diventata un percorso completo.

La stessa drum machine scritta sedici volte, dal singolo script del browser alla piattaforma web del 2026, per capire quale problema ha reso necessaria ogni tecnologia. L'aspetto non cambia mai: cambia ciò che sta dietro. Undici tappe seguono la linea principale, dallo script unico ai moduli AMD, CommonJS ed ES, poi React nel browser, sul server, in generazione statica e con i componenti server, fino a un'applicazione con API e database. Cinque macchine ponte coprono i passaggi saltati: jQuery, Backbone, React a classi con Redux, i segnali con Svelte 5 e la piattaforma nativa senza build.

Intorno alle macchine c'è un corso in italiano di 27 moduli e 26 laboratori. Le tappe da 0 a 8 sono il materiale di partenza: la prima segue il corso universitario, quelle con React e Next.js usano versioni uscite dopo. Restano come erano, difetti compresi: ogni modulo spiega che cosa correggere e perché, e quattro tappe hanno accanto una copia riparata. Le tappe 9 e 10 e i ponti sono scritti per il corso. La tappa 9 separa il motore audio da React e programma i colpi in anticipo sull'orologio audio, mentre le tappe precedenti dipendevano da `setInterval`; la tappa 10 aggiunge un server Node.js con SQLite e uno schema di validazione condiviso con il client. Una vetrina locale fa suonare le macchine e mostra i file che le generano. Il JavaScript che arriva al browser è misurato tappa per tappa: da 2,7 kB compressi con i moduli ES a 109,3 kB con l'applicazione completa.

A ogni push GitHub Actions esegue le prove su una macchina pulita: controlla che gli estratti di codice dei moduli coincidano con i file da cui vengono, verifica che ogni laboratorio fallisca senza soluzione e passi con la soluzione, e costruisce le applicazioni. Il corso è completo e si avvia in locale; non c'è una versione in rete. Le verifiche nel browser sono state fatte in Chromium: Firefox, Safari e i telefoni non sono ancora stati provati.
