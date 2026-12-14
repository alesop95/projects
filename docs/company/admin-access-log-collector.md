# Collettore centrale degli accessi degli amministratori di sistema

**Settore**: PMI di servizi alle imprese

**Periodo**: 09/2026 - in corso

**Ruolo**: IT Manager, progettista e sviluppatore

**Tecnologie**: Debian 13, Proxmox VE, Python, Bash, PowerShell, pytest, systemd, rsyslog, SQLite, nginx, Microsoft Graph, OpenSSL, RFC 3161 timestamps, SHA-256

## Contesto

Serviva un punto di raccolta centrale, separato dagli amministratori, per i log di accesso, con prova di integrità.

## Cosa è stato fatto

Ho progettato e sviluppato un collettore open source su una macchina virtuale Debian 13 in Proxmox, a partire da un modello di custodia che ho deciso io: chi è amministratore di sistema non custodisce la prova dei propri accessi, e il sistema è diviso in tre livelli, raccolta, prova e analisi. Ho scritto i moduli di raccolta, prova, catena di integrità e consultazione, i runbook per ogni sorgente e la matrice che confronta la copertura con l'intero inventario di rete, in cui ogni nodo ha un esito motivato. Le sorgenti sono hypervisor, firewall, NAS, console di gestione dei server, rete e, più di recente, le postazioni Windows, con profili per ruolo e un pilota. Per gli switch gestiti dal cloud un poller con diario durevole interroga l'API del fornitore. Gli esiti si consultano in locale attraverso una pagina servita da nginx, e un osservatore invia gli avvisi tramite Microsoft Graph.

La catena di integrità è riprendibile: un audit giornaliero produce un pacchetto verificabile senza gli originali, lo lega a una marca temporale RFC 3161, lo sigilla ed è predisposta a copiarlo su un deposito separato rileggendolo, ma la custodia su deposito esterno non è ancora attiva. La posa dei servizi sulla macchina è vincolata a un piano con impronta, a un backup e a un ritorno manuale che conserva le modifiche estranee. Un pilota di osservabilità Linux con Grafana Loki mi ha portato a subordinare il trasporto dei log alla prova di una coda durevole con limite di spazio. Ho valutato e scartato un SIEM generalista con un confronto scritto. Il progetto ha un secondo co-autore; le configurazioni delle sorgenti appartengono al progetto di documentazione di rete e gli interventi sugli apparati reali li esegue l'operatore.

## Risultato

Il progetto è in corso; le garanzie che offrirà sono dichiarate una per una e verificate con prove automatiche, mentre il collaudo è in corso. La suite di prove comprende mutazioni introdotte apposta per verificare che le prove le rilevino, e i profili Windows sono provati con prove automatiche, mentre il pilota su una macchina isolata è in corso.
