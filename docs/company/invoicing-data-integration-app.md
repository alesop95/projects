# Applicazione di integrazione con il gestionale e parsing dati di fatturazione

**Settore**: PMI di servizi alle imprese

**Periodo**: 11/2024 - in corso

**Ruolo**: Head of IT: presa in carico di un'applicazione già esistente, messa in esercizio su macchina virtuale, riscrittura della conversione, ambienti di test e produzione, irrobustimento della macchina

**Tecnologie**: React con Material UI, Python con Flask, XML-RPC verso un gestionale ERP open source, openpyxl, nginx, systemd, Ubuntu su Proxmox VE

## Il report che il gestionale non fa

Serviva un report di fatturazione mensile con quantità e tariffe di ogni ordine. Nel gestionale quei dati stanno sulle righe degli ordini e non sulla testata, quindi nessun elenco standard li restituisce nella forma richiesta, e ricostruirli a mano ogni mese era lento e soggetto a errori. Un'applicazione esisteva già, ma girava su una singola postazione. L'ho presa in carico, l'ho portata su una macchina virtuale interna e ne ho poi riscritto la conversione.

## Come è fatta oggi

```mermaid
flowchart TD
    U["Browser dell'operatore"] --> N["nginx"]
    N --> R["Build statica React"]
    N --> F["API Flask"]
    F --> S["Cache della sessione"]
    S -->|"XML-RPC"| G["Gestionale ERP"]
    F --> X["Foglio del cliente compilato"]
    X --> C["Foglio di controllo"]
```

L'operatore indica il periodo di riferimento, il backend legge dal gestionale le righe degli ordini corrispondenti e restituisce il file da consegnare. Con nginx davanti, Flask ha smesso di occuparsi delle pagine: nginx serve la build del frontend e inoltra al backend soltanto le rotte dell'applicazione, e i due pezzi si aggiornano senza toccarsi.

La parte lenta era il collegamento al gestionale. Tenere in cache la sessione, invece di aprirne una nuova a ogni richiesta, ha ridotto di oltre la metà i tempi di conversione.

La produzione parte dal ramo principale, lo staging da un ramo di sviluppo e con un backend dedicato, così una prova non passa mai dal processo che usano gli operatori. Il codice arriva sulla macchina con un pull da Git.

## La conversione riscritta

Prima l'operatore ricostruiva a mano il file finale partendo da un export intermedio. Ora l'applicazione scrive i valori in posizione, dentro il foglio di riepilogo del cliente. Generare un foglio nuovo sarebbe stato più semplice da programmare, ma avrebbe perso le formule e la struttura che il cliente si aspetta di ritrovare.

Le regole di compilazione le ho dedotte confrontando coppie reali di file di partenza e file consegnato. Una logica ricavata da esempi può sbagliare davanti a un caso che gli esempi non contenevano. Il file esce quindi con un foglio di controllo che elenca ogni valore modificato, e chi lo consegna può verificarlo senza rifare il lavoro.

## Stato a dicembre 2026

L'applicazione è in esercizio e produce direttamente il file consegnabile. Ho ripulito il repository, ridotto le dipendenze e irrobustito la macchina con interventi documentati e reversibili.
