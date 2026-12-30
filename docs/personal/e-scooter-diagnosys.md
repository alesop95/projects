# e-scooter-diagnosys

Diagnosi da utente finale di un difetto in garanzia sulle batterie di uno scooter elettrico.

- **Repository**: [alesop95/e-scooter-diagnosys](https://github.com/alesop95/e-scooter-diagnosys)
- **Tecnologie**: Python, RapidOCR, openpyxl, grafici SVG, HTML verso PDF con chrome-headless-shell
- **Periodo**: 07/2025 - in corso

Uno scooter elettrico con due batterie estraibili, in garanzia, dà tre sintomi insieme: i pacchi si scaricano in modo disuguale, l'app perde a tratti la lettura di uno dei due, la carica cala a mezzo fermo. La prima ipotesi era un pacco difettoso. Questo progetto raccoglie i dati per capire se il guasto stia in un pacco o nel veicolo, usando quello che ha in mano un utente: l'app del costruttore, il cruscotto e un telefono.

## Le osservazioni

Le finestre di rilevazione sono cinque, fra luglio 2025 e novembre 2026. Non coprono sedici mesi di fila: due stanno nell'estate 2025, tre fra la fine di luglio e novembre 2026, e in mezzo restano poche letture sparse. La prima conta 81 tragitti per 467 km, l'ultima 213 sessioni di lettura.

I ragionamenti seguono il numero di serie dei pacchi e non le lettere A e B dell'app, perché lo stesso pacco ha cambiato alloggiamento. Nell'agosto 2026 il pacco sospetto è stato sostituito con uno del centro assistenza, mai montato prima su questo mezzo. È la prova più utile di tutto il lavoro: un difetto del pacco se ne sarebbe andato con lui.

```mermaid
flowchart TD
    S["Tre sintomi: squilibrio, letture perse, cali da fermo"] --> Q{"Pacco o veicolo?"}
    Q --> C["Consumo in marcia e autonomia"]
    Q --> X["Sostituzione del pacco sospetto"]
    Q --> F["Soste a contachilometri fermo"]
    C --> C1["Stabili: celle senza segni di degrado"]
    X --> X1["I sintomi continuano con il pacco nuovo"]
    F --> F1["I due pacchi perdono carica insieme"]
    C1 --> V["Ipotesi: causa nel veicolo"]
    X1 --> V
    F1 --> V
    V -.-> D["Conferma con lo strumento ufficiale, prevista"]
```

I risultati numerici, con i loro limiti, saranno pubblicati a caso chiuso.

## Dalle schermate ai documenti

```mermaid
flowchart TD
    A["Schermate dell'app"] --> B["Catalogo con hash e istante"]
    B --> C["OCR locale, RapidOCR"]
    C --> D{"Valore plausibile?"}
    D -->|"sì"| E["Bozza delle letture"]
    D -->|"no"| F["Ritaglio da guardare a mano"]
    F --> E
    E --> G["Trascrizione verificata"]
    G --> H["Statistica e grafici"]
    G --> I["Foglio di calcolo"]
    H --> J["Documenti PDF"]
    H -.-> K["Pagina web, prevista"]
```

Le schermate hanno tutte la stessa risoluzione e l'app mette ogni dato nella stessa fascia, quindi il lettore cerca l'etichetta e prende il valore sulla sua riga. Se il rilevatore di testo salta una cifra isolata, quel riquadro passa direttamente al riconoscitore. Provato sulla quarta finestra contro la trascrizione manuale, ha letto uguali 834 valori su 885; 20 erano diversi, quasi tutti segnalati come dubbi, e 31 non letti. Sul lotto della quinta, 988 immagini, i campi da ricontrollare erano una cinquantina.

Le sei prove statistiche stanno in un foglio Excel come formule native, scritte da openpyxl, così chi lo riceve può rifare i conti cella per cella. I documenti per l'officina dicono le stesse cose senza gergo. Un comando rigenera tutto dai dati e chiude con otto controlli, fra cui le impronte dei file originali. Un altro controllo è nato da un errore: una versione riassuntiva era scesa a cinque pagine e aveva perso prove e richieste, senza che nessun file fosse sbagliato preso da solo.

## Stato

Il caso è aperto. Che la causa sia nel veicolo resta un'ipotesi finché non la verifica lo strumento diagnostico ufficiale, e quale componente sia non è stabilito. Sono pubblici il metodo e il codice; schermate, letture e documenti restano fuori dal repository.
