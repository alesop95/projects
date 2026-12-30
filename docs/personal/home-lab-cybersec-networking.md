# home-lab-cybersec-networking

Progetto di una rete domestica segmentata con firewall OPNsense, VLAN e servizi self-hosted.

- **Repository**: [alesop95/home-lab-cybersec-networking](https://github.com/alesop95/home-lab-cybersec-networking)
- **Tecnologie**: OPNsense, VLAN 802.1Q, TrueNAS SCALE, ZFS; previsti: Proxmox, Wazuh, Suricata, Unbound, AdGuard Home, WireGuard
- **Periodo**: 01/2026 - in corso

Il progetto di una rete domestica divisa in zone, con un firewall dedicato, un NAS e un server per i servizi. A dicembre 2026 è soprattutto un progetto: la rete non esiste ancora. Il firewall ha OPNsense installato e nessuna configurazione, il NAS funziona al banco senza utenti né cartelle condivise, switch e access point sono scelti e da comprare. Il repository contiene la documentazione, anonimizzata, e gli strumenti che la controllano.

## Il disegno

```mermaid
flowchart TD
    M["Modem dell'operatore"] -.-> F["Firewall OPNsense, da configurare"]
    F -.-> S["Switch livello 2 (previsto)"]
    F -.-> D["Zona esposta (previsto)"]
    S -.-> A["Access point (previsto)"]
    S -.-> N["NAS TrueNAS, al banco"]
    S -.-> P["Server Proxmox (previsto)"]
    A -.-> W["Casa, IoT e ospiti (previsto)"]
    P -.-> Z["Wazuh e DNS interno (previsto)"]
```

I collegamenti sono tutti tratteggiati perché nessuno di quei cavi è in servizio.

Le reti separate sono sei e ognuna raccoglie apparati di pari fiducia: casa, servizi, dispositivi smart, ospiti, laboratorio, gestione. Il passaggio dall'una all'altra avviene in un punto solo, il firewall, che nega tutto e apre porta per porta. Per questo lo switch è di livello 2: uno capace di instradare avrebbe creato un secondo posto in cui decidere, da tenere allineato al primo. Il disegno ha un limite dichiarato, perché due apparati nella stessa rete si parlano attraverso lo switch e il firewall non li vede.

## Il firewall non può stare davanti

L'idea iniziale era collegare il firewall direttamente al terminale della fibra. Una prova fatta da un fornitore non ha ottenuto traffico, e a febbraio 2026 l'assistenza ha confermato che su quella linea non si può; il modem non ha una modalità bridge. La spiegazione più probabile, mai dimostrata, è che il terminale riconosca il solo indirizzo hardware del modem.

Il firewall sta quindi dietro, con due traduzioni di indirizzo in cascata. Ne segue una conseguenza meno ovvia: il Wi-Fi del modem resterebbe dalla parte sbagliata. Gli access point collegati a valle dello switch servono a riportare i dispositivi senza fili sotto le stesse regole, e senza di loro la separazione varrebbe solo per chi usa il cavo.

## Decisioni che hanno cambiato idea

Le decisioni registrate sono 52, con le alternative scartate, e diverse correggono le precedenti. OPNsense ha vinto su pfSense per licenza e apertura dello sviluppo, su un Linux filtrato a mano per il lavoro di messa a punto e di aggiornamento che avrebbe richiesto. Il costo del PC che lo ospita era però stimato con il prezzo dell'energia all'ingrosso, meno della metà di quello in bolletta. Rifatto il conto, la macchina è rimasta spenta: non le era collegato niente.

Da lì è nato un confronto con alternative nel cloud e con apparati da pochi watt. Una coppia di servizi che sembrava bastare è caduta su un dettaglio, perché i due client non possono essere attivi insieme su un telefono. L'orientamento attuale è il PC già pronto acceso a orario, se il BIOS sa avviarlo da solo. Resta un conflitto: di notte il server, sempre acceso, rimarrebbe senza Internet.

Anche i dischi hanno cambiato posto. I due NVMe erano destinati al NAS, dove una rete a 1 Gbit li avrebbe sprecati; sono passati al server, che dovrà reggere macchine virtuali e indici di Wazuh. Il NAS lavora con due SSD SATA recuperati, in uno specchio ZFS da 213 GiB, e un terzo disco più debole per il solo avvio: se si guasta si reinstalla, e la configurazione è già stata esportata e controllata tre volte.

## Che cosa ha insegnato il banco

Il NAS nasce da computer dismessi. La prima coppia di memorie ha superato quattro passaggi di Memtest86+ e ha dato un errore al quinto, dopo 3 ore e 46 minuti: un controllo di un'ora l'avrebbe promossa. Provati uno per volta, tre moduli su quattro hanno fallito. Il quarto ha girato circa ventidue ore senza errori, quindi il NAS ha 8 GB invece dei 16 voluti.

## Una documentazione che si controlla

I documenti sono 185, nati dalla conversione di un file Word e poi scritti a mano. Il confronto fra originale e risultato ha ritrovato 1.591 paragrafi su 1.591, ma facendolo è emerso un difetto: il convertitore svuotava sette sezioni e il suo rapporto le dava per conservate. Da allora uno strumento verifica che ogni pagina sia raggiungibile e che nessun collegamento sia rotto.

Un altro controllo cerca dati reali prima di ogni pubblicazione. Una volta ha dato il via libera a un file che andava fermato, perché nessuno gli aveva ancora detto quali valori cercare. Il file non è uscito e l'elenco è stato completato.

## Prossimi passi

Prima i dischi e gli utenti del NAS, poi firewall e prova di velocità, switch e access point, infine il server. I collaudi sono scritti e nessuno è stato eseguito: fra questi c'è un tentativo di raggiungere il NAS dalla rete dei dispositivi smart, che deve fallire, e un ripristino completo del NAS su un'altra macchina.
