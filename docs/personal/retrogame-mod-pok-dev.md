# retrogame-mod-pok-dev

Ricerca e codice per trasferire dati di gioco fra console e generazioni diverse.

- **Repository**: [alesop95/retrogame-mod-pok-dev](https://github.com/alesop95/retrogame-mod-pok-dev)
- **Tecnologie**: Python, C# con PKHeX.Core, formati di salvataggio delle generazioni 1-3
- **Periodo**: 08/2026 - in corso

Codice e procedure per leggere, correggere e trasferire salvataggi di Pokémon, dalla cartuccia di Smeraldo fino a Pokémon HOME. Il repository, pubblico, riunisce undici sottoprogetti. Quello attivo ha una scadenza che non dipende da me: Pokémon Bank, l'unico passaggio dai giochi per 3DS a HOME, chiude il 26 febbraio 2027.

## Un formato che punisce gli errori

Un salvataggio di terza generazione è una flash da 128 KiB con due copie alternate, ciascuna di quattordici sezioni da 4096 byte. Dentro, ogni Pokémon occupa 80 byte, 48 dei quali sono cifrati e divisi in quattro blocchi, disposti in uno di 24 ordini possibili. Il valore di personalità sceglie l'ordine e, insieme all'ID dell'allenatore, fa da chiave. Se la somma di controllo non torna, il gioco trasforma il Pokémon in un Uovo Peste.

La libreria `pokebridge` legge e scrive questi formati dalla prima alla terza generazione usando soltanto la libreria standard di Python. Gli offset vengono dai disassemblati del gruppo pret, perché le enciclopedie sbagliano proprio dove costa di più: una descrive la somma di controllo del Pokémon come somma di byte, mentre il gioco somma parole da 16 bit.

Chi scrive un record nel deposito deve anche sapere che i dati logici sono spezzati fra le sezioni. La libreria divide il blocco, ricalcola le somme delle sezioni toccate e restituisce byte. Il file lo salva chi la chiama.

## Due strade che finiscono in una rilettura

```mermaid
flowchart TD
  C["Cartuccia GBA"] --> L["Due letture, stesso SHA-256"]
  L --> P["Script Python di correzione"]
  P --> D["Confronto byte per byte"]
  D --> W["Scrittura e rilettura"]
  R["Richieste in JSON"] --> G["Generatore C# su PKHeX.Core"]
  G --> V["Giudizio di conformità"]
  V --> F["Rilettura dei file scritti"]
  F --> S["Copia di un salvataggio 3DS"]
  S --> B["Pokémon Bank"]
  B --> H["Pokémon HOME"]
```

La prima strada serve alle cartucce vere. Il lettore GBxCart RW estrae il salvataggio due volte, su due dischi, e si procede solo se le impronte coincidono. Dopo la scrittura si rilegge la cartuccia e si confronta il file intero.

La seconda produce gli esemplari che mancano alla collezione: distribuzioni chiuse da anni, scambi, incontri che dopo Bank non avranno più una via verso HOME. Sono esemplari generati, non catturati. All'inizio c'era un generatore Python per ogni tipo di incontro, e ogni giudizio di PKHeX scopriva una regola ignorata. Dal settembre 2026 Python decide che cosa serve e la libreria di PKHeX costruisce e giudica. Il primo lotto fatto così aveva 355 esemplari conformi su 355. Il prezzo è la riproducibilità: la libreria usa un generatore casuale che non si può fissare, quindi si conservano i file con la loro impronta.

## Le prove verdi che non provavano niente

Il lettore dei depositi di sesta generazione applicava la permutazione dei blocchi al contrario. Le prove passavano. Lettura e scrittura avevano lo stesso errore, quindi una annullava l'altra, e la somma di controllo non dipende dall'ordine dei blocchi. Il difetto è uscito contando gli esemplari letti: circa il 10% in meno di quelli elencati da PKHeX, su tutti e tre i file provati. Da allora ogni lettore ha almeno un controllo il cui valore atteso arriva da fuori.

Lo stesso principio vale per il giudice. Per i giochi GameCube la libreria giudicava corretto l'oggetto in memoria, ma il programma ne scriveva i byte in un formato diverso da quello previsto: 143 file validi secondo PKHeX e illeggibili per `pokebridge`. Il giudizio riguarda l'oggetto, quindi il file si rilegge sempre.

## Lo zaino di Smeraldo

Un codice Action Replay aveva riempito di Poké Ball la tasca degli strumenti chiave, dal tredicesimo posto in poi. Correggerla con altri codici avrebbe voluto dire indovinare indirizzi di memoria su un salvataggio da 788 ore. Ho comprato il lettore e corretto il file. In Smeraldo le quantità dello zaino sono in XOR con una chiave a 32 bit, quelle del deposito no: un numero assurdo nello zaino è normale, nel deposito è un guasto.

La correzione è stata scritta e controllata in gioco a settembre. A novembre mi sono accorto che mancava il Salvadanaio: la tasca era stata ricostruita senza confrontarla con i contrassegni degli oggetti ricevuti, che stanno nello stesso salvataggio. Il file corretto è pronto e non ancora scritto.

## A che punto è

Al 22 dicembre 2026 HOME conteneva 8644 esemplari su 9000 posti. Tre lotti sono pronti e aspettano che si liberi spazio; altri due non ci stanno e la scelta è aperta. Il passaggio da Bank a HOME non si può osservare: si verifica solo il totale, e due volte è salito meno del previsto perché alcune forme non sono trasferibili.

Le prove di `pokebridge` sono 206, rieseguite il 29 dicembre 2026. Attorno ci sono 144 programmi Python e 40 progetti C# nella cartella degli strumenti, con 169 decisioni registrate. Del ponte su hardware originale fra Game Boy e Game Boy Advance esistono la libreria e lo studio del cavo Link; il trasporto no, e fra quattro strade non ne è stata scelta una. Lo scambio senza fili con Nintendo Switch è fermo alla ricerca. La sostituzione della pila nelle cartucce Game Boy è documentata e non eseguita, e su due di esse il salvataggio era già perso.
