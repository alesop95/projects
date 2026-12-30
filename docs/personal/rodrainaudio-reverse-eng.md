# rodrainaudio-reverse-eng

Report di reverse engineering hardware di un amplificatore per cuffie con DAC USB.

- **Repository**: [alesop95/rodrainaudio-reverse-eng](https://github.com/alesop95/rodrainaudio-reverse-eng)
- **Tecnologie**: LaTeX, analisi hardware di un DAC ES9023
- **Periodo**: 12/2025 - 06/2026, fermo

Studio di un amplificatore per cuffie economico, venduto con il marchio «Rod Rain audio», nel quale qualcuno ha montato una scheda DAC USB. Niente schema elettrico e nessuna documentazione del venditore: il percorso del segnale è ricostruito da fotografie dell'interno, datasheet, misure pubblicate da altri e dal comportamento sotto Windows 11. Il risultato è una trattazione in LaTeX di 20 pagine. Sull'apparecchio non è stata ancora fatta nessuna misura elettrica, e questo limite decide che cosa il documento può affermare.

## Dalla porta USB alle cuffie

```mermaid
flowchart TD
    U["USB-B"] --> R["Ricevitore USB-I2S, classe SA9023 (da confermare)"]
    Q["Oscillatore 12 MHz"] --> R
    R -->|"I2S"| D["DAC ES9023, 2 Vrms"]
    D --> F["Filtro RC"]
    F --> V["Potenziometro"]
    V --> A["Stadio cuffie a componenti discreti"]
    A --> C["Due jack cuffie"]
    I["RCA IN"] -.->|"passante, ipotesi"| O["RCA OUT"]
    F -.->|"da verificare"| O
```

Tre cose si leggono direttamente nelle foto: la scritta ES9023-DAC sulla scheda blu, i 12 MHz stampigliati sull'oscillatore, il toroide da due secondari a 12 V e 625 mA, cioè circa 15 VA. La sigla del ricevitore non si legge, quindi SA9023 è il nome del chip che di solito accompagna l'ES9023 e resta marcato da confermare.

Il telaio ricorda il Beyerdynamic A1. Quello di fabbrica però ha un solo jack cuffie e due ingressi RCA; qui i jack sono due, con un ingresso e un'uscita, e il trasformatore è piccolo per quella classe. Il documento lo tratta come un apparecchio ispirato all'A1 e usa i dati dell'originale come riferimento di famiglia.

## L'errore che cambiava la risposta

Una bozza precedente assegnava allo stadio cuffie un'impedenza d'uscita di circa 1 ohm e di conseguenza consigliava cuffie planari a bassa impedenza. Le misure indipendenti sull'A1 danno circa 100 ohm. Se l'apparecchio ha ereditato quella resistenza, il consiglio si rovescia, perché fra amplificatore e cuffia si forma un partitore.

| Cuffia | Livello perso con 100 ohm | Potenza con 100 ohm | Potenza con 1 ohm |
|---|---|---|---|
| 32 ohm | 12,3 dB | 46 mW | 734 mW |
| 300 ohm | 2,5 dB | 47 mW | 83 mW |
| 600 ohm | 1,3 dB | 31 mW | 42 mW |

Sono valori calcolati per 5 Vrms a monte del partitore. Una cuffia da 32 ohm perde tre quarti della tensione; una da 600 quasi non se ne accorge, e con 31 mW e una sensibilità di 96 dB per milliwatt arriva comunque a 110 dB. Conta anche la forma della curva: il picco d'impedenza alla risonanza alza i bassi di circa 0,9 dB su una HD 600 e di 0,25 dB su una DT 880 da 600 ohm.

Per questo la raccomandazione è la DT 880 da 600 ohm. Con 100 ohm è la meno colorata fra quelle confrontate, e con 1 ohm resta una buona scelta: il consiglio regge anche se l'ipotesi è sbagliata.

La stessa revisione ha corretto altri punti. L'ES9023 era descritto come dispositivo USB, mentre riceve I2S e ha bisogno di un ricevitore davanti; il guadagno massimo passa da 12 a 18 dB; nella parte teorica, la frequenza di Nyquist era associata a un giro intero della frequenza digitale invece che a mezzo.

## Due misure per chiudere

Ogni conclusione nel registro porta uno stato, documentata oppure da verificare, e per quelle aperte c'è la prova che le decide. La prima è un tono a 1 kHz misurato al jack a vuoto e poi su un resistore noto: dal rapporto fra le due tensioni esce l'impedenza d'uscita. La seconda riguarda le prese posteriori. Si manda lo stesso tono via USB e si guarda se compare su RCA OUT; poi si collega una sorgente a RCA IN e si spegne l'apparecchio. Se il segnale passa ancora, l'uscita è un semplice passante dell'ingresso, come nell'A1.

Il documento contiene anche una netlist SPICE con impedenza d'uscita, guadagno e cuffia come parametri, pronta per confrontare i due scenari, e la proposta di un selettore per ascoltare in cuffia un lettore CD. Nessuna delle due è andata oltre la carta: nel repository non ci sono risultati di simulazione e la modifica non è stata montata.

## Stato

Fermo da giugno 2026 alle due misure, che chiedono un multimetro e un resistore. Dopo quella data il repository ha ricevuto solo manutenzione. Il PDF si compila con TinyTeX, da un elenco di pacchetti versionato e con script per Windows e per Linux.
