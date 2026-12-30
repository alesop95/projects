# gps-time-synchronization-arduino-stm32

Bachelor's thesis: clock drift of Arduino and STM32 measured against GPS time.

- **Repository**: [alesop95/gps-time-synchronization-arduino-stm32](https://github.com/alesop95/gps-time-synchronization-arduino-stm32)
- **Technologies**: Arduino (C++), STM32 HAL, Contiki OS, Python 2.7 (pySerial)
- **Period**: 2017, completed

The experimental part of my bachelor's thesis in Electronic/Computer Engineering: how far off does the clock of a cheap board drift when you leave it running for hours? The reference is the time broadcast by GPS. There are two boards: an Arduino Uno, which counts milliseconds since power-on with `millis()`, and an STM32 Nucleo from the L1 family, which has a hardware RTC with an external 32.768 kHz crystal. The repository keeps the code as it was then; I have not taken it further.

## Two ways to compare the same signal

The GPS module continuously sends NMEA text sentences over serial at 9600 baud. Both programs look for the `GPGGA` sentence one character at a time and pick out the ten characters of the time field, down to milliseconds. From there they part ways.

```mermaid
flowchart TD
  G["GPS module, NMEA sentences"] --> A["Arduino Uno"]
  G --> S["STM32 Nucleo L1"]
  A -->|"GPS time and millis()"| P["Python logger on the PC"]
  P --> C["CSV: elapsed GPS and Arduino time"]
  S --> F{"First fix?"}
  F -->|"yes"| I["Set the RTC"]
  F -->|"no"| D["Difference between RTC and GPS"]
  I -.->|"then runs free"| D
  D --> T["Offset in milliseconds over serial"]
```

The Arduino computes nothing. It puts the GPS time next to the value of `millis()` and sends the pair to the PC, where a script subtracts the first sample and writes the two elapsed times to a CSV. A counter that starts from zero at power-on has no time of day to compare, only a duration.

The STM32 does have a time of day, so it compares on board. At the first fix it sets the RTC to GPS time and then leaves it alone: resynchronising would erase the very drift being measured. The firmware runs on Contiki, an operating system for sensor nodes, and every thirty seconds it opens reception for just one second:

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

For the other 29 seconds the serial interrupt is off and the processor ignores the GPS characters.

## The result

| Board | Clock | Drift over about 4 hours | Equivalent to |
|---|---|---|---|
| Arduino Uno | `millis()` | about 5.0 s | about 350 parts per million |
| STM32 Nucleo L1 | RTC with 32.768 kHz crystal | about 1.6 s | about 110 parts per million |

In this run the RTC was off by a third as much as the Arduino. At that rate the Arduino would gain or lose half a minute a day, the STM32 about ten seconds.

## How far to trust it

It is a single run per board. There are no repetitions, no tests at different temperatures and no uncertainty estimate. The raw data are not in the repository, which reports only the two final figures.

The measurement has its own error too. The time arrives inside a text sentence: at 9600 baud ten characters take about ten milliseconds, and neither program uses the pulse-per-second signal that many GPS modules provide. Against seconds of drift that matters little, but it would rule out comparing more accurate clocks. One question also stays open: a watch crystal is usually specified within a few tens of parts per million, and 110 is more than that. The repository contains no analysis of the cause.

## Status

Archived material. The PC script is in Python 2.7 and lost its indentation in the uploaded file; it also expects a comma between the two values, while the published sketch writes a semicolon. For the firmware there is the main file, without the project configuration that holds the RTC dividers. It is there to be read, to understand the experiment; running it again would take a few hours of repairs.
