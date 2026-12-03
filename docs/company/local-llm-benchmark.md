# Benchmark di modelli linguistici locali su GPU, con whitepaper

**Settore**: azienda di servizi linguistici e traduzione professionale

**Periodo**: 10/2026 - 11/2026

**Ruolo**: IT Manager, R&D

**Tecnologie**: Python, LaTeX, NVIDIA CUDA, Linux, Windows

## Contesto

Per decidere se e come servire modelli linguistici in locale invece che via API serviva una misura riproducibile di che cosa una GPU di fascia consumer regge davvero, non le cifre dichiarate dai produttori.

## Cosa è stato fatto

Un banco di prova per modelli linguistici open source su una GPU NVIDIA da 16 GB, con un disegno sperimentale scritto prima delle misure, prove di carico e prove termiche sorvegliate, e un whitepaper in LaTeX con supplemento e catalogo dei risultati. Ogni prova conserva configurazione, fonti e impronte dei file, così che una misura si possa rifare e verificare; il passaggio della postazione da Windows a una macchina virtuale Linux è avvenuto preservando l'intera storia delle prove.

## Risultato

Una prova termica di inferenza sequenziale ha completato 22 richieste con picchi di 76 °C sulla GPU e 83 °C sulla CPU, senza rallentamenti termici campionati; la migrazione a Linux ha preservato 3.594 impronte di file, con i 17 controlli del pannello verdi e i tre documenti, di 18, 43 e 47 pagine, ricompilati senza riferimenti irrisolti. Il progetto è fermo dopo questa fase.
