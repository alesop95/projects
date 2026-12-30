# Toolkit di monitoraggio caselle di posta aziendali

**Settore**: PMI di servizi alle imprese

**Periodo**: 05/2026 - in corso

**Ruolo**: Head of IT, sistemista

**Tecnologie**: PowerShell, Microsoft Graph, Exchange Online PowerShell, applicazione registrata con autenticazione a certificato, Python, openpyxl, SQLite, Utilità di pianificazione di Windows

## Il problema

Una casella principale piena smette di ricevere posta, e chi scrive a quell'indirizzo si vede tornare indietro il messaggio. Le caselle aziendali si riempivano senza preavviso. Mancava anche uno storico dell'occupazione, e senza storico non si distingue una casella grande e ferma da una piccola che fra tre mesi sarà piena.

## Come è fatto

```mermaid
flowchart TD
    A["Attività pianificata giornaliera"] --> B["Raccolta in PowerShell"]
    K["Microsoft Graph ed Exchange Online"] --> B
    B --> C["Storico in SQLite"]
    B --> D["Soglie 80% e 95%"]
    B --> E["Contratto JSON"]
    C --> F["Trend settimanale"]
    D --> G["Riepilogo al reparto IT"]
    D --> H["Notifica al titolare"]
    E --> I["Report Excel in Python"]
```

Uno script PowerShell legge ogni giorno tutte le caselle attraverso Microsoft Graph ed Exchange Online. Per ciascuna raccoglie 22 metriche, fra cui occupazione e quota della casella principale e dell'archivio, crescita negli ultimi 30 giorni e inattività, e le salva in un database SQLite che conserva lo storico senza scadenza. L'accesso avviene con un'applicazione registrata e un certificato, quindi nessuno deve essere davanti allo schermo a confermare un login.

I linguaggi sono due perché due sono i mestieri. PowerShell ha i moduli ufficiali per Exchange e si occupa di autenticazione, raccolta e invio. Python scrive i file Excel con openpyxl, un lavoro che in PowerShell sarebbe più scomodo. Fra i due c'è un contratto JSON esplicito: ogni campo ha un nome concordato, e i report si possono rigenerare o provare su un file di esempio senza interrogare la posta.

## Due spazi, due soglie, due testi

La casella principale e l'archivio online sono trattati come due problemi distinti, perché hanno quote separate e conseguenze diverse: se si riempie la prima non arriva più posta, se si riempie il secondo la prima perde lo sfogo e si riempirà dopo. Una percentuale unica nasconderebbe entrambi i casi.

All'80% e al 95% il reparto IT riceve un riepilogo e il titolare della casella una notifica personale. Il testo cambia fra le due soglie. Alla prima c'è tempo per fare ordine, alla seconda la posta sta per fermarsi, e lo stesso messaggio mandato due volte si impara a ignorarlo.

I report Excel giornalieri separano le caselle con licenza da quelle funzionali e colorano l'occupazione in tre bande. Se ne conservano le ultime 365 copie per tipo: i fogli sono una vista, il dato che non si deve perdere sta nel database. Ogni settimana si aggiunge un report di trend.

## Il giorno in cui non arriva niente

In ottobre il servizio è rimasto fermo per 23 giorni, perché dopo un riavvio l'attività pianificata non partiva più. Un monitoraggio che tace si legge come una buona notizia, ed è il difetto di ogni sistema che avvisa soltanto quando qualcosa supera una soglia. Ho aggiunto un controllo di vivacità esterno al servizio, che ha un compito solo: accorgersi se il giro non è stato fatto.

## Gli strumenti nati dopo

Avere già autenticazione e raccolta ha reso economico rispondere ad altre domande. Dopo giugno ho aggiunto l'esportazione degli utenti con le licenze, uno strumento per la dismissione di una casella, una matrice delle deleghe con un foglio a formule, l'esportazione dei mittenti esterni e la classificazione dei fornitori. Lavorano tutti in sola lettura.

## Stato

Il toolkit è in esercizio da maggio 2026 e lo gestisco io. Lo storico è giornaliero, con due interruzioni.
