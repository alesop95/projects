# Collettore centrale degli accessi degli amministratori di sistema

**Settore**: azienda di servizi linguistici e traduzione professionale

**Periodo**: 09/2026 - in corso

**Ruolo**: IT Manager, progettista e sviluppatore

**Tecnologie**: Debian 13, Proxmox VE, Python, pytest, systemd, RFC 3161 timestamps, SHA-256

## Contesto

La normativa italiana sugli amministratori di sistema chiede di registrarne gli accessi e di conservarli integri e inalterabili, e un requisito di sicurezza di un cliente chiedeva di dimostrarlo. I log erano sparsi sugli apparati e nessuno li custodiva separatamente da chi amministra.

## Cosa è stato fatto

Un collettore open source su una macchina virtuale Debian 13 in Proxmox, progettato a partire da un modello di custodia: chi è amministratore di sistema non custodisce la prova dei propri accessi, e il sistema è diviso in tre livelli, raccolta, prova e analisi. Le sorgenti, cioè hypervisor, firewall, NAS, console di gestione dei server e rete, hanno ciascuna un runbook con collaudi reali distinti dalle prove locali, e una matrice verificabile da uno strumento confronta la copertura con l'intero inventario di rete. La catena di integrità collega i lotti di log a una marca temporale RFC 3161, li verifica crittograficamente, li sigilla e li copia su un deposito separato rileggendoli, con lotti riprendibili fino a sette giorni e controlli per un watchdog. La scelta di non adottare un SIEM generalista è documentata con un confronto scritto.

## Risultato

La suite conta 810 funzioni di test; nell'ultimo verbale di collaudo 189 prove su Linux sono riuscite senza errori né salti, e quattro mutazioni introdotte apposta sono state rilevate. Il progetto dichiara da sé ciò che non dimostra ancora, come la conservazione non modificabile e la custodia indipendente, finché un collaudo non lo prova.
