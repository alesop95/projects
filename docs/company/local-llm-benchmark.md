# Benchmark di modelli linguistici locali su GPU, con whitepaper

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2026 - in pausa dall'inizio di novembre 2026

**Ruolo**: Head of IT, R&D, responsabile e autore principale della fase corrente

**Tecnologie**: Python, LaTeX, Node.js, Ollama, NVIDIA CUDA, Linux, Windows, TLS con autorità di certificazione interna, pytest

## Che cosa si voleva sapere

Prima di decidere se servire i modelli linguistici in locale o via API serviva una misura fatta in casa. Le cifre dei produttori descrivono condizioni scelte da loro; qui la domanda riguarda una GPU di fascia consumer da 16 GB, con modelli open source e un uso aziendale. Il banco misura quello, e lo fa in modo che un'altra persona possa rifare la prova e trovare lo stesso numero, o accorgersi che non torna.

```mermaid
flowchart TD
    D["Disegno sperimentale"] --> P["Pianificatore"]
    P --> R["Esecuzione della prova"]
    Y["Policy di test approvata"] --> R
    R -->|"TLS, CA interna"| A["Ambiente di prova separato"]
    A --> K["Accesso ai documenti con permessi"]
    R --> C["Record: configurazione, fonti, impronte"]
    C --> V["Panel di valutatori"]
    C --> W["Whitepaper, supplemento, catalogo"]
```

## Prima il disegno, poi le misure

Il disegno sperimentale è stato scritto prima di misurare. Chi sceglie le metriche dopo aver visto i risultati finisce per scegliere quelle che gli danno ragione, anche in buona fede. Dal disegno un pianificatore ricava le prove da eseguire, e una policy di test approvata è collegata al runtime: decide lì che cosa può partire.

Ogni prova conserva la propria configurazione, le fonti usate e le impronte dei file. Il tracciamento registra anche ciò che manca, cioè le assenze e gli abbandoni. Una media calcolata solo sulle prove arrivate in fondo è quasi sempre più bella del vero.

Il benchmark storico da cui tutto parte l'ho svolto con un collaboratore. La fase di ottobre 2026, quella descritta qui, l'ho guidata io.

## Documenti e giudizi umani

Per provare un assistente che risponde su documenti serve qualcosa che quei documenti li serva con le regole vere. Ho costruito un backend con identità firmata, in cui i permessi si applicano sul server: chi interroga riceve soltanto ciò che può vedere, qualunque cosa chieda il client. Il collegamento con l'ambiente di prova, separato, passa su TLS con un'autorità di certificazione interna.

La velocità si misura con un orologio, la qualità di una risposta no. Ho quindi preparato un panel di valutatori interni ed esterni, con raccolta pseudonima dei giudizi. I suoi 17 test passano su Linux.

## Che cosa è stato misurato davvero

Poco, ed è bene dirlo prima di ogni conclusione. Una prova termica con richieste in sequenza ne ha completate 22 senza rallentamenti termici nei campioni raccolti. Dice che la scheda regge un lavoro continuo, una richiesta alla volta; non dice nulla su più utenti insieme.

C'è poi un'osservazione di metà ottobre sulla stessa GPU, condivisa con un altro servizio, in cui 90 sonde dell'assistente hanno avuto risposta. Non è una misura del banco e il carico non era qualificato, quindi nel lavoro è classificata come osservazione. La campagna con carico concorrente, che è quella che risponderebbe alla domanda iniziale, non è stata avviata.

## I documenti

Il whitepaper è scritto in LaTeX ed è alla versione 4.8, con 61 citazioni. Lo accompagnano un supplemento e un catalogo delle fonti di 414 voci. I tre documenti contano 18, 43 e 47 pagine e si ricompilano senza riferimenti irrisolti.

La postazione di lavoro è stata migrata su una macchina virtuale Linux insieme alla storia e ai materiali, verificando 3.594 impronte di file. Resta da consolidare quale delle due sedi sia la principale.

## Stato a dicembre 2026

Il progetto è in pausa e non è concluso. L'ultimo commit è del 2 novembre. Il prossimo passo documentato è un backend di prova riproducibile; la campagna concorrente resta da avviare.
