# Migrazione del software di rilevazione presenze

**Settore**: PMI di servizi alle imprese

**Periodo**: 02/2025, concluso

**Ruolo**: Head of IT, sistemista

**Tecnologie**: Windows Server 2012 → Windows Server 2022, VMware vSphere → Proxmox VE, IIS, MariaDB, lettori di rete, diagnosi di rete su VLAN

## Due problemi nello stesso mese

Il sistema di rilevazione presenze e controllo accessi, due lettori con il loro software di gestione su una macchina virtuale Windows Server 2012, doveva lasciare il vecchio host di virtualizzazione, sostituito da un server con Proxmox. Nello stesso mese il lettore d'ingresso ha smesso di sincronizzare le timbrature. Quello d'uscita, collegato al primo su linea seriale RS-485 in configurazione master e slave, continuava a funzionare.

## Il lettore che non rispondeva

La diagnosi ha escluso cavi e switch. Il dato che contava era un altro: alle prove rispondeva il gateway di un'altra VLAN e non il dispositivo, perché la postazione da cui provavo stava su una rete diversa da quella del lettore, senza instradamento fra le due. Una risposta c'era, ma arrivava dall'indirizzo sbagliato, e chi guarda soltanto se il ping torna l'avrebbe presa per buona.

Un ripristino delle impostazioni di rete ha riportato il lettore in funzione per un giorno. Poi il guasto è tornato in una forma non risolvibile via software, e il lettore è stato sostituito.

## La macchina che non ripartiva

```mermaid
flowchart TD
    A["VM Windows Server 2012 su vSphere"] --> B["Spostamento diretto su Proxmox"]
    B --> C["Ciclo di riavvii"]
    C --> D["Nuova VM Windows Server 2022"]
    D --> E["Applicazione web su IIS"]
    D --> F["Database su MariaDB"]
```

Spostata così com'era sul nuovo virtualizzatore, la macchina virtuale restava bloccata in un ciclo di riavvii. Recuperarla avrebbe riportato in esercizio un sistema operativo del 2012. Ho preferito migrare i servizi, cioè l'applicazione web su IIS e i database su MariaDB, su una macchina nuova con Windows Server 2022.

Ho seguito il lavoro dal software alla rete fino alla migrazione. Restano fuori l'aggiornamento del firmware del nuovo lettore, gestito a parte, e il suo montaggio a parete.

## Come si è chiusa

La migrazione è finita entro febbraio 2025. Presenze e accessi girano su Windows Server 2022 sulla nuova infrastruttura, e il vecchio host è stato rimosso dall'inventario.
