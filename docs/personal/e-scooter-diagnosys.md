# e-scooter-diagnosys

Diagnosi da utente finale di un difetto in garanzia sulle batterie di uno scooter elettrico.

- **Repository**: [alesop95/e-scooter-diagnosys](https://github.com/alesop95/e-scooter-diagnosys)
- **Tecnologie**: Python, RapidOCR, grafici SVG, HTML verso PDF con chrome-headless-shell
- **Periodo**: 07/2025 - in corso

Diagnosi, da utente finale, di un difetto in garanzia sulle due batterie estraibili di uno scooter elettrico, condotta con i soli strumenti di un utente: l'app del costruttore, il cruscotto e un telefono. Circa sedici mesi di osservazioni, divisi in cinque finestre di rilevazione fra luglio 2025 e novembre 2026, diventano serie di dati confrontabili, ragionate sul numero di serie di ciascun pacco e non sull'etichetta dell'app. La quarta finestra fa da esperimento naturale: il pacco sospetto è sostituito con uno del centro assistenza, e i sintomi che restano indicano che il difetto principale sta nel veicolo e non nei pacchi.

La parte ripetitiva è automatizzata in Python: un lettore delle schermate dell'app con OCR locale, che sulla quarta finestra riproduce la trascrizione manuale nel 94 per cento di 885 valori e segnala come incerti quasi tutti quelli che sbaglia, un catalogo di foto e filmati con hash e istante di scatto, e un comando che rigenera grafici, tabelle e documenti dai dati con otto controlli di coerenza. Il repository pubblica metodo e codice; foto, documenti consegnati e dati personali restano fuori da git, e un controllo automatico blocca ogni commit con un dato identificativo. Il caso è aperto e il progetto è in aggiornamento.
