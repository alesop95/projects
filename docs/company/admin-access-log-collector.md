# Collettore centrale degli accessi degli amministratori di sistema

**Settore**: PMI di servizi alle imprese

**Periodo**: 09/2026 - in corso

**Ruolo**: Head of IT, progettista e sviluppatore

**Tecnologie**: Debian, Proxmox VE, Python, Bash, PowerShell, pytest, systemd, rsyslog, SQLite, nginx, Microsoft Graph, OpenSSL, RFC 3161 timestamps, SHA-256

## Il problema è chi tiene la prova

Raccogliere i log di accesso degli amministratori in un punto solo è la parte facile. La domanda che ha dato forma al progetto è un'altra: se un amministratore di sistema può scrivere sulla macchina che conserva i suoi accessi, quei log dimostrano poco. Sono partito quindi da un modello di custodia, prima di scegliere qualunque software. Chi amministra i sistemi non custodisce la prova dei propri accessi, e il collettore è diviso in tre livelli, raccolta, prova e analisi, che hanno compiti e responsabilità separati.

## I tre livelli

```mermaid
flowchart TD
    A["Sorgenti che inviano i log"] --> C["Raccolta"]
    B["Sorgenti lette via API"] --> P["Poller con diario durevole"]
    P --> C
    C --> D["Prova: lotto con impronte"]
    D --> E["Marca temporale RFC 3161"]
    E --> F["Sigillo del pacchetto"]
    F --> G["Verifica senza gli originali"]
    C --> H["Analisi: consultazione locale"]
    C --> I["Analisi: osservatore e avvisi"]
```

La raccolta riceve i log dalle sorgenti che sanno spedirli. Per gli apparati che si leggono soltanto dall'API cloud del fornitore ho scritto un poller che tiene un diario durevole: se si interrompe a metà, alla ripartenza sa che cosa ha già preso e che cosa no, invece di ricominciare da un orario presunto. Ogni sorgente ha il suo runbook, e una matrice confronta la copertura con l'intero inventario di rete. Ogni nodo vi compare con un esito motivato, perché una riga mancante non si distingue da una dimenticanza.

La prova lavora a lotti. Un audit periodico chiude un lotto, ne calcola le impronte SHA-256, le lega a una marca temporale RFC 3161 e sigilla il tutto in un pacchetto che si può verificare senza avere i log originali: chi controlla l'integrità non deve per forza leggere gli accessi delle persone. La catena è riprendibile, cioè un'interruzione fra due passi si riprende dal passo fermo. Il disegno prevede anche la copia su un deposito separato, riletta dopo la scrittura, perché una scrittura andata a buon fine non dice che il file si rileggerà.

L'analisi è il livello che si consulta. Una pagina servita da nginx mostra gli esiti in locale, e un osservatore manda gli avvisi con Microsoft Graph.

## Due scelte e le alternative

Per questo scopo ho preferito un collettore dedicato a un SIEM generalista, dopo un confronto scritto fra i due. Un SIEM è costruito per correlare eventi e cercare anomalie; qui il requisito da cui dipende il resto è dimostrare che un registro non è stato toccato, e da chi è tenuto.

La seconda scelta riguarda il trasporto. Un pilota di osservabilità Linux con Grafana Loki mi ha portato a fissare un requisito prima di ogni altro: il trasporto dei log si accetta solo dopo aver provato una coda durevole con un limite di spazio. Durevole, perché ciò che è in attesa deve sopravvivere a un riavvio; con un limite, perché una coda che cresce senza fine riempie il disco della macchina che doveva proteggere.

## Come si installa e come si prova

La posa dei servizi sulla macchina segue un piano con la propria impronta: se il piano cambia dopo l'approvazione, l'impronta non torna. Prima si fa un backup, e il ritorno indietro è manuale e conserva le modifiche estranee, cioè quelle che qualcun altro ha fatto nel frattempo per ragioni sue.

Le garanzie sono dichiarate una per una e ciascuna ha prove automatiche in pytest. Nella suite ci sono mutazioni introdotte apposta: si altera il codice in un punto che conta e si controlla che almeno una prova cada. Se restano tutte verdi, quella garanzia non era misurata. Il collaudo sul campo è tenuto distinto dalle prove locali, che da sole non bastano a dichiarare una garanzia operativa.

## Stato

A dicembre 2026 il progetto è in corso. Ha un secondo co-autore; le configurazioni delle sorgenti appartengono al progetto di [documentazione della rete](network-infrastructure-documentation.md), e gli interventi sugli apparati reali li esegue l'operatore.
