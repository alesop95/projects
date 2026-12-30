# Attestazione crittografica d'integrità dei documenti ricevuti e delle traduzioni

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2026 - in corso

**Ruolo**: Head of IT, progettista e sviluppatore

**Tecnologie**: C# (.NET Framework, WinForms, nessuna dipendenza esterna), SHA-256, RFC 3161 timestamps, CMS/X.509, Authenticode, Outlook, PowerShell

## La domanda di partenza

Un requisito contrattuale di sicurezza chiedeva di poter dimostrare che un documento ricevuto non fosse stato modificato fra la ricezione e la consegna della traduzione. Calcolare un'impronta è banale. Il difficile è convincere qualcuno, mesi dopo, che l'impronta era stata scritta quel giorno e che nessuno, compreso chi amministra i sistemi, l'ha riscritta da allora.

Ho fatto lo studio di implementazione, verificando prima i fatti sull'infrastruttura, e un prototipo. È una proposta: non è adottata come misura aziendale.

## Il registro

L'applicazione calcola l'impronta SHA-256 degli originali e scrive un evento in un registro. Ogni evento contiene l'impronta di quello precedente, quindi cambiare una riga vecchia rompe tutte le successive. Da sola la catena non basta, perché chi possiede l'intero registro potrebbe ricalcolarla da capo. Per questo sull'impronta di ogni evento viene messa una marca temporale RFC 3161 di un'autorità esterna, che riceve soltanto l'impronta e mai il documento.

L'alternativa era firmare gli eventi con una chiave custodita in casa. L'ho lasciata perdere per il principio da cui parte tutto il disegno: chi amministra non deve custodire la prova, e una chiave interna sta per forza nelle mani di qualcuno che amministra.

```mermaid
flowchart TD
    A["Mail o file da portale"] --> B["Impronte SHA-256 degli originali"]
    B --> C["Evento legato al precedente"]
    C --> D["Marca temporale esterna RFC 3161"]
    D --> E["Registro con blocco in scrittura"]
    E --> F["Sigillo periodico"]
    E --> G["Verifica alla consegna"]
    H["Originali al momento della consegna"] --> G
```

Il registro sta su una condivisione dedicata, che blocca la modifica dei file già scritti, e un sigillo periodico ne fissa lo stato. CMS e X.509 servono a verificare la firma dell'autorità sulle marche temporali. La firma propria del progetto è un'altra cosa, quella Authenticode dell'eseguibile.

## Una finestra al posto di un comando

Chi riceve i documenti è un project manager, che non apre un terminale. Il prototipo è quindi un'applicazione desktop con una finestra, e lavora sulla mail intera e non sui singoli allegati, perché è la mail l'unità con cui un project manager ragiona.

La registrazione avviene per canale: Outlook classico, il nuovo Outlook attraverso un file .eml, i portali e le aree cliente. Per i file scaricati l'applicazione legge la provenienza che Windows annota accanto al file. Qui c'è un limite che il programma dichiara a chi lo usa: l'integrità è attestata dal momento dello scaricamento, e di quello che è successo prima non può dire niente.

## Perché C# e il compilatore di Windows

Ho scelto C# per distribuire un eseguibile unico e firmato. Lo compilo con il compilatore già presente in Windows, senza Visual Studio né pacchetti esterni: chi deve verificare il programma ha davanti il sorgente e nessuna libreria di terzi da ricontrollare, cosa che per uno strumento che produce prove conta più della comodità di scrittura.

Intorno all'eseguibile ho definito la politica di firma del codice, creato l'autorità di certificazione aziendale e il certificato di firma, e predisposto la distribuzione centralizzata. Il programma si rende riconoscibile con la firma e con l'impronta registrata. Il codice versionato non contiene segreti né indirizzi interni.

## Stato

Il primo rilascio firmato è del 14 ottobre 2026. Il prototipo è stato provato a mano su tre situazioni: la ricezione, la consegna e la manomissione di un file. Dopo quel rilascio il lavoro si è fermato, e a dicembre 2026 il progetto resta una proposta.
