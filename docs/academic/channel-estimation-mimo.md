# Channel Estimation and Equalization for MIMO Systems

**Periodo**: 2017/2018

**Ruolo**: autore, durante la laurea magistrale in Ingegneria delle telecomunicazioni

**Contesto**: primo elaborato di un corso di elaborazione dei segnali al Politecnico di Milano, anno accademico 2017/2018, consegnato a gennaio 2018

**Tecnologie**: MATLAB

## Il problema

Un sistema MIMO ha più antenne sia in trasmissione sia in ricezione, e ogni antenna ricevente sente la somma di tutti i segnali trasmessi. Con tre antenne per lato, i percorsi da stimare sono nove. Per farlo si trasmette una sequenza che il ricevitore conosce già, qui blocchi di venti campioni ripetuti, e dal confronto fra ciò che arriva e ciò che è partito si ricava il canale. Il rumore complica le cose, perché è correlato fra le tre linee.

```mermaid
flowchart TD
  T["Sequenze note, blocchi da 20 campioni"] --> C["Canale 3x3 simulato"]
  R["Rumore correlato fra le linee"] --> C
  C --> Y["Segnali ricevuti"]
  Y --> S["Stima del canale a massima verosimiglianza"]
  Y --> D["Recupero dei segnali a canale noto: ML e MMSE"]
  S --> E["Errore quadratico medio"]
  D --> E
  L["Limite di Cramér-Rao"] --> E
```

## Stimare il canale

I nove coefficienti diventano un unico vettore e il problema resta lineare. Il prodotto di Kronecker tiene compatte le matrici che ne derivano, sia nei conti a mano sia nel codice. Ogni simulazione si ripete fino a ottocento volte e l'errore quadratico medio si confronta con il limite di Cramér-Rao, cioè l'errore minimo raggiungibile da uno stimatore non distorto.

Il caso più istruttivo è quello in cui il canale ha memoria e ogni percorso passa da uno a cinque coefficienti, 45 in tutto. La relazione ne dà due soluzioni. La prima usa la periodicità delle sequenze e approssima il primo e l'ultimo blocco come se fossero uguali a quelli centrali: i conti si riducono molto, ma l'errore risulta circa tre volte sopra il limite. La seconda imposta tutto come un'unica convoluzione, costa di più e nelle simulazioni raggiunge il limite.

## Recuperare i segnali

L'ultima parte rovescia la domanda: il canale è noto e si cercano i segnali trasmessi. Ho confrontato la massima verosimiglianza (ML) con lo stimatore a minimo errore quadratico medio (MMSE), che conosce anche la statistica del segnale. Quando il rumore domina, quella conoscenza riduce l'errore; quando il segnale è forte i due metodi danno lo stesso risultato.

È un lavoro di sola simulazione, senza misure su un canale reale. Formule, grafici e codice sono nel [PDF completo](https://drive.proton.me/urls/X17ZP29GR4#zwkFN_Cx9ipD), in inglese.
