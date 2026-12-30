# gps-time-synchronization-arduino-stm32

Tesis de grado: deriva del reloj de Arduino y STM32 medida frente al tiempo GPS.

- **Repositorio**: [alesop95/gps-time-synchronization-arduino-stm32](https://github.com/alesop95/gps-time-synchronization-arduino-stm32)
- **Tecnologías**: Arduino (C++), STM32 HAL, Contiki OS, Python 2.7 (pySerial)
- **Periodo**: 2017, finalizado

Parte experimental de mi tesis de grado en Ingeniería electrónica/informática: ¿cuánto se desvía el reloj de una placa de pocos euros si se deja funcionando durante horas? La referencia es la hora que transmite el GPS. Las placas son dos: un Arduino Uno, que cuenta los milisegundos desde el encendido con `millis()`, y una STM32 Nucleo de la familia L1, que tiene un RTC por hardware con un cristal externo de 32,768 kHz. El repositorio conserva el código de entonces, sin continuación.

## Dos formas de comparar la misma señal

El módulo GPS envía sin parar frases de texto NMEA por el puerto serie a 9600 baudios. Los dos programas buscan la frase `GPGGA` carácter a carácter y toman los diez caracteres de la hora, hasta los milisegundos. A partir de ahí los caminos se separan.

```mermaid
flowchart TD
  G["Módulo GPS, frases NMEA"] --> A["Arduino Uno"]
  G --> S["STM32 Nucleo L1"]
  A -->|"hora GPS y millis()"| P["Registrador Python en el PC"]
  P --> C["CSV: tiempo transcurrido GPS y Arduino"]
  S --> F{"¿Primer fix?"}
  F -->|"sí"| I["Ajusta el RTC"]
  F -->|"no"| D["Diferencia entre RTC y GPS"]
  I -.->|"después corre libre"| D
  D --> T["Desfase en milisegundos por serie"]
```

Arduino no calcula nada. Pone la hora GPS junto al valor de `millis()` y manda la pareja al PC, donde un script resta la primera muestra y escribe los dos tiempos transcurridos en un CSV. Un contador que empieza en cero al encenderse no tiene una hora que comparar, solo una duración.

La STM32 sí tiene hora, y hace la comparación en la propia placa. Con el primer fix ajusta el RTC a la hora GPS y después no lo vuelve a tocar: si lo resincronizara, borraría la deriva que se quiere medir. El firmware corre sobre Contiki, un sistema operativo para nodos de sensores, y cada treinta segundos abre la recepción durante un solo segundo:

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

Durante los otros 29 segundos la interrupción del puerto serie está apagada y el procesador ignora los caracteres del GPS.

## El resultado

| Placa | Reloj | Deriva en unas 4 horas | Equivale a |
|---|---|---|---|
| Arduino Uno | `millis()` | unos 5,0 s | unas 350 partes por millón |
| STM32 Nucleo L1 | RTC con cristal de 32,768 kHz | unos 1,6 s | unas 110 partes por millón |

En esta adquisición el RTC se desvió un tercio que Arduino. A ese ritmo, Arduino ganaría o perdería medio minuto al día y la STM32 unos diez segundos.

## Hasta dónde fiarse

Es una sola adquisición por placa. No hay repeticiones, ni pruebas a distintas temperaturas, ni una estimación de la incertidumbre. Los datos en bruto no están en el repositorio, que solo recoge los dos valores finales.

La medida también tiene su propio error. La hora llega dentro de una frase de texto: a 9600 baudios, diez caracteres tardan unos diez milisegundos, y ninguno de los dos programas usa la señal de pulso por segundo que ofrecen muchos módulos GPS. Frente a segundos de deriva pesa poco, pero impediría comparar relojes más precisos. Queda además una pregunta abierta: un cristal de reloj suele especificarse dentro de unas decenas de partes por millón, y 110 son más. El repositorio no contiene un análisis de la causa.

## Estado

Material archivado. El script del PC está en Python 2.7 y en el archivo subido ha perdido la indentación; además espera una coma entre los dos valores, mientras que el sketch publicado escribe un punto y coma. Del firmware está el archivo principal, sin la configuración del proyecto que contiene los divisores del RTC. Sirve para leer y entender el experimento; repetirlo exigiría unas horas de reparaciones.
