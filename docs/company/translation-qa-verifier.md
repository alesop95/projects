# Verifica di qualità delle traduzioni con LLM locali e via API

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2026 - in corso

**Ruolo**: Head of IT, responsabile del progetto per la direzione con modello locale primario, la governance del backup esterno e il banco di prova per lingua

**Tecnologie**: Python, FastAPI, HTMX, Alpine.js, Jinja2, Ollama, Anthropic API, Microsoft Entra ID, SQLite, pytest, Ruff, Mypy, GitHub Actions

## Il controllo da automatizzare

I file esportati dal sistema di traduzione assistita si controllavano a mano, un segmento dopo l'altro. I project manager non avevano uno strumento in comune, né un modo di tenere sotto controllo il costo delle verifiche automatiche. La webapp gira su un server interno e si usa dal browser: si carica l'export, si riceve un report Excel che per ogni segmento dà esito, gravità, tipo di problema, correzione proposta e nota.

Le righe del report corrispondono una a una alle righe in ingresso. È un vincolo voluto: un report che elencasse solo gli errori lascerebbe il dubbio se un segmento assente sia corretto o sia andato perso per strada.

```mermaid
flowchart TD
    X["Export del sistema CAT"] --> B["Lotti di circa 20 segmenti"]
    X --> K["Controlli su numeri e unità"]
    B --> D["Punto unico di decisione"]
    K -->|"indizi"| D
    D --> L["Modello locale: Ollama su GPU"]
    D --> A["Autorizzazione registrata del project manager"]
    A --> E["Modello via API, di riserva"]
    L --> R["Report Excel, una riga per segmento"]
    E --> R
```

## Quale modello risponde, e chi lo decide

La webapp di base, dalla lettura dei file all'interfaccia multiutente, esisteva già quando ho preso in carico il progetto a metà ottobre 2026. La mia parte comincia da lì, con una scelta di direzione: il motore primario è un modello locale servito da Ollama su una macchina con GPU, e quello via API resta di riserva.

Per farlo ho introdotto un protocollo comune ai due client e una catena di ripiego con un solo punto di decisione. Tutte le condizioni che portano un testo fuori dalla rete stanno quindi in un posto che si può leggere e provare. Un progetto marcato come riservato non arriva mai al servizio esterno. Per gli altri serve l'autorizzazione esplicita del project manager, che viene registrata prima della chiamata e conservata insieme a una ricevuta di consegna. L'ordine è importante: se la registrazione seguisse la chiamata, un errore fra le due lascerebbe un invio senza traccia.

I limitatori di concorrenza sono due, perché le risorse da proteggere si esauriscono in modo diverso. L'API esterna ha limiti di traffico e un costo per richiesta, la GPU ha una memoria finita. Con un limite unico, il valore giusto per l'una sarebbe sbagliato per l'altra.

Numeri e unità di misura passano anche da controlli deterministici. Il loro esito entra nella richiesta al modello come indizio e non diventa mai un verdetto, dato che una cifra diversa fra sorgente e traduzione può essere un errore oppure una conversione corretta.

## Il banco di prova per lingua

Quali coppie di lingue affidare al modello locale lo decide una misura. Ho costruito un corpus di frasi corrette e difettose per sedici lingue, con difetti inseriti apposta, e l'ho fatto valutare a un modello da 14 miliardi di parametri.

| Difetti inseriti | Riconosciuti |
|---|---|
| Numeri e unità | 32 su 32 |
| Omissioni | 10 su 32 |

In questa corsa il modello ha trovato tutti i numeri sbagliati e ha perso circa due omissioni su tre. Solo due coppie di lingue su sedici sono state ammesse al motore locale; le altre quattordici restano al servizio esterno autorizzato.

Il banco ha un limite che va detto accanto ai risultati: con undici frasi per lingua non distingue variazioni sotto i quindici punti. Ho provato una modifica del prompt e l'effetto è rimasto sotto quella soglia, quindi non posso dire se sia servita. La prossima prova riguarda la taglia del modello.

## Dati, accessi, costi

L'accesso passa dall'account aziendale su Microsoft Entra ID. Ogni job è visibile soltanto a chi l'ha lanciato; gli amministratori vedono i costi di tutti e mai i documenti. I job restano in memoria per otto ore e non vengono scritti su disco, con la conseguenza che un riavvio del servizio li cancella. Un registro unico ripartisce la spesa per persona, modello e coppia di lingue. Gli eventi tecnici vanno a un collettore di log.

Le prove usano una fixture sintetica, così nessun documento di clienti entra nel repository. La CI su GitHub Actions esegue pytest, Ruff e Mypy, con lint e tipi a zero segnalazioni. Da fine novembre si lavora su rami separati, con pull request verso il ramo di staging e revisione reciproca.

## Stato a dicembre 2026

I passi del piano con modello locale primario sono completati e la CI contava 470 test verdi a novembre. Manca l'installazione definitiva: i due ambienti previsti, prova e produzione, su contenitori Linux, non sono ancora stati creati.
