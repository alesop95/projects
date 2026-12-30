# feature-based_characterization_loudspeakers

Tesi magistrale: predire la percezione di un altoparlante dalle sole misure oggettive.

- **Repository**: [alesop95/feature-based_characterization_loudspeakers](https://github.com/alesop95/feature-based_characterization_loudspeakers)
- **Tecnologie**: MATLAB (GUIDE, Statistics and Machine Learning Toolbox), Reaper con OSC, Python (SciPy)
- **Periodo**: 01/2020 - 05/2020, concluso

Tesi magistrale in Ingegneria delle telecomunicazioni al Politecnico di Milano, indirizzo Sound Engineering and Musical Acoustics, anno accademico 2019-2020. La domanda: si può stimare come suona un altoparlante partendo dalle sue misure, senza un test d'ascolto? Con i dati raccolti la risposta è no. Il lavoro vale per il metodo e per la spiegazione di quel no. Testo della tesi e codice sono nel repository.

## Il test d'ascolto

Quindici persone, tredici con esperienza di ascolto e due studenti delle superiori, hanno giudicato quattro woofer e, in una sessione separata, quattro tweeter. Gli altoparlanti suonavano uno alla volta, in casse chiuse identiche nascoste da tende acusticamente trasparenti, in una sala trattata con riverbero fra 0,15 e 0,2 secondi. Tre brani e tre domande: volume percepito, bilanciamento timbrico, preferenza. In tutto 36 giudizi a sessione, in circa mezz'ora.

L'interfaccia è in MATLAB e fa tre cose: decide che cosa suona, chiede il voto, lo salva. Manda l'audio alla scheda e, via OSC su una porta UDP locale, silenzia in Reaper tutte le tracce tranne quella dell'altoparlante giusto. Reaper sta in mezzo perché ogni traccia porta la propria equalizzazione: tutti i woofer hanno lo stesso taglio a 4 kHz, altrimenti si sarebbe giudicata la banda e non il driver. I livelli sono pareggiati a 75 dB(A) con rumore rosa, i brani fra loro in LUFS.

```mermaid
flowchart TD
  G["Interfaccia MATLAB"] -->|"audio"| S["Scheda audio, loopback"]
  G -->|"OSC, mute"| R["Reaper: 4 tracce equalizzate"]
  S --> R
  R --> A["4 altoparlanti nascosti"]
  A --> P["15 ascoltatori"]
  P -->|"voti"| Y["Voti per attributo"]
  A -->|"sweep in REW"| M["Risposta in asse e distorsione"]
  M --> X["13 descrittori, più parametri del driver"]
  Y --> L["Media pesata per ascoltatore"]
  X --> F["Regressioni e PLS"]
  L --> F
```

Lo slider non mostra numeri, perché chi ascolta tende a fermarsi sulle tacche. Il punteggio è assoluto, un suono e una domanda per volta: il confronto fra più altoparlanti insieme sarebbe stato più facile per chi ascolta, ma avrebbe reso ogni voto dipendente dai vicini.

L'ordine di presentazione è un compromesso. Un quadrato latino bilanciato chiede tante persone quante prove, e le prove erano 36 contro 15 ascoltatori. Ho usato un quadrato ciclico 36x36 e ne ho estratto quindici righe: ognuno parte da un punto diverso, ma dentro la sequenza ogni prova segue sempre la stessa, quindi l'influenza di un ascolto sul successivo non è compensata.

## Dalle curve ai numeri

Ogni altoparlante è stato misurato in sala con uno sweep logaritmico. Dalla risposta in asse e dalla distorsione armonica escono tredici descrittori: centroide, rolloff, curtosi, entropia, piattezza e altri presi dall'analisi musicale, qui applicati a una curva di risposta invece che a un brano. Alcuni sono vettori per bande, e con i parametri elettromeccanici si arriva a 59 colonne per i woofer e 31 per i tweeter.

I voti dei quindici si fondono in uno per attributo, dando meno peso a chi si discosta dalla media del gruppo. Nel repository c'è anche una variante STATIS, scritta e non usata nel modello finale.

## Perché non predice

Cinquantanove colonne e quattro altoparlanti. Ripetere le righe per i tre brani porta a dodici osservazioni, ma quelle distinte restano quattro. La divisione 70/30 fra addestramento e prova si vede bene nel codice:

```matlab
Y_3WAY_WOOF_TRAIN = Y_3WAY_WOOF(:,attr,train_indexes);
Y_3WAY_WOOF_TEST = Y_3WAY_WOOF(:,attr,test_indexes);
switch attr
    case 1
        X_train = X1;
        X_test = X1;
```

Si dividono gli ascoltatori, mentre gli altoparlanti sono gli stessi da entrambe le parti. Il modello quindi non viene mai provato su un driver che non ha visto, e nemmeno così funziona. Regressione lineare, stepwise e SVR polinomiale, con cinque descrittori scelti da ReliefF, danno R² negativo sulla prova: peggio che rispondere sempre con la media. La PLS sul volume percepito arriva a 0,63 in addestramento e torna negativa in prova.

Per vedere che cosa sarebbe cambiato con più altoparlanti ho tenuto i voti veri e ho messo al posto delle misure dodici righe di numeri casuali. Le metriche migliorano parecchio, i coefficienti restano non significativi. Con così pochi punti nemmeno un buon R² avrebbe provato qualcosa.

C'era poco anche dal lato dei voti. L'ANOVA a una via conferma che gli ascoltatori differiscono fra loro, ma la correlazione dei singoli con la media del gruppo si ferma, a seconda della domanda, fra 0,08 e 0,28, e le preferenze medie dei quattro woofer fra 0,46 e 0,49 su una scala da zero a uno. Quasi tutti hanno detto che giudicare in assoluto un driver da solo era innaturale.

## Il confronto con un modello pubblicato

Senza altri ascolti possibili ho allargato le misure: 35 woofer, con la risposta completa ricostruita unendo il campo lontano misurato e le basse frequenze calcolate dai parametri lineari. Su queste curve ho applicato un modello di preferenza già validato in letteratura, che però nasce per diffusori completi, portando il limite superiore delle bande a circa 3,5 kHz. Il modello mette al primo posto il woofer più pregiato; i miei ascoltatori lo avevano messo all'ultimo. Tolte le tende, quasi metà di loro disse che il preferito doveva essere senza dubbio quello.

La tesi stima che cosa servirebbe: circa 860 voti per attributo, cioè 14 altoparlanti con quattro brani, a parità di ascoltatori.

## Che cosa si può rifare

Misure e voti grezzi non sono nel repository, quindi il codice si legge ma i risultati non si rigenerano. La regressione completa c'è per i woofer; lo script dei tweeter si ferma al caricamento dei dati.
