# analog-to-digital-VHS-converter

Catena documentata per digitalizzare videocassette VHS in un master da conservazione.

- **Repository**: [alesop95/analog-to-digital-VHS-converter](https://github.com/alesop95/analog-to-digital-VHS-converter)
- **Tecnologie**: OBS Studio, StarTech SVID2USB232, Topaz Video AI (previsto)
- **Periodo**: 06/2026, fermo

Una catena per portare le videocassette VHS su file, con la documentazione per ripeterla allo stesso modo ogni volta. Nel repository non c'è un programma: ci sono le scelte sull'hardware, la configurazione di OBS Studio, il formato del master e i guasti già incontrati. La catena funziona, ma finora ha prodotto soltanto una cattura di prova.

## Dal nastro al file

```mermaid
flowchart TD
  V["Videoregistratore Daewoo ST220, PAL"] -- "composito e audio" --> A["Adattatore passivo da SCART a RCA"]
  A --> S["StarTech SVID2USB232, chip EM28xx"]
  S -- "USB: video e audio" --> O["OBS Studio"]
  O -- "solo ascolto" --> F["Focusrite Scarlett 2i4"]
  O -. "previsto" .-> M["Master AVI: MJPEG e PCM"]
  M -. "previsto" .-> T["Topaz Video AI"]
  M -. "previsto" .-> C["Copia compressa di consegna"]
  T -.-> C
```

Un fotogramma PAL contiene due semiquadri ripresi a venti millisecondi l'uno dall'altro, quindi un nastro porta 50 istanti al secondo e non 25. Molti adattatori USB da una decina di euro ne acquisiscono uno solo, e nessun programma può ricostruire l'altro. Per questo la scheda è stata scelta su un requisito solo, che li passasse entrambi.

La qualità massima la decide il videoregistratore. L'ST220 somma luminanza e colore prima dell'uscita SCART, e nessun cavo può separarli di nuovo: per avere un segnale migliore servirebbe un apparecchio con uscita S-Video.

## Il formato del master

Il master è previsto a 720x576 e 25 fotogrammi interlacciati al secondo, senza deinterlacciamento: AVI con video MJPEG a circa 30 Mbps, colore 4:2:2 e audio PCM a 48 kHz e 16 bit. MJPEG comprime con perdita, però tratta ogni fotogramma da solo. I codec come H.264 risparmiano spazio prevedendo un fotogramma dagli altri, e il rumore di un nastro, che cambia di continuo, è proprio ciò che si prevede peggio. Due ore occupano circa 28-30 GB.

La copia da guardare si ricava dopo, e lo stesso vale per l'ingrandimento con Topaz Video AI. Una rete neurale aggiunge dettagli plausibili che sul nastro non c'erano, quindi il suo risultato non può prendere il posto dell'originale.

## Driver e guasti

Il CD incluso con la scheda non serve su Windows 11: i suoi driver non dichiarano l'identificativo di quel dispositivo e l'installazione fallisce senza dirlo. Sul sito del produttore ce ne sono due. Ho installato quello BDA, firmato; l'altro, di tipo Twain, obbligherebbe a disattivare il controllo delle firme a ogni riavvio di Windows.

Per i fotogrammi persi la prima cosa da guardare è il carico del processore. Se è alto si riduce l'anteprima di OBS; se è basso il problema sta nel nastro o nelle testine, e si comincia da una cassetta di pulizia. Quando il segnale resta instabile serve un correttore della base dei tempi, che non ho.

## Stato

La cattura di prova, in H.264 e MP4, ha confermato collegamenti, driver e sorgenti in OBS. Il primo master deve ancora essere registrato, e il controllo principale sarà sui semiquadri: OBS ridimensiona l'immagine se area di lavoro e uscita hanno altezze diverse, e un ridimensionamento verticale li mescola. Non ci sono prove automatiche. Dopo ogni cattura si controllano a mano durata, peso atteso di circa 3,95 MB al secondo e sincronismo all'inizio, a metà e alla fine. Il lavoro è fermo da giugno 2026; restano da definire anche i parametri di Topaz e il formato della copia finale.
