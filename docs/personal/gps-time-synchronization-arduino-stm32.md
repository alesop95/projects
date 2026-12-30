# gps-time-synchronization-arduino-stm32

Tesi triennale: deriva dell'orologio di Arduino e STM32 misurata contro il tempo GPS.

- **Repository**: [alesop95/gps-time-synchronization-arduino-stm32](https://github.com/alesop95/gps-time-synchronization-arduino-stm32)
- **Tecnologie**: Arduino (C++), STM32 HAL, Contiki OS, Python 2.7 (pySerial)
- **Periodo**: 2017, concluso

Parte sperimentale della mia tesi triennale in Ingegneria elettronica/informatica: quanto sbaglia l'orologio di una scheda da pochi euro, lasciata andare per ore? Il riferimento è l'ora trasmessa dal GPS. Le schede sono due: un Arduino Uno, che conta i millisecondi dall'accensione con `millis()`, e uno STM32 Nucleo della famiglia L1, che ha un RTC hardware con un cristallo esterno da 32,768 kHz. Il repository conserva il codice di allora, non portato avanti.

## Due modi di confrontare lo stesso segnale

Il modulo GPS manda di continuo frasi di testo NMEA su seriale a 9600 baud. Entrambi i programmi cercano la frase `GPGGA` un carattere alla volta e ne prendono i dieci caratteri dell'ora, fino ai millisecondi. Da lì le strade si dividono.

```mermaid
flowchart TD
  G["Modulo GPS, frasi NMEA"] --> A["Arduino Uno"]
  G --> S["STM32 Nucleo L1"]
  A -->|"ora GPS e millis()"| P["Logger Python sul PC"]
  P --> C["CSV: tempo trascorso GPS e Arduino"]
  S --> F{"Primo fix?"}
  F -->|"sì"| I["Imposta l'RTC"]
  F -->|"no"| D["Differenza fra RTC e GPS"]
  I -.->|"poi scorre libero"| D
  D --> T["Scarto in millisecondi su seriale"]
```

Arduino non calcola niente. Affianca l'ora GPS al valore di `millis()` e spedisce la coppia al PC, dove uno script sottrae il primo campione e scrive i due tempi trascorsi in un CSV. Un contatore che parte da zero all'accensione non ha un'ora da confrontare, ha soltanto una durata.

Lo STM32 invece un'ora ce l'ha, e fa il confronto a bordo. Al primo fix regola l'RTC sull'ora GPS, poi non lo tocca più: se lo risincronizzasse, cancellerebbe la deriva che si vuole misurare. Il firmware gira su Contiki, un sistema operativo per nodi di sensori, e ogni trenta secondi apre la ricezione per un secondo soltanto:

```c
while (1){
etimer_set(&etimer, 29 * HELLO_INTERVAL);
PROCESS_WAIT_EVENT_UNTIL(etimer_expired(&etimer));
HAL_NVIC_EnableIRQ(USART3_IRQn);
HAL_UART_Receive_IT(&huart3, &byte, 1);
etimer_set(&etimer, 1*HELLO_INTERVAL);
PROCESS_WAIT_EVENT_UNTIL(etimer_expired(&etimer));
HAL_NVIC_DisableIRQ(USART3_IRQn);
}
```

Per i restanti 29 secondi l'interruzione della seriale è spenta e il processore ignora i caratteri del GPS.

## Il risultato

| Scheda | Orologio | Deriva in circa 4 ore | Equivale a |
|---|---|---|---|
| Arduino Uno | `millis()` | circa 5,0 s | circa 350 parti per milione |
| STM32 Nucleo L1 | RTC con cristallo a 32,768 kHz | circa 1,6 s | circa 110 parti per milione |

In questa acquisizione l'RTC ha sbagliato un terzo di Arduino. A quel ritmo Arduino perderebbe o guadagnerebbe mezzo minuto al giorno, lo STM32 una decina di secondi.

## Quanto ci si può fidare

È una sola acquisizione per scheda. Non ci sono ripetizioni, né prove a temperature diverse, né una stima dell'incertezza. I dati grezzi non sono nel repository, che riporta solo i due valori finali.

Anche la misura ha un suo errore. L'ora arriva dentro una frase di testo: a 9600 baud dieci caratteri impiegano circa dieci millisecondi, e nessuno dei due programmi usa il segnale di impulso al secondo che molti moduli GPS offrono. Su secondi di deriva pesa poco, ma impedirebbe di confrontare orologi più precisi. Resta poi una domanda aperta: un cristallo da orologio è dichiarato di solito entro qualche decina di parti per milione, e 110 sono di più. Il repository non contiene un'analisi della causa.

## Stato

Materiale archiviato. Lo script del PC è in Python 2.7 e nel file caricato ha perso l'indentazione; inoltre si aspetta la virgola fra i due valori, mentre lo sketch pubblicato scrive il punto e virgola. Del firmware c'è il file principale, senza la configurazione del progetto che contiene i divisori dell'RTC. Si legge per capire l'esperimento; per rifarlo servirebbe qualche ora di riparazioni.
