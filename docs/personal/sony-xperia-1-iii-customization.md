# sony-xperia-1-III-customization

Runbook e script per un Sony Xperia 1 III con LineageOS.

- **Repository**: [alesop95/sony-xperia-1-III-customization](https://github.com/alesop95/sony-xperia-1-III-customization)
- **Tecnologie**: LineageOS 22.2, Android, ADB e fastboot, PowerShell, Python (NumPy)
- **Periodo**: 2025, fermo

Procedure e piccoli strumenti per modificare un Sony Xperia 1 III su cui gira già LineageOS 22.2, cioè Android 15, con il bootloader sbloccato. Il punto di partenza sono 201 pagine di appunti Word, che uno script converte in 43 file Markdown divisi in quattro aree: software, audio, foto e video, giochi emulati. È soprattutto preparazione: recovery alternativa, copia completa e permessi di root sono scritti passo per passo, ma non sono stati eseguiti.

## Tornare indietro prima di andare avanti

Il telefono ha due copie delle partizioni di sistema, A e B, e ne usa una alla volta. La procedura parte da qui: la copia che funziona non si tocca, la recovery TWRP va sull'altra e, se qualcosa non parte, un comando di `fastboot` torna a quella buona.

```mermaid
flowchart TD
  L["LineageOS sullo slot attivo"] --> P["Preflight in sola lettura"]
  P --> G{"Bootloader e slot noti?"}
  G -->|"no"| S["Ci si ferma"]
  G -.->|"previsto"| I["Immagini di avvio dalla ROM"]
  I -.-> T["TWRP sullo slot passivo"]
  T -.-> Q{"TWRP parte?"}
  Q -.->|"no"| R["Ritorno allo slot buono"]
  Q -.->|"sì"| N["Copia completa"]
  N -.-> M["Root con Magisk"]
```

Il preflight esiste in PowerShell e in shell. Interroga il telefono con `adb` e `fastboot`, dice se il bootloader è sbloccato e quale slot è attivo, salva l'elenco completo delle variabili e non scrive niente sul dispositivo. I comandi che scrivono restano fuori dagli script e si danno a mano.

Gli appunti proponevano di salvare la partizione di avvio con `fastboot dump`. Il runbook lo scarta, perché `fastboot` non legge le partizioni in modo affidabile, e prende le immagini dalla ROM della stessa versione. Rileggendolo a dicembre 2026 è emersa una contraddizione: se il root non si attiva, il ripiego scrive l'immagine modificata su entrambi gli slot, e a quel punto quello buono non c'è più. Va corretto prima di usarlo.

## La fotocamera

È la parte provata davvero, nel 2025. Con un port della Google Camera la fotocamera frontale non funzionava bene e non si passava fra i tre obiettivi, anche dopo diverse configurazioni XML. Quel percorso è rimasto come archivio. Il runbook attuale usa le applicazioni di Sony, con uno script che installa otto pacchetti nell'ordine delle dipendenze e riepiloga gli esiti. Se funzionino tutte su LineageOS è ancora da verificare.

## Un file a 24 bit e 96 kHz lo è davvero?

L'intestazione di un file audio può dichiarare qualunque formato. `spectral-audit.py` guarda invece i campioni: prende due minuti dal centro del brano, stima lo spettro medio con il metodo di Welch e cerca la frequenza sotto cui sta il 99,9% dell'energia. Un file a 96 kHz che si ferma intorno ai 22 kHz viene probabilmente da un CD ricampionato. Un OR fra tutti i campioni mostra se gli ultimi otto bit di un file a 24 sono sempre a zero, cioè se la profondità è gonfiata. Un secondo script fa il controllo più grezzo, confrontando peso e durata con ciò che ci si aspetta dal formato.

La soglia del 99,9% ha un limite che la documentazione cita solo in parte. La musica ha poca energia in alto: in un calcolo su uno spettro modello che scende di 9 dB per ottava sopra 1 kHz, con contenuto vero fino a 48 kHz, il valore cade a circa 17 kHz e lo script segnalerebbe un falso. Per questo il verdetto è un sospetto da controllare sullo spettrogramma, che lo script disegna. Nessuno dei due strumenti è stato ancora collaudato su brani reali.

## Che cosa manca

Il progetto è fermo. Mancano la scelta del convertitore audio esterno e delle cuffie, quindi anche il runbook dell'audio, la correzione del ripiego per il root e l'esecuzione sul telefono. Per i giochi 3DS ci sono una procedura e una configurazione pronta; per Switch solo appunti. Gli script non hanno prove automatiche.
