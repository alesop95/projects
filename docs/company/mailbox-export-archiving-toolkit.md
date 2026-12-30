# Toolkit di esportazione e archiviazione di caselle di posta

**Settore**: PMI di servizi alle imprese

**Periodo**: 06/2026, concluso

**Ruolo**: Head of IT, sistemista

**Tecnologie**: PowerShell, Exchange Online PowerShell, Microsoft Graph (verifica della licenza in sola lettura), Outlook classico (automazione COM), file PST, SHA-256, percorsi di rete UNC

## Che cosa serviva

Due caselle di posta condivise avevano l'archivio online pieno. Per liberare spazio bisogna cancellare, e prima di cancellare serve una copia statica dell'intero contenuto, casella primaria e archivio, di cui si possa dire con certezza che è completa. Il lavoro sta quasi tutto in quella certezza.

## La strada prevista e quella percorsa

Il metodo previsto era l'export lato server tramite eDiscovery: si lancia la richiesta e il servizio prepara i file, senza passare dal computer di nessuno. Una verifica in sola lettura della licenza ha confermato che con quella disponibile non era praticabile. Ho quindi esportato dal client, con Outlook classico pilotato via COM, che è più lento e più fragile ma produce gli stessi file PST.

La fragilità si è vista sulle cartelle grandi. I flussi lunghi dall'archivio online si interrompevano, e ho spezzato quelle cartelle per intervallo di date: se cade una tranche si rifà quella, non l'intera cartella. L'automazione COM ha portato i suoi problemi, errori di avvio e file temporanei da ripulire, che gli script gestiscono.

```mermaid
flowchart TD
    A["Stato delle caselle in sola lettura"] --> B{"Export lato server praticabile?"}
    B -->|"no, per la licenza"| C["Export da Outlook classico"]
    C --> D["Cartelle grandi divise per date"]
    D --> E["File PST"]
    E --> F{"Conteggi uguali per cartella?"}
    G["Conteggi lato server"] --> F
    F -->|"no"| C
    F -->|"sì"| H["Copia in rete con SHA-256"]
    H --> I["Svuotamento: fase separata e manuale"]
```

## Come si sa che è finito

Un file PST che ha smesso di crescere sembra completo. Può esserlo, oppure l'export si è fermato a metà e ha lasciato un file stabile e apribile, a cui manca una parte della posta. Il peso quindi non prova niente.

La prova l'ho cercata nei conteggi. Per ogni file ho contato gli elementi cartella per cartella e li ho confrontati con quelli dichiarati dal server, togliendo gli elementi che non si possono esportare. Il confronto per cartella dice anche dove manca qualcosa, mentre un totale unico direbbe soltanto che manca, e basterebbe qualche elemento non esportabile per farlo sembrare sbagliato quando è giusto.

La copia verso l'archivio di rete ha una verifica diversa, perché diverso è il rischio: lì il file è già completo e può soltanto rovinarsi nel trasferimento. Basta confrontare l'impronta SHA-256 prima e dopo.

## Gli script non cancellano

Gli script PowerShell sono parametrici, separati per responsabilità e idempotenti, cioè si possono rilanciare dopo un'interruzione senza fare danni. Leggono ed esportano, e nessuno di loro sa svuotare una casella. La cancellazione è una fase a parte, manuale, descritta in una guida che richiede un'autorizzazione propria. Tenerla fuori dal codice toglie di mezzo l'errore peggiore, cioè un parametro sbagliato che cancella invece di copiare.

Una casella di posta contiene dati personali di chi ci ha scritto, quindi dopo l'export ho documentato anche la conformità dell'operazione al GDPR. Dalla procedura ho ricavato una skill riusabile, con la relativa verifica di conformità.

## Esito

L'export si è concluso a giugno 2026 con i conteggi coincidenti per cartella e le impronte verificate dopo la copia. Il runbook e gli script si possono usare su altre caselle cambiando i parametri.
