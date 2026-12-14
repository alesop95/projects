# Progettazione e documentazione della rete aziendale

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2024 - in corso; repository di documentazione dal 06/2026

**Ruolo**: IT Manager, responsabile tecnico della rete e dei fornitori IT

**Tecnologie**: VLAN 802.1Q, firewall di sede, VPN IPsec site-to-site, Wi-Fi 7 gestito in cloud, Proxmox VE e la sua API REST, piattaforme RMM ed EDR, Microsoft 365 con SPF, DKIM e DMARC, autorità di certificazione interna, raccolta centralizzata dei log, Netdata, PowerShell, Python, topologia in JSON come fonte di verità con mappa generata, ISO/IEC 27001:2022

## Contesto

Quando ho preso in carico l'IT, la storia della rete (topologia, firewall, virtualizzazione, collegamenti) non aveva una documentazione centralizzata: ogni intervento dipendeva dalla memoria di chi lo aveva eseguito e non esisteva una fotografia affidabile dello stato da cui ripartire. Dal 2024 ho seguito i cambi strutturali, dalla nuova linea in fibra al server di virtualizzazione, e da giugno 2026 li ho portati in un repository che ricostruisce la rete dal 2023 e la descrive come è adesso.

## Cosa è stato fatto

Sono il responsabile tecnico della rete: decido le modifiche, le applico io stesso sugli apparati o le approvo, tengo i rapporti con il fornitore di assistenza e con gli altri fornitori, e rispondo alla direzione. Nel repository lavoro con agenti di IA che redigono documenti, script e verifiche sotto regole scritte; ogni modifica e ogni commit passano da me.

La rete è segmentata in VLAN per classe di dispositivo. Il Wi-Fi è gestito in cloud, la posta usa SPF, DKIM e DMARC, un tunnel IPsec collega la sede al datacenter esterno e un'autorità di certificazione interna firma i certificati dei servizi interni. La telefonia è migrata a un centralino in cloud con softphone, e il centralino fisico è stato dismesso a luglio 2026.

La topologia vive in un file JSON versionato da cui si generano la mappa di rete interattiva e i controlli di deriva: uno script PowerShell interroga l'API REST di Proxmox VE, altri leggono le console della piattaforma RMM e dell'EDR, e un confronto segnala dove la documentazione e l'infrastruttura reale divergono. I segreti operativi stanno fuori dal repository, con token API separati e a privilegio minimo per ogni strumento. Accanto alla rete ci sono il monitoraggio delle macchine, la raccolta centralizzata dei log degli amministratori, che ha una pagina propria, la qualifica dei fornitori anche sotto il profilo GDPR e un audit del livello fisico ed elettrico, dal cablaggio alla continuità.

Il percorso verso la certificazione ISO/IEC 27001:2022 è un registro operativo in formato strutturato: una cinquantina di interventi in quattro fasi, dalle esposizioni da chiudere subito alla segmentazione, ai controlli ripetibili e al sistema di gestione con audit interno e riesame, ciascuno con la prova di chiusura, il responsabile e i controlli dell'Annex A a cui risponde. Dal registro si generano le viste leggibili, e un intervento si chiude solo con una prova datata verificata sul sistema. Un'analisi dei controlli dell'Annex A rispetto agli interventi mostra dove il piano non copre ancora la norma. Perimetro, dichiarazione di applicabilità e registro dei rischi sono in lavorazione con la direzione, e la certificazione non è ancora ottenuta.

## Risultato

Una fonte di verità unica per lo stato della rete, verificabile contro l'infrastruttura reale con controlli automatici di deriva, e una storia degli interventi che non dipende più dalla memoria di chi li ha eseguiti. Il repository conta oltre cento decisioni registrate e una sessantina di script, e oggi è anche la base documentale del percorso ISO/IEC 27001.
