# Automazioni per la produzione linguistica

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2024 - in corso

**Ruolo**: IT Manager, sviluppatore di script, committente della nuova destinazione del backup su NAS

**Tecnologie**: PowerShell, AutoHotkey, Utilità di pianificazione di Windows, Python, spaCy, NLTK, openpyxl, condivisione di rete

## Contesto

Il lavoro dei project manager e dei traduttori passa per strumenti che non espongono sempre un'interfaccia programmabile, e per materiali da preparare prima della traduzione: siti scaricati, PDF, file XML, documenti Word ed Excel. Una parte di queste operazioni si ripeteva a mano per ogni progetto, e il backup delle memorie di traduzione è stato automatizzato.

## Cosa è stato fatto

Due gruppi di strumenti. Il primo, da ottobre 2024 a settembre 2025, è una raccolta di circa venti script Python per preparare il materiale da tradurre: estrazione del testo da HTML, PDF, XML, Word ed Excel, suddivisione di file Excel grandi, riduzione a campione di una memoria di traduzione, estrazione di n-grammi con spaCy e NLTK per individuare la terminologia ricorrente, controllo delle righe troppo lunghe, e flussi che estraggono il testo in uno scheletro con segnaposto numerati e lo reinseriscono dopo la traduzione, con conteggi di controllo prima e dopo. Gli script di estrazione e conversione e il flusso con lo scheletro sono miei; una cartella di script e una parte della documentazione sono di altri membri del team.

Il secondo, del novembre 2025, è il backup giornaliero delle memorie di traduzione dal server di condivisione dello strumento CAT: uno script PowerShell crea la cartella datata, riscrive il percorso di destinazione nel file di configurazione del lavoro, pilota con AutoHotkey lo strumento di esportazione del fornitore, che non ha un'interfaccia programmabile, scrive un registro con rotazione, applica una politica di conservazione in giorni e gira come attività pianificata; un test di configurazione verifica i prerequisiti prima della pianificazione. Sono tre componenti per circa milletrecento righe, e ho dovuto adattarli alla struttura reale del file di configurazione dello strumento, diversa da quella ipotizzata all'inizio.

Il backup giornaliero automatico delle memorie di traduzione è stato realizzato e il flusso viene ora portato su una nuova destinazione di rete: un NAS aziendale con accesso ristretto e cifratura del trasporto. Il codice della nuova esportazione è di un collaboratore e non è ancora stato integrato.

## Risultato

Le memorie di traduzione hanno un backup giornaliero automatico con conservazione controllata; portare quel flusso su una destinazione nuova è il lavoro aperto. Gli script di preparazione del materiale sono stati usati nei progetti del 2024 e 2025 e oggi non sono più sviluppati.
