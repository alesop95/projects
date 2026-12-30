# Deploy containerizzato di una piattaforma open source di project management

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2025, installata e non in uso

**Ruolo**: Head of IT, sistemista

**Tecnologie**: OpenProject self-hosted con Docker Compose, Ubuntu 24.04 su Proxmox VE, PostgreSQL

## La scelta

Per pianificare attività con dipendenze e scadenze serviva uno strumento con diagrammi di Gantt. Ho confrontato quattro alternative, fra cui soluzioni desktop, strumenti testuali e un componente aggiuntivo per fogli di calcolo, e il confronto ha portato a provare OpenProject. Un Gantt fatto con un programma desktop o con un file di testo è un documento da passarsi; OpenProject è un'applicazione web, e il piano sta in un posto solo.

## L'installazione

OpenProject gira con il Docker Compose ufficiale e PostgreSQL su una macchina virtuale interna Ubuntu 24.04, ospitata da Proxmox. Ho configurato la rete per raggiungerlo dalle postazioni e la posta in uscita per le notifiche. Il disco l'ho ridimensionato più volte, estendendo il filesystem quando lo spazio si è esaurito: una dimensione iniziale pensata per l'applicazione non basta, perché ci stanno anche le immagini dei contenitori e i volumi dei dati.

## Installata e non in uso

L'istanza funziona sulla rete interna, ma alla data di dicembre 2026 nessuno la usa per lavorare. Questa pagina documenta la valutazione e l'installazione, non l'adozione dello strumento.
