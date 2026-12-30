# harmonic-tension-vst3

Plugin VST3 che trasforma la tensione armonica del MIDI in controllo delle luci.

- **Repository**: [alesop95/harmonic-tension-vst3](https://github.com/alesop95/harmonic-tension-vst3)
- **Tecnologie**: C++, JUCE, VST3
- **Periodo**: 03/2019 - 08/2019, concluso

Un plugin VST3 che ascolta il MIDI suonato sul palco, misura quanto si sta muovendo l'armonia e manda il risultato alle luci. È scritto in C++ con JUCE ed è un progetto da studenti, fatto con un altro studente che è coautore del documento tecnico. È stato provato dal vivo il 9 e 10 agosto 2019 a Festivalle, festival di musica elettronica nella Valle dei Templi ([video della demo](https://www.youtube.com/watch?v=wB-U9s4ASQo), [documento sul modello](https://drive.proton.me/urls/KHMJ76J6RR#cSM_oJpX6Ky4)). È rimasto un prototipo.

## L'armonia come distanza

Per pilotare una luce serve un numero, e la tensione armonica di solito si descrive a parole. Lo Spiral Array Model di Elaine Chew la rende misurabile: dispone i nomi delle note su un'elica in ordine di quinte, un quarto di giro a passo, e in quello spazio ciò che suona affine sta vicino. Accordi e tonalità sono medie pesate dei punti che li compongono e cadono all'interno dell'elica. Le note suonate hanno a loro volta un baricentro, il centro di effetto.

Il plugin costruisce all'avvio 35 nomi di nota, da Fa doppio bemolle a Si doppio diesis, e da questi 25 tonalità maggiori e 25 minori. Da lì ricava tre misure: il diametro della nuvola, cioè la distanza massima fra le note di un accordo; lo spostamento del centro di effetto fra un gruppo di note e il successivo; la distanza fra il centro di effetto e la tonalità del brano, il *tensile strain*.

## Dalla nota al dimmer

```mermaid
flowchart TD
  D["Tracce MIDI nella DAW"] --> V["Plugin VST3"]
  V --> N["Nome della nota: enarmonico più vicino"]
  N --> G["Gruppi di attacchi, soglia 50 ms"]
  G --> C["Centro di effetto, media mobile"]
  C --> N
  C --> T["Spostamento e diametro"]
  C --> K["Tonalità e tensile strain"]
  K --> E["Finestra del plugin"]
  T --> X["Control Change, canale 8"]
  X --> P["Porta virtuale loopMIDI"]
  P --> M["MadMapper"]
  M --> L["LED sul palco"]
```

Il MIDI dà un problema subito: il tasto 66 è Fa diesis o Sol bemolle, e sull'elica stanno in due punti lontani. Il plugin sceglie il nome più vicino al centro di effetto corrente, quindi il contesto già suonato decide come leggere la nota nuova, senza bisogno di conoscere prima la tonalità.

Il centro di effetto si aggiorna ogni due gruppi di attacchi con una media esponenziale: il 4% viene dalle note nuove, il resto dalla storia. Il valore per le luci unisce diametro e spostamento, livellati una seconda volta sul valore precedente, mentre il *tensile strain* si vede solo nella finestra del plugin:

```cpp
valueToSend = int(zeta*(100.0 + 6*cloudDiameter + 150*harmTension)
            + (1-zeta)*(100.0 + 6*cloudDiameter_prev + 150*harmTension_prev));
if (valueToSend > 127)
    valueToSend = 127;
```

La base è 100 su 127, perciò la luce non si spegne mai: l'armonia la muove nella parte alta della corsa. Il plugin esce in MIDI e non in un protocollo per luci, così la mappatura sui LED resta in MadMapper, che è fatto per quello. Le porte virtuali servono a uscire dalla DAW.

## Che cosa non ha funzionato

La tonalità automatica. Nel modello originale ogni nota pesa per la sua durata su un tempo che scorre regolare, mentre il plugin si sveglia a ogni Note On: conta gli attacchi, ignora durate e silenzi. Sul nome delle note l'errore non si vede. Sulle tonalità sì, perché stanno su un'elica più interna e quindi più vicine fra loro. Nella schermata del documento, sulla sonata op. 31 n. 3 di Beethoven in Mi bemolle maggiore, il plugin stima Fa minore. La stima converge soltanto dopo molto tempo, e la scelta è stata di far impostare la tonalità a mano da un menu. Quella automatica resta a video come indicazione.

Il codice, riletto oggi, ha altri limiti. Apre le porte MIDI dentro `processBlock`, cioè nel thread audio e a ogni blocco, quando andrebbero aperte una volta sola alla preparazione. Il diametro si calcola prima di aggiungere la nota appena arrivata e il ciclo salta anche l'ultima in elenco: con una triade di Do maggiore ricevuta in un solo blocco il risultato è zero invece di 1,79, e il contributo compare dalla quarta nota. Il cambio di pattern delle luci, citato nel documento, nel repository è commentato: resta attiva la sola luminosità.

## Stato

Sono circa 1.270 righe in quattro file, con la classe principale che porta ancora il nome generato da JUCE. Mancano test automatici e file di progetto JUCE, quindi dal solo repository il plugin non si compila. I nomi delle porte loopMIDI sono scritti nel codice, e questo lo lega a Windows e a quella configurazione. La prova che esiste è il palco: due serate, un video e nessuna misura di latenza.
