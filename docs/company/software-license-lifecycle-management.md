# Migrazione e gestione del ciclo di vita di licenze software

**Settore**: PMI di servizi alle imprese

**Periodo**: 01/2025 - 03/2025

**Ruolo**: Head of IT, responsabile della migrazione e sistemista

**Tecnologie**: Windows Server 2012 R2 → Windows Server 2022, Proxmox VE, gestori di licenze di rete a utenza concorrente, installazione amministrativa da condivisione di rete

## Il vincolo

Uno strumento di riconoscimento ottico dei caratteri (OCR) e uno di traduzione assistita (CAT) usano licenze di rete, che un gestore su server distribuisce alle postazioni. Il gestore dell'OCR girava su una macchina virtuale Windows Server 2012 R2, sul vecchio host di virtualizzazione che all'inizio del 2025 veniva sostituito da un server con Proxmox. Andava spostato su Windows Server 2022 senza lasciare le postazioni senza licenza. Le licenze sono perpetue; scaduta la manutenzione, l'assistenza del fornitore si limitava ad attivazioni e pacchetti di installazione.

## Tre strade chiuse e quella giusta

```mermaid
flowchart TD
    P1["Pacchetto scaricato in autonomia"] -->|"versione successiva, scartato"| P2["Pacchetto della versione corretta"]
    P2 --> N["Gestore su Windows Server 2022"]
    N --> A1["Attivazione offline"]
    N --> A2["Copia delle cartelle di licenza"]
    N --> A3["Attivazione online"]
    A1 -->|"non riuscita"| A3
    A2 -->|"inutile"| A3
    A3 --> I["Installazione amministrativa in rete"]
    I --> W["Prima postazione: licenza letta"]
```

Il primo pacchetto scaricabile in autonomia installava un gestore di versione successiva, incompatibile con le licenze possedute. L'ho scartato a favore di quello della versione corretta. Poi si è fermata l'attivazione offline. Ho provato a copiare a mano le cartelle di licenza dal vecchio server, ma la configurazione non vive in file copiabili. Ha funzionato l'attivazione online.

A quel punto vecchio e nuovo gestore esponevano lo stesso seriale. Si è deciso di accorciare quella fase: reinstallare in fretta le postazioni, senza lasciarne nessuna scoperta, e dismettere il vecchio. Per farlo ho preparato sul nuovo server un punto di installazione amministrativa condiviso in rete, da cui ogni postazione prende lo stesso pacchetto. Un errore di setup veniva da dati residui della vecchia installazione: rimosse quelle cartelle, il setup è ripartito.

Ho impostato e condotto il lavoro, cioè ordine dei passi, verifiche e scelte sul perimetro delle licenze, con l'aiuto del team.

## Come si è chiusa

Il gestore delle licenze OCR gira su Windows Server 2022 sulla nuova infrastruttura, con la stessa versione dello strumento, e la prima postazione reinstallata ha letto correttamente la licenza dal nuovo server. Le licenze dello strumento CAT restano di rete, servite da un server.
