# fiscal-toolkit

Dal lordo al netto di un dipendente in Italia, con ogni voce legata alla sua norma.

- **Repository**: [alesop95/fiscal-toolkit](https://github.com/alesop95/fiscal-toolkit)
- **Tecnologie**: Node.js, TypeScript, SQLite (node:sqlite), Vitest
- **Periodo**: 07/2026 - in corso

Strumento personale per capire la fiscalità di un lavoratore dipendente in Italia: dal lordo annuo (RAL) al netto, con il peso di IRPEF, detrazioni, cuneo fiscale, contributi INPS e addizionali. Il calcolo è deterministico e spiegabile: ogni voce del risultato porta il parametro usato e la norma da cui viene. I parametri stanno in file versionati per anno d'imposta, aggiornati a mano a ogni Legge di Bilancio, e si verificano contro il testo di legge indicizzato dal progetto legal-consultant.

Stato: il motore di calcolo per il 2025 e il 2026 è completo e coperto da test, con una CLI e una prima interfaccia locale che mostrano la composizione della retribuzione e il confronto fra anni. Il motore calcola anche la previdenza complementare: la deduzione dei versamenti entro il tetto dell'anno, la parte non dedotta da comunicare al fondo e il risparmio d'imposta, che fra 32.000 e 40.000 euro di imponibile 2026 vale circa 57 centesimi per euro versato perché si somma al calo del cuneo e delle detrazioni. Il confronto fra lavoro dipendente e partita IVA è previsto ma non ancora implementato. La fase successiva, la lettura dei documenti fiscali reali (Certificazione Unica, cedolini), non è iniziata. Non è consulenza fiscale. Include un modulo opzionale in Python, confluito il 2026-12-03 da un progetto separato, che scarica le transazioni PayPal attraverso la REST API e ne estrae i dati contabili verso Excel o Google Sheets.
