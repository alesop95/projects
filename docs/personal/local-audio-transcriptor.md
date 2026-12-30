# local-audio-transcriptor

Trascrizione locale di audio e video in testo ricercabile, con WhisperX.

- **Repository**: [alesop95/local-audio-transcriptor](https://github.com/alesop95/local-audio-transcriptor)
- **Tecnologie**: Python, WhisperX (faster-whisper), yt-dlp, ffmpeg, pyannote, SQLite FTS5, argos-translate, Gradio, Ollama
- **Periodo**: 06/2026 - 10/2026, fermo

Uno strumento da riga di comando, con un'interfaccia Gradio facoltativa, che trasforma audio, video e playlist di YouTube in testo con i tempi, poi lo indicizza e lo rende interrogabile. Il riconoscimento del parlato gira sempre sul computer che esegue il comando. La rete serve per scaricare da YouTube, per prendere i modelli la prima volta e, se si vuole, per mandare il testo a un modello linguistico ospitato altrove.

## Il percorso di una registrazione

```mermaid
flowchart TD
    L["File o cartella locale"] --> N["Sorgente normalizzata"]
    Y["YouTube con yt-dlp"] --> N
    N --> F["ffmpeg: audio in memoria a 16 kHz"]
    F --> W["WhisperX: testo e allineamento"]
    W --> D["Parlanti con pyannote, su richiesta"]
    D --> O["File txt, srt, vtt, json"]
    O --> I["Indice SQLite FTS5 con i tempi"]
    O --> T["Traduzione con argos-translate"]
    O --> S["Sintesi e riepilogo"]
    I --> Q["Domande con citazione del minuto"]
    Q --> M["Modello linguistico locale o in rete"]
    S --> M
```

L'audio decodificato non tocca il disco: ffmpeg lo passa su una pipe e il programma lo legge come array in memoria. ffmpeg arriva con un pacchetto Python, quindi non va installato a parte. WhisperX si importa solo quando serve e sta in un extra separato, così ricerca, sintesi e test funzionano anche su una macchina senza PyTorch. Se per una lingua manca il modello di allineamento, restano i tempi dei segmenti invece di quelli delle singole parole. Il riconoscimento dei parlanti richiede un token di Hugging Face.

## Rispondere citando il minuto

La domanda diventa una ricerca FTS5 sui termini significativi, i dodici passaggi migliori vanno al modello e le istruzioni gli impongono di citare fonte e istante. La ricerca è lessicale: chi chiede con parole diverse da quelle pronunciate può non trovare il passaggio, e gli embedding sono ancora da fare.

Per il modello linguistico il codice si aspetta un indirizzo compatibile con l'API di OpenAI, e il valore predefinito punta a Ollama sulla stessa macchina. C'è anche una via diretta all'API nativa di Ollama, aggiunta perché alcune versioni ignorano la dimensione del contesto sul livello compatibile e troncano i testi lunghi senza avvisare. La sintesi di un singolo file ha comunque un tetto suo, 48.000 caratteri, oltre il quale il testo viene tagliato. Il riepilogo di una playlist lavora in due passaggi e riusa le sintesi già scritte.

## Le misure che hanno scelto il modello

A ottobre 2026 lo strumento è stato provato su circa 80 ore di lezioni registrate, durata stimata in parte dal peso dei file. Il confronto è su un campione di cinque minuti, su CPU e con la lingua forzata a italiano.

| Modello e rilevatore di voce | Tempo su 5 minuti |
|---|---|
| `small`, pyannote | 120 s |
| `medium`, pyannote | 195 s |
| `medium`, Silero | 152 s |

La scelta è caduta su `medium` con Silero: separa meglio le frasi e recupera l'attacco dell'audio, che nelle altre due prove era inventato. In cambio conserva le esitazioni del parlato. Il campione però ingannava sulla durata totale, perché il caricamento del modello pesava per metà della prova. Una lezione intera di 10.002 secondi ha chiesto 2.079 secondi con `small`, 4,8 volte più veloce del tempo reale, e la stima per tutto il materiale con `medium` è scesa a circa 21 ore. Resta un'estrapolazione.

Forzare la lingua ha un rischio, annotato nel README a proposito di una playlist in inglese con il titolo in italiano: imporre la lingua sbagliata manda Whisper in ripetizioni senza senso.

## Un server lento per la ragione sbagliata

Le sintesi andavano a una seconda macchina con scheda grafica, che produceva 1,91 parole al secondo. Una prima decisione le aveva spostate su un modello locale da 2,81 parole al secondo. Il registro del servizio ha poi mostrato la causa: dopo un riavvio Ollama era partito prima dei driver della scheda, aveva cercato la GPU una volta sola e da cinque giorni lavorava sul processore. Fatto attendere il servizio, lo stesso modello con lo stesso testo è passato a 43,99 parole al secondo e il caricamento da 105,89 a 3,99 secondi. La decisione è stata ribaltata lo stesso giorno e ora ogni misura annota se il calcolo era su GPU o su CPU. L'avvio a freddo della macchina, quando è stata scritta la correzione, era ancora da provare.

## Lotti lunghi che si interrompono

Per le cartelle grandi c'è uno script PowerShell che riprende da dove era rimasto. All'inizio considerava fatto ogni video con un file di testo accanto, anche scritto a metà. Adesso pretende testo, sottotitoli e un ultimo sottotitolo oltre il 97% della durata; ciò che non passa si rifà. Lo stesso esame autorizza, a richiesta, la cancellazione del video.

La prova sul campo ha trovato un difetto che la lettura del codice non mostrava. ffprobe scrive «300.012000» e Windows in italiano legge il punto come separatore delle migliaia: la durata diventava trecento milioni di secondi e nessun video risultava completo.

## Stato

Il codice dell'applicazione è fermo a luglio 2026; a ottobre sono arrivati lo script per i lotti e due controlli, uno dei quali blocca il parlato trascritto prima che entri nel repository. I sei test, eseguiti da GitHub Actions su Linux e Windows, coprono formati, ricerca e statistiche. Il riconoscimento del parlato non ha test automatici. Mancano la ricerca semantica, l'esportazione in PDF ed EPUB e la modalità server.
