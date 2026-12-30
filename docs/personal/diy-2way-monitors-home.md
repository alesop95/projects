# diy-2way-monitors-home

Progetto di due monitor da studio a due vie per una stanza non trattabile.

- **Repository**: [alesop95/diy-2way-monitors-home](https://github.com/alesop95/diy-2way-monitors-home)
- **Tecnologie**: REW, Blender, GNU Octave (MATAA), VituixCAD, FreeCAD, Akabak 3 sotto Wine, CamillaDSP, Python, Ubuntu Studio
- **Periodo**: 06/2026 - in corso

Progetto di una coppia di monitor da studio attivi a due vie per una postazione domestica con il soffitto spiovente e una parete vicina alle spalle, in una stanza che non si può trattare acusticamente. Intorno ai diffusori c'è il resto della catena: una macchina Ubuntu Studio per progettare e registrare, il crossover digitale, i finali. Oggi esistono i modelli numerici, tre cabinet in CAD e il software di controllo, provato su file. I diffusori non sono costruiti e nessuna misura acustica è stata fatta. Ogni numero di questa pagina viene da un calcolo o da una prova al banco virtuale.

## Prima la stanza, poi il diffusore

Un monitor commerciale nasce neutro in campo libero e poi subisce la stanza di chi lo compra. Qui la stanza è una sola ed è nota, quindi entra nel progetto come vincolo. Il criterio di successo è scritto al punto di ascolto: entro più o meno 2 dB da 60 Hz a circa 20 kHz, in asse e fino a dieci gradi fuori asse.

```mermaid
flowchart TD
    M["Misura della stanza, REW (previsto)"] -.-> G["Modello geometrico, Blender (previsto)"]
    G -.-> O["Modi e riverbero, Octave (previsto)"]
    D["Dati dei driver da datasheet"] --> C["Modello del basso e del crossover"]
    C --> B["Tre cabinet in FreeCAD"]
    C --> E["Prova nel motore CamillaDSP, su file"]
    O -.-> A["Stanza e diffusore insieme, Akabak 3 (previsto)"]
    B -.-> A
    A -.-> P["Prototipo e misura finale (previsto)"]
```

L'ordine sulla carta è questo; nei fatti il ramo del diffusore è andato avanti e quello della stanza è fermo al rilievo geometrico, perché le verifiche fisiche sono sospese dal 20 novembre 2026. La posizione delle casse e la correzione dei modi della stanza restano quindi senza dati.

## Perché attivi

L'ipotesi di partenza era un crossover passivo, più semplice da costruire: un cavo, nessuna alimentazione nel mobile. Ha perso per una ragione legata alla stanza. Se la misura finale mostra uno scarto, in un processore si cambiano dei coefficienti, in una rete passiva si dissaldano componenti, e un modo a bassa frequenza una rete passiva non lo corregge affatto. Il confronto scritto dichiara anche che le due fonti tecniche consultate, Linkwitz ed Elliott, sono apertamente a favore dell'attivo.

```mermaid
flowchart TD
    PC["PC Ubuntu con CamillaDSP"] --> S{"Un solo host alla volta"}
    CD["CD o sorgente esterna"] -.-> PI["Raspberry Pi con CamillaDSP (previsto)"]
    PI -.-> S
    S -.-> I["Interfaccia UMC1820 (previsto)"]
    I -.-> FW["Finale stereo per i woofer (previsto)"]
    I -.-> FT["Finale stereo per i tweeter (previsto)"]
    FW -.-> W["Due SB16PFCR25-8 (previsto)"]
    FT -.-> T["Due SB26STCN-C000-4 (previsto)"]
```

Il ramo con il Raspberry Pi nasce da un requisito arrivato dopo: le casse devono suonare anche a computer spento. Un'interfaccia USB appartiene a un host per volta, quindi i due percorsi si alternano. La scelta dei finali, fatta sul costo, ha riaperto un punto già chiuso: la catena doveva essere bilanciata fino agli amplificatori, e quelli scelti hanno ingressi RCA. Come collegarli senza portarsi dietro ronzio si deciderà misurando la linea.

## I bassi in undici litri

Il primo cabinet pensato era profondo 300 mm: ruotato di trenta gradi verso chi ascolta ne occupava 375, su un ripiano profondo 300. Le tre varianti successive partono dall'ingombro. Quella di riferimento misura 220 × 190 × 430 mm, è in MDF da 18 mm e ha 11,2 litri lordi.

In quel volume il woofer scelto, a 60 Hz, sta 4,4 dB sotto il livello di riferimento. Un passa-alto a 35 Hz, che limita la corsa del cono, ne toglie un altro. Per tornare a -2 dB servono 3,4 dB di equalizzazione, cioè 2,2 volte la potenza a quella frequenza. La correzione funziona sui valori nominali: variando del dieci per cento i parametri del woofer, e fra 0,8 e 2,2 litri il volume occupato dai componenti, il risultato a 60 Hz va da -4,5 a +0,2 dB. Senza misurare l'altoparlante vero il bersaglio non si può dare per raggiunto.

Il reflex è stato calcolato in 108 scenari. In 72 di questi il condotto diritto non entra nel mobile, troppo poco profondo, e per ora il riferimento resta la cassa chiusa.

## Che cosa il banco ha smentito

La somma di due altoparlanti si calcola su numeri complessi, e il programma rifiuta una curva senza fase. Sommare i soli moduli dà un grafico plausibile proprio quando le due vie si cancellano.

Il controllo del volume era stato collaudato contro un motore finto che restituiva la configurazione appena ricevuta. Quello vero aggiunge valori predefiniti e applica le modifiche in modo asincrono: ora il programma rilegge finché richiesta e stato coincidono. Più istruttivo è stato il caso dell'arresto brutale. Se il pannello muore, CamillaDSP continua a suonare al livello di prima; alla riapertura il pannello impone quindi il silenzio, prima ancora di mostrare l'interfaccia. L'avvio normale è muto e a -60 dB, e il ritorno di un clock perso non riporta su il volume.

Un errore è costato tre decisioni di fila. Un appunto diceva che Akabak 3 era a 64 bit, e su quella riga si è progettato l'ambiente Wine. L'eseguibile è a 32 bit: bastava un comando per saperlo.

## Strumenti e stato

REW, Blender, Octave con MATAA e FreeCAD girano nativi. Akabak 3, VACS, VituixCAD ed EASE Focus stanno sotto Wine, perché una macchina virtuale aggiungerebbe latenza alla catena audio e cambierebbe l'identificativo a cui è legata la licenza di Akabak. I calcoli e i collaudi sono in Python, con 405 funzioni di prova in 42 file; il motore CamillaDSP viene esercitato a 44,1 e 48 kHz con file al posto delle periferiche. Le decisioni registrate sono 74.

Mancano la misura della stanza, i driver, il taglio dei pannelli, la taratura. Driver e finali sono candidati: nessun acquisto è autorizzato. Il lavoro corrente riguarda la macchina di studio, i suoi backup e la documentazione.
