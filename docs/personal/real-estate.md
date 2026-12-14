# real-estate

Valutazione dell'acquisto di un immobile in Italia, con workbook Excel a formule vive.

- **Repository**: [alesop95/real-estate](https://github.com/alesop95/real-estate)
- **Tecnologie**: Python, TypeScript, React, Cloudflare Workers, Excel
- **Periodo**: 08/2026 - in corso

Strumento locale per valutare l'acquisto di un immobile residenziale in Italia nelle tre destinazioni possibili: abitazione propria, messa a reddito e investimento. Produce un workbook Excel di ventun fogli con formule vive, un registro degli immobili in valutazione, una scheda di una pagina per la trattativa e una trattazione matematica in LaTeX di trentadue pagine che deriva ogni formula del modello. Ogni parametro fiscale porta la fonte e la data di verifica, e i limiti del modello sono dichiarati nella cella che li produce.

Il motore è una libreria Python 3.13 con openpyxl come unica dipendenza obbligatoria, usata da una sola riga di comando. Calcola le imposte di trasferimento nei quattro casi, l'ammortamento alla francese con rimborsi volontari e un percorso del tasso a gradini, il rendimento netto nominale e reale, il prezzo massimo sostenibile in forma chiusa e una simulazione del rischio su mille estrazioni con seme dichiarato, scritte come valori fissi nel workbook perché il risultato resti riproducibile. Le quotazioni OMI, i tassi della BCE e l'inflazione ISTAT entrano da moduli dedicati, e un modello locale via Ollama, opzionale, struttura il testo di un annuncio. La verifica apre il workbook con Excel via COM e cerca le celle in errore, e 107 test automatici coprono motore, struttura del workbook e simulazione del rischio.

Lo strumento locale è funzionante. Da settembre 2026 è in sviluppo, su un ramo separato, un'applicazione web autenticata su Cloudflare, con un motore TypeScript riscontrato su 211 vettori prodotti dal motore Python, un Worker con rotte autorizzate e un'interfaccia React; a metà settembre erano pronte due delle sei aree previste più l'amministrazione, e l'applicazione non è ancora in rete. Il registro degli immobili e i documenti di trattativa non sono versionati.
