# gps-time-synchronization-arduino-stm32

Tesi triennale: deriva dell'orologio di Arduino e STM32 misurata contro il tempo GPS.

- **Repository**: [alesop95/gps-time-synchronization-arduino-stm32](https://github.com/alesop95/gps-time-synchronization-arduino-stm32)
- **Tecnologie**: Arduino (C++), STM32 HAL, Contiki OS, Python 2.7 (pySerial)
- **Periodo**: 2017, concluso

Lavoro sperimentale della tesi di laurea triennale in Ingegneria elettronica/informatica: misura la deriva dell'orologio di due piattaforme embedded usando il tempo GPS come riferimento. Un Arduino Uno, che conta il tempo con il contatore software millis(), e uno STM32 Nucleo della famiglia L1, che usa il proprio RTC hardware con un cristallo esterno da 32,768 kHz, ricevono le frasi NMEA dallo stesso modulo GPS e registrano lo scarto per più ore.

Su Arduino uno sketch legge l'ora dalla frase $GPGGA e la invia con millis() a un logger Python che scrive CSV. Il firmware STM32, su Contiki OS e HAL, configura i prescaler dell'RTC per un tick a 1 Hz dall'oscillatore LSE e lo confronta periodicamente con il GPS. In una singola acquisizione di circa quattro ore l'Arduino deriva di circa 5 secondi, lo STM32 di circa 1,6: in quella misura l'RTC a cristallo risulta circa tre volte più stabile.
