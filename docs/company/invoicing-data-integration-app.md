# Applicazione di integrazione con il gestionale e parsing dati di fatturazione

**Settore**: PMI di servizi alle imprese

**Periodo**: 11/2024 - in corso

**Ruolo**: IT Manager: presa in carico di un'applicazione già esistente, messa in esercizio su macchina virtuale, riscrittura della conversione, ambienti di test e produzione, irrobustimento della macchina

**Tecnologie**: React con Material UI, Python con Flask, XML-RPC verso un gestionale ERP open source, openpyxl, nginx, systemd, Ubuntu su Proxmox VE

## Contesto

Serviva un report di fatturazione mensile che il gestionale non produce da solo: i dati richiesti, cioè quantità e tariffe per ogni ordine, stanno sulle righe degli ordini e non sulla testata, e ricostruirli a mano ogni mese era lento e soggetto a errori.

## Cosa è stato fatto

L'applicazione di partenza esisteva già; io l'ho presa in carico e l'ho messa in esercizio su una macchina virtuale interna, dove prima girava su una singola postazione. Il frontend React e il backend Python Flask ricevono il periodo di riferimento, leggono dal gestionale via XML-RPC le righe degli ordini corrispondenti e restituiscono il file da consegnare.

Il rilascio l'ho impostato con nginx come reverse proxy: serve la build statica del frontend e inoltra al backend, ridotto a sole API, le rotte dell'applicazione. Gli ambienti sono separati: la produzione parte dal ramo principale, lo staging da un ramo di sviluppo con un backend dedicato, e il codice arriva sulla macchina con un pull da Git. Sulla sessione di collegamento al gestionale ho aggiunto una cache, che ha ridotto di oltre la metà i tempi di conversione.

Ho poi riscritto la conversione. Prima l'operatore ricostruiva a mano il file finale partendo da un export intermedio; ora l'applicazione scrive i valori in posizione sul foglio del riepilogo del cliente, conservando formule e struttura, e produce direttamente il file consegnabile con un foglio di controllo che elenca ogni valore modificato. La logica l'ho dedotta confrontando coppie reali di file di partenza e file consegnato.

Ho ripulito il repository e ridotto le dipendenze. Ho irrobustito la macchina con interventi documentati e reversibili.
