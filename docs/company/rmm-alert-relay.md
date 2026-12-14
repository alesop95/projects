# Inoltro degli avvisi di una piattaforma RMM su Telegram

**Settore**: PMI di servizi alle imprese

**Periodo**: 07/2026 - in corso

**Ruolo**: IT Manager, progettista e sviluppatore, amministratore della piattaforma

**Tecnologie**: Python, requests, OAuth2 con client credentials, API pubblica di una piattaforma RMM, Telegram Bot API, unittest, Utilità di pianificazione di Windows

## Contesto

La piattaforma RMM monitora le postazioni e gli avvisi arrivano in una console. Serviva che gli avvisi gravi arrivassero al team su un canale già in uso, senza esporre un indirizzo pubblico.

## Cosa è stato fatto

Ho scritto da solo un relay in Python che interroga a intervalli regolari gli avvisi attivi della piattaforma tramite API e li inoltra a un gruppo Telegram del team tecnico. Ho scelto il polling al posto dei webhook perché questi avrebbero richiesto un'esposizione pubblica, e un servizio ospitato da me al posto di strumenti no-code o a pagamento, che avrebbero introdotto una terza parte. L'autenticazione usa OAuth2 con client credentials e un ambito limitato al monitoraggio.

Il relay deduplica gli avvisi per identificativo e gravità, con uno stato locale su file, e inoltra solo i livelli più alti, con un messaggio HTML compatto che menziona i responsabili. Il relay applica un filtro per organizzazione e scarta gli avvisi che non sa attribuire. Il codice è diviso in moduli separati per configurazione, client della piattaforma, client Telegram, stato, formattazione e orchestrazione. Le prove, una ventina, usano servizi esterni simulati, e il relay gira come attività pianificata di Windows con una procedura di riavvio documentata.

## Risultato

Il relay è in esercizio da agosto 2026; il progetto conta circa 830 righe fra codice e prove, ed è stato esteso con una verifica di conformità alla ISO/IEC 27001 per l'uso del progetto.
