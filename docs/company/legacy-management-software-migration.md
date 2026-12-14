# Migrazione di un gestionale legacy a un sistema operativo supportato

**Settore**: PMI di servizi alle imprese

**Periodo**: 02/2026 - in corso

**Ruolo**: IT Manager, sistemista

**Tecnologie**: Ubuntu 24.04 LTS, Docker, contenitori separati per esercizio e collaudo, database relazionale (MariaDB), Proxmox VE

## Contesto

Un gestionale storico, oggi usato come archivio di consultazione: lo si consulta internamente per i dati storici. Era ospitato nell'infrastruttura virtualizzata aziendale.

## Cosa è stato fatto

Il gestionale è stato ricostruito su un sistema supportato, una nuova macchina virtuale Ubuntu 24.04 LTS sull'infrastruttura Proxmox, con l'applicazione e il suo database in contenitori. Sulla stessa macchina girano due istanze indipendenti, una di esercizio e una di collaudo, ciascuna con il proprio database, così che le modifiche si provino prima di toccare l'archivio consultato dagli utenti. La migrazione è stata condotta come IT Manager, con il contributo del gruppo di lavoro.

## Risultato

I dati storici sono consultabili da un'istanza che gira su un sistema operativo supportato, con un ambiente di collaudo separato da quello di esercizio.
