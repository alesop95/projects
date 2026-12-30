# Progettazione e documentazione della rete aziendale

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2024 - in corso; repository di documentazione dal 06/2026

**Ruolo**: Head of IT, responsabile tecnico della rete e dei fornitori IT

**Tecnologie**: VLAN 802.1Q, firewall di sede, VPN IPsec site-to-site, Wi-Fi 7 gestito in cloud, Proxmox VE e la sua API REST, piattaforme RMM ed EDR, Microsoft 365 con SPF, DKIM e DMARC, autorità di certificazione interna, raccolta centralizzata dei log, Netdata, PowerShell, Python, topologia in JSON come fonte di verità con mappa generata, ISO/IEC 27001:2022

## Da dove si partiva

Quando ho preso in carico l'IT, la storia della rete non aveva una documentazione centralizzata. Per sapere perché un collegamento era fatto in un certo modo bisognava chiederlo a chi lo aveva fatto, e mancava una fotografia affidabile dello stato da cui ripartire. Dal 2024 ho seguito i cambi strutturali, dalla nuova linea in fibra al server di virtualizzazione. A giugno 2026 li ho portati in un repository che ricostruisce la rete dal 2023 e la descrive come è adesso.

## La mappa si genera, la topologia si scrive

La topologia sta in un file JSON versionato, l'unico posto in cui la si modifica. Da lì si genera la mappa interattiva, che quindi non può raccontare una rete diversa da quella del file, e ogni cambiamento si rilegge come differenza fra due versioni, riga per riga, con la data e il motivo del commit. Uno schema disegnato a mano non dà nessuna delle due cose: dopo qualche mese non si sa più se è vecchio il disegno o se è cambiata la rete.

Resta il caso in cui a essere vecchio è il file. Per questo degli script leggono lo stato reale: uno in PowerShell interroga l'API REST di Proxmox VE, altri le console della piattaforma RMM e dell'EDR. Un confronto segnala i punti in cui documentazione e infrastruttura divergono. Una divergenza può voler dire due cose opposte, una modifica fatta e mai scritta oppure una scrittura sbagliata, e quale delle due sia lo decide una persona.

```mermaid
flowchart TD
    A["Modifica decisa e applicata"] --> B["Topologia in JSON, versionata"]
    B --> C["Mappa interattiva generata"]
    B --> D["Confronto di deriva"]
    E["API e console delle piattaforme"] --> F["Script di lettura"]
    F --> D
    D --> G["Elenco delle divergenze"]
    G --> H["Verifica del responsabile"]
    H --> A
    H --> B
```

I segreti operativi stanno fuori dal repository e ogni strumento ha il proprio token, con il privilegio minimo che gli serve. È più lavoro di un'unica credenziale condivisa, ma un token si può revocare senza fermare gli altri strumenti.

## La rete

La segmentazione in VLAN segue la classe del dispositivo, così le regole si scrivono fra gruppi e non apparecchio per apparecchio. Il Wi-Fi è gestito in cloud. La posta usa SPF, DKIM e DMARC, e un'autorità di certificazione interna firma i certificati dei servizi interni. La telefonia è passata a un centralino in cloud con softphone, e il centralino fisico è stato dismesso a luglio 2026.

Nello stesso repository stanno il monitoraggio delle macchine, la qualifica dei fornitori anche sotto il profilo GDPR e un audit del livello fisico ed elettrico, dal cablaggio alla continuità. La raccolta dei log degli amministratori ha una [pagina propria](admin-access-log-collector.md).

## Il percorso ISO/IEC 27001 come registro

Il percorso verso la certificazione ISO/IEC 27001:2022 segue la stessa idea della topologia: un registro in formato strutturato da cui si generano le viste leggibili. Contiene una cinquantina di interventi in quattro fasi, ciascuno con il responsabile, i controlli dell'Annex A a cui risponde e la prova di chiusura. Un intervento si chiude solo con una prova datata e verificata sul sistema; la dichiarazione che il lavoro è stato fatto non basta.

Il registro si legge nei due sensi. Dall'intervento si arriva ai controlli che soddisfa, e dall'elenco dei controlli si torna agli interventi, che è il modo in cui il piano si confronta con la norma. Io tengo la parte tecnica, la direzione approva il perimetro e i rischi. La certificazione è l'obiettivo di un percorso ancora in corso.

## Chi decide e chi scrive

Decido le modifiche, le applico sugli apparati o le approvo, tengo i rapporti con il fornitore di assistenza e con gli altri fornitori, e rispondo alla direzione. Documenti, script e verifiche li redigono in buona parte agenti di IA sotto regole scritte, e ogni modifica e ogni commit passano da me.

A dicembre 2026 il repository conta oltre cento decisioni registrate e una sessantina di script. La configurazione di un apparato dice com'è fatto; perché sia fatto così sta scritto soltanto nella decisione.
