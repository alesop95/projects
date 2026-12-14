# Benchmark di modelli linguistici locali su GPU, con whitepaper

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2026 - in pausa dall'inizio di novembre 2026

**Ruolo**: IT Manager, R&D, responsabile e autore principale della fase corrente

**Tecnologie**: Python, LaTeX, Node.js, Ollama, NVIDIA CUDA, Linux, Windows, TLS con autorità di certificazione interna, pytest

## Contesto

Per decidere se e come servire modelli linguistici in locale invece che via API serviva una misura riproducibile di che cosa una GPU di fascia consumer regge davvero, non le cifre dichiarate dai produttori.

## Cosa è stato fatto

Un banco di prova per modelli linguistici open source su una GPU di fascia consumer da 16 GB, con un disegno sperimentale scritto prima delle misure e un whitepaper in LaTeX, con supplemento e catalogo dei risultati. Il benchmark storico precedente l'ho svolto con un collaboratore; gli sviluppi di questa fase sono miei. Ogni prova conserva configurazione, fonti e impronte dei file, così che una misura si possa rifare e verificare.

In questa fase ho costruito la catena documentale locale, il tracciamento dei record con assenze e abbandoni, un pianificatore degli esperimenti, un backend di accesso ai documenti con identità firmata e permessi applicati lato server, il collegamento via TLS con un'autorità di certificazione interna verso un ambiente di prova separato, e un panel di valutatori interni ed esterni con raccolta pseudonima. La policy di test è approvata e collegata al runtime. Il whitepaper è alla versione 4.8, con 61 citazioni e un catalogo di 414 voci. La postazione scientifica è stata migrata su una macchina virtuale Linux conservando la storia e i materiali, con 3.594 impronte di file verificate; la sede di lavoro principale resta da consolidare.

## Risultato

Le misure di carico sono poche e vanno lette per quello che sono. C'è una prova termica di inferenza sequenziale, che ha completato 22 richieste senza rallentamenti termici campionati, e c'è un'osservazione di metà ottobre sulla GPU, condivisa con un altro servizio, in cui 90 sonde dell'assistente hanno risposto senza offload sulla GPU: non è una misura del banco e lo stress non è qualificato. Una campagna di misure con carico concorrente non è stata avviata e quel carico non è qualificato. Sono verdi i 17 test del panel su Linux, e i tre documenti, di 18, 43 e 47 pagine, si ricompilano senza riferimenti irrisolti. Il progetto è in pausa, non concluso: l'ultimo commit è del 2 novembre e il passo successivo documentato è un backend di prova riproducibile.
