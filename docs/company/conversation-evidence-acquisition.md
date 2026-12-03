# Acquisizione documentata di conversazioni con catena di custodia

**Settore**: azienda di servizi linguistici e traduzione professionale

**Periodo**: 11/2026 - in corso

**Ruolo**: IT Manager, sviluppatore

**Tecnologie**: PowerShell, Python, Microsoft Graph, SHA-256, PDF

## Contesto

Quando il titolare del trattamento incarica chi gestisce i sistemi di estrarre una conversazione aziendale, la copia deve essere verificabile da terzi e l'estrazione deve restare dentro l'incarico, senza che sia il tecnico a deciderne la liceità.

## Cosa è stato fatto

Strumenti PowerShell e Python che acquisiscono una conversazione diretta tramite Microsoft Graph e producono cinque file: una vista leggibile e stampabile, una tabella dei messaggi, un archivio tecnico con le risposte originali e il registro delle richieste senza token, un verbale PDF con provenienza, controlli eseguiti e limiti dichiarati, e un manifesto SHA-256. Il programma si ferma prima di leggere le credenziali finché l'incarico non è firmato e vincolato per impronta, cerca solo la chat con esattamente quei due membri e solo nel periodo richiesto, e confronta ogni messaggio fra risposta originale, copia tecnica e viste. L'impronta del manifesto si conserva a parte, come riferimento indipendente contro una modifica fatta insieme ai file.

## Risultato

Lo strumento verifica file per file la copia consegnata, e il verbale dichiara anche ciò che il programma non può attestare.
