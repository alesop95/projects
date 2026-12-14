# Attestazione crittografica d'integrità dei documenti ricevuti e delle traduzioni

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2026 - in corso

**Ruolo**: IT Manager, progettista e sviluppatore

**Tecnologie**: C# (.NET Framework 4.8, WinForms, nessuna dipendenza esterna), SHA-256, RFC 3161 timestamps, CMS/X.509, Authenticode, Outlook, PowerShell

## Contesto

Un requisito contrattuale di sicurezza chiedeva di poter dimostrare che i documenti ricevuti non fossero stati modificati fra la ricezione e la consegna della traduzione. Si tratta di una proposta: non è ancora adottata come misura aziendale.

## Cosa è stato fatto

Ho fatto lo studio di implementazione, verificando prima i fatti sull'infrastruttura, e ho realizzato un prototipo di applicazione desktop per i project manager, che non lanciano comandi: aprono una finestra e lavorano sulla mail, non sui singoli file. Ho scelto C# per distribuire un eseguibile firmato, compilato con il compilatore già presente in Windows, senza Visual Studio né pacchetti esterni. L'applicazione calcola le impronte SHA-256 degli originali e registra ogni evento in un registro in cui ciascuno lega l'impronta del precedente, con una marca temporale RFC 3161 di un'autorità esterna sull'impronta di ogni evento e un sigillo periodico, perché chi amministra non deve custodire la prova. Il registro sta su una condivisione dedicata con blocco in scrittura dopo dieci minuti dall'ultima scrittura; il collaudo sul NAS è ancora da fare. CMS e X.509 servono a verificare la firma dell'autorità di marcatura sulle marche; la firma propria è quella Authenticode dell'eseguibile.

La registrazione avviene per canale: Outlook classico, il nuovo Outlook tramite file .eml, portali e aree cliente. L'applicazione legge la provenienza del file scaricato e dichiara il proprio limite, cioè che l'integrità è attestata dal momento dello scaricamento. Ho definito anche la politica di firma del codice, creato l'autorità di certificazione aziendale e il certificato di firma, e predisposto la distribuzione centralizzata. L'eseguibile si rende riconoscibile con firma e impronta registrata. Il codice versionato non contiene segreti né indirizzi interni.

## Risultato

Il primo rilascio firmato è del 14 ottobre 2026 e il prototipo è stato provato con prove manuali di ricezione, consegna e manomissione. Dopo quel rilascio non c'è stato altro lavoro sul progetto, e resta una proposta non ancora adottata come misura aziendale.
