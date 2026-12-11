# Toolkit di esportazione e archiviazione di caselle di posta

**Settore**: PMI di servizi alle imprese

**Periodo**: 06/2026, concluso

**Ruolo**: IT Manager, sistemista

**Tecnologie**: PowerShell 5.1 e 7, Exchange Online PowerShell, Microsoft Graph (verifica della licenza in sola lettura), Outlook classico (automazione COM), file PST, SHA-256, percorsi di rete UNC

## Contesto

Due caselle di posta condivise avevano l'archivio online pieno. Prima di liberare spazio serviva una copia statica e verificata dell'intero contenuto, casella primaria e archivio, su un archivio di rete.

## Cosa è stato fatto

Ho verificato lo stato delle caselle in sola lettura e ho scelto il metodo. Quello previsto era l'export lato server tramite eDiscovery, ma il metodo lato server non era praticabile con la licenza disponibile, quindi ho esportato dal client: lo ha confermato una verifica della licenza in sola lettura. Ho eseguito l'export da Outlook classico, spezzando per intervallo di date le cartelle più grandi, perché i flussi lunghi dall'archivio online si interrompevano, e gestendo gli errori dell'automazione COM e i file temporanei. La completezza l'ho provata contando gli elementi di ogni file esportato cartella per cartella e confrontandoli con i conteggi lato server, al netto degli elementi non esportabili, dato che il peso di un file fermo non prova che l'export sia finito. I file sono stati copiati sull'archivio di rete con verifica SHA-256.

Gli script PowerShell sono idempotenti, parametrici e separati per responsabilità, e si limitano a leggere ed esportare: nessuno cancella o svuota caselle. La cancellazione è una fase separata, descritta in una guida a parte da autorizzare. In seguito ho documentato la conformità al GDPR dell'operazione e ho ricavato dalla procedura una skill riusabile, con la relativa verifica di conformità.

## Risultato

Il contenuto delle due caselle è archiviato su rete con conteggi coincidenti per cartella e checksum verificati, e il runbook e gli script sono riusabili su altre caselle. Lo svuotamento è una fase separata, manuale.
