# Migrazione di un gestionale legacy a un sistema operativo supportato

**Settore**: PMI di servizi alle imprese

**Periodo**: 02/2026 - in corso

**Ruolo**: Head of IT, sistemista

**Tecnologie**: Ubuntu 24.04 LTS, Docker, contenitori separati per esercizio e collaudo, database relazionale (MariaDB), Proxmox VE

## Un archivio che deve restare leggibile

Un gestionale storico serve oggi, internamente, come archivio di consultazione. L'applicazione viveva nell'infrastruttura virtualizzata aziendale, e andava portata su un sistema operativo supportato.

## Due istanze sulla stessa macchina

```mermaid
flowchart TD
    V["VM Ubuntu 24.04 LTS su Proxmox"] --> E["Istanza di esercizio"]
    V --> C["Istanza di collaudo"]
    E --> A1["Contenitore applicazione"]
    A1 --> D1["Contenitore MariaDB"]
    C --> A2["Contenitore applicazione"]
    A2 --> D2["Contenitore MariaDB"]
```

Il gestionale è stato ricostruito su una macchina virtuale nuova, con l'applicazione e il suo database MariaDB in contenitori. Il contenitore tiene insieme l'applicazione vecchia e le versioni da cui dipende, mentre il sistema sotto può ricevere gli aggiornamenti senza trascinarsi dietro quei vincoli.

Esercizio e collaudo hanno ciascuno il proprio database. Con un database condiviso una prova avrebbe potuto alterare l'archivio che gli utenti consultano; così una modifica si prova prima su dati separati. Le due istanze condividono però la stessa macchina, e un riavvio le ferma entrambe.

Ho condotto la migrazione come Head of IT, con il contributo del gruppo di lavoro.

## Stato a dicembre 2026

I dati storici si consultano da un'istanza che gira su un sistema operativo supportato. Il progetto è ancora in corso.
