# Inoltro degli avvisi di una piattaforma RMM su Telegram

**Settore**: PMI di servizi alle imprese

**Periodo**: 07/2026 - in corso

**Ruolo**: Head of IT, progettista e sviluppatore, amministratore della piattaforma

**Tecnologie**: Python, requests, OAuth2 con client credentials, API pubblica di una piattaforma RMM, Telegram Bot API, unittest, Utilità di pianificazione di Windows

## Un avviso in una console lo vede chi apre la console

La piattaforma RMM monitora le postazioni e raccoglie gli avvisi nella propria console. Quelli gravi dovevano arrivare al team tecnico su un canale che le persone hanno già aperto, e il canale era un gruppo Telegram.

## Chiedere invece di farsi chiamare

La via più ovvia sarebbe un webhook: la piattaforma chiama un indirizzo ogni volta che nasce un avviso. Quell'indirizzo però deve essere raggiungibile da Internet, e per ricevere qualche messaggio avrei dovuto pubblicare un servizio, proteggerlo e tenerlo aggiornato. Ho scelto il polling. Il relay interroga a intervalli regolari l'API degli avvisi attivi, tutte le connessioni partono dall'interno e fuori non c'è niente in ascolto. Il prezzo è un ritardo pari al massimo all'intervallo fra due giri.

Ho scartato anche gli strumenti no-code e i servizi a pagamento che collegano due applicazioni fra loro. Avrebbero fatto lo stesso lavoro mettendo in mezzo una terza parte, con le credenziali della piattaforma in mano sua e gli avvisi che le passano davanti.

```mermaid
flowchart TD
    A["Giro pianificato"] --> B["Client della piattaforma, OAuth2"]
    B --> C["Avvisi attivi"]
    C --> D["Filtro per gravità e organizzazione"]
    D --> E{"Già inviato?"}
    S["Stato locale su file"] --> E
    E -->|"no"| F["Formattazione del messaggio"]
    F --> G["Gruppo Telegram del team"]
    G --> S
```

## Che cosa succede in un giro

L'autenticazione usa OAuth2 con client credentials e un ambito limitato al monitoraggio: con quel token si leggono gli avvisi e non si comanda una postazione. Il relay tiene i livelli di gravità più alti e gli avvisi della propria organizzazione.

Il polling ha un difetto che il webhook non ha, cioè che un avviso ancora attivo ricompare a ogni giro. Serve quindi una memoria, che è un file di stato locale. La chiave è la coppia identificativo e gravità: con il solo identificativo un avviso che peggiora resterebbe zitto, perché risulterebbe già inviato. Il messaggio è un HTML compatto che menziona i responsabili, così la notifica arriva anche a chi ha silenziato il gruppo.

Configurazione, client della piattaforma, client Telegram, stato, formattazione e orchestrazione stanno in moduli separati. Cambiare canale vorrebbe dire riscrivere un client e il formato del messaggio.

## Prove ed esercizio

Le prove, una ventina, girano contro servizi esterni simulati: si può cambiare il codice senza toccare la piattaforma e senza scrivere nel gruppo. Hanno un limite che vale la pena dire. Un servizio simulato risponde come chi ha scritto la prova crede che risponda quello vero, quindi l'ultima parola spetta sempre a un avviso reale che arriva fino al telefono.

Il relay è in esercizio da agosto 2026 come attività pianificata di Windows, con una procedura di riavvio documentata. Sono circa 830 righe fra codice e prove. In seguito ho aggiunto una verifica di conformità alla ISO/IEC 27001 per l'uso del progetto.
