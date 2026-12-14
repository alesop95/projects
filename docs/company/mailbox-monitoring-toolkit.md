# Toolkit di monitoraggio caselle di posta aziendali

**Settore**: PMI di servizi alle imprese

**Periodo**: 05/2026 - in corso

**Ruolo**: IT Manager, sistemista

**Tecnologie**: PowerShell 5.1, Microsoft Graph, Exchange Online PowerShell, applicazione registrata con autenticazione a certificato, Python, openpyxl, SQLite, Utilità di pianificazione di Windows, SMTP

## Contesto

Le caselle di posta aziendali si riempivano senza preavviso, e una casella principale piena smette di ricevere posta. Non esisteva uno storico dell'occupazione su cui valutare la crescita delle singole caselle.

## Cosa è stato fatto

Sono l'unico autore e operatore del toolkit. Uno script PowerShell eseguito ogni mattina da un'attività pianificata legge tutte le caselle tramite Microsoft Graph ed Exchange Online, raccoglie 22 metriche per ciascuna (occupazione e quota della casella principale e dell'archivio, crescita negli ultimi 30 giorni, inattività, inoltri automatici, blocchi legali) e le salva in un database SQLite che conserva lo storico senza scadenza. Lo stesso script calcola le soglie e invia gli avvisi. L'autenticazione usa un'applicazione registrata con certificato, quindi l'esecuzione non richiede accessi interattivi. Casella principale e archivio online sono trattati come due problemi distinti: al superamento dell'80% o del 95% il reparto IT riceve un riepilogo e il titolare della casella una notifica personale, con un testo diverso per ciascuna delle due soglie, mentre le caselle di sale e attrezzature sono escluse. PowerShell e Python dialogano con un contratto JSON esplicito: PowerShell gestisce autenticazione, raccolta e invio, Python produce i report Excel giornalieri, separati fra caselle con licenza e caselle funzionali, con soglie a tre bande di colore, e un report settimanale di trend. I file Excel si conservano nelle ultime 365 copie per tipo.

Dopo giugno ho aggiunto strumenti in sola lettura: l'esportazione degli utenti con le licenze, la dismissione di una casella, una matrice delle deleghe con un foglio a formule, l'esportazione dei mittenti esterni e la classificazione dei fornitori.

## Risultato

Il toolkit è in esercizio da maggio 2026, con un fermo di 23 giorni in ottobre per una credenziale invalidata da un riavvio della postazione, e ha accumulato uno storico giornaliero, con due interruzioni, dell'occupazione di tutte le caselle, con i report di trend settimanali. Ho aggiunto un controllo di vivacità esterno al servizio.
