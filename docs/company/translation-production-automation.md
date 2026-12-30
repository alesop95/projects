# Automazioni per la produzione linguistica

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2024 - in corso

**Ruolo**: Head of IT, sviluppatore di script, committente della nuova destinazione del backup su NAS

**Tecnologie**: PowerShell, AutoHotkey, Utilità di pianificazione di Windows, Python, spaCy, NLTK, openpyxl, condivisione di rete

## Prima e dopo la traduzione

Un sito scaricato, un PDF, un XML esportato da un altro programma: il materiale che arriva da tradurre raramente è pronto per lo strumento di traduzione, e gli strumenti del mestiere non sempre si lasciano comandare da un programma. Queste automazioni lavorano ai due capi. Un gruppo di script Python prepara i testi e li rimonta dopo la traduzione; un secondo gruppo, in PowerShell e AutoHotkey, esporta le memorie di traduzione per il backup.

```mermaid
flowchart TD
    A["Attività pianificata di Windows"] --> P["Script PowerShell"]
    P --> D["Cartella con la data"]
    P --> X["File di configurazione: nuovo percorso"]
    P --> K["AutoHotkey"]
    P --> R["Registro e conservazione in giorni"]
    K --> E["Esportatore del fornitore"]
    X --> E
    E --> D
    D -.-> N["NAS aziendale: previsto"]
```

## Lo scheletro con i segnaposto

La raccolta conta circa venti script, scritti fra ottobre 2024 e settembre 2025 per progetti concreti, ed è un lavoro di squadra. Della mia parte fanno parte l'estrazione del testo da HTML, PDF, XML, Word ed Excel, le conversioni e il flusso dello scheletro, che è il pezzo più interessante.

Il problema è restituire un file identico all'originale in tutto tranne che nelle frasi. Lo script estrae il testo e lascia al suo posto un segnaposto numerato: ne escono uno scheletro, che nessuno tocca, e un elenco di frasi da tradurre. A traduzione finita ogni frase torna al proprio numero. Il rischio è che lungo la strada una riga si perda o si spezzi, perché da quel punto in poi tutte le frasi finirebbero nel posto sbagliato in un file che si apre senza errori. Per questo il flusso conta gli elementi prima e dopo e i due numeri devono coincidere.

Gli altri script risolvono fastidi più piccoli: dividere un Excel troppo grande, ridurre a campione una memoria di traduzione, trovare le righe che superano la lunghezza ammessa. Uno estrae gli n-grammi con spaCy e NLTK, per vedere quali espressioni ricorrono in un testo e accordarsi sulla terminologia prima di cominciare.

## Comandare un programma che non prevede di essere comandato

Le memorie di traduzione stanno sul server di condivisione dello strumento CAT, e il fornitore offre per esportarle un programma con la sola interfaccia grafica. A novembre 2025 ho costruito l'automazione attorno a quel programma. Lo script PowerShell crea la cartella con la data, riscrive il percorso di destinazione nel file di configurazione del lavoro e poi passa la mano ad AutoHotkey, che preme i pulsanti al posto di una persona. Lo script tiene anche un registro, che ruota quando cresce, ed elimina le copie più vecchie dei giorni di conservazione stabiliti.

Pilotare una finestra è la soluzione meno solida fra quelle immaginabili: basta un aggiornamento che sposti un pulsante. L'ho scelta perché l'esportatore non offre un'interfaccia programmabile, e ho cercato di ridurre la parte fragile. Tutto ciò che si può fare fuori dalla finestra, cioè cartelle, percorsi, registro e pulizia, lo fa PowerShell; ad AutoHotkey resta l'avvio dell'esportazione. Un test separato controlla i prerequisiti prima di mettere il lavoro in pianificazione.

L'intoppo vero è stato il file di configurazione. Avevo scritto la prima versione immaginandone la struttura, e quella reale era diversa: la parte che riscrive il percorso è stata adattata dopo averlo aperto e letto. In tutto sono quattro file, circa milletrecento righe.

## Stato a dicembre 2026

Il flusso di esportazione è stato realizzato e ora va portato su una destinazione nuova, un NAS aziendale con accesso ristretto e trasporto cifrato, di cui sono il committente. Il codice della nuova esportazione non è ancora integrato. Gli script di preparazione sono serviti nei progetti del 2024 e del 2025 e non sono più sviluppati.
