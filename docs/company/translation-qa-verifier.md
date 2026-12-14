# Verifica di qualità delle traduzioni con LLM locali e via API

**Settore**: PMI di servizi alle imprese

**Periodo**: 10/2026 - in corso

**Ruolo**: IT Manager, responsabile del progetto per la direzione con modello locale primario, la governance del backup esterno e il banco di prova per lingua

**Tecnologie**: Python, FastAPI, HTMX, Alpine.js, Jinja2, Ollama, Anthropic API, Microsoft Entra ID, SQLite, pytest, Ruff, Mypy, GitHub Actions

## Contesto

Il controllo linguistico dei file esportati dal sistema di traduzione assistita si faceva a mano, segmento per segmento, e i project manager non avevano uno strumento comune né un modo di tenere sotto controllo il costo delle verifiche automatiche.

## Cosa è stato fatto

Una webapp condivisa su un server interno, usata dal browser dai project manager. Il project manager carica l'export, l'applicazione divide i segmenti in lotti di circa venti, li fa valutare in parallelo da un modello linguistico e ricompone un report Excel con esito, gravità, tipo di problema, correzione proposta e nota per ogni segmento, con copertura uno a uno fra righe in ingresso e righe del report. L'accesso passa dall'account aziendale Microsoft Entra ID, ogni job è visibile solo a chi l'ha lanciato, gli amministratori vedono i costi di tutti ma mai i documenti, la chiave API sta solo sul server e un registro unico ripartisce il costo per persona, modello e coppia di lingue. I job non si salvano su disco: restano in memoria per otto ore.

L'applicazione di partenza, con lettura dei file, suddivisione in lotti, client verso il modello, report, interfaccia e multiutente, è stata scritta da altri, e il codice è stato copiato nel repository a metà ottobre. Da lì il lavoro è mio. Ho deciso la direzione con il modello locale come motore primario, servito da Ollama su una macchina con GPU, e ho scritto il livello che rende l'applicazione neutra rispetto al modello: un protocollo comune per il client locale e per quello via API, e una catena di ripiego con un unico punto di decisione. Il modello via API è solo di riserva: non si usa mai per i progetti marcati come riservati, e per gli altri parte soltanto con l'autorizzazione esplicita del project manager, registrata prima della chiamata e conservata con una ricevuta di consegna. Ho aggiunto due limitatori di concorrenza distinti, uno per l'API esterna e uno per la GPU, i controlli deterministici su numeri e unità che entrano come indizi e mai come valutazioni, e la consegna degli eventi tecnici a un collettore di log.

Ho costruito anche un banco di prova per lingua: un corpus di frasi corrette e difettose per sedici lingue, con difetti iniettati, che decide quali coppie di lingue il motore locale può servire. La prima corsa, con un modello locale da 14 miliardi di parametri, ha riconosciuto 32 difetti su 32 fra numeri e unità e 10 su 32 fra le omissioni. Solo due coppie di lingue su sedici sono state ammesse al motore locale, e le altre quattordici restano al servizio esterno autorizzato. Con undici frasi per lingua il banco non distingue variazioni sotto i quindici punti, e l'ho dichiarato: la modifica del prompt che ho provato resta sotto quella soglia, e la leva successiva è la taglia del modello. Ho inoltre messo in piedi la CI con lint e controllo dei tipi a zero segnalazioni, una fixture sintetica per provare senza documenti dei clienti e i registri di progetto. Da fine novembre ogni sviluppatore lavora su rami propri con pull request verso il ramo di staging, con revisione reciproca.

## Risultato

Da quel punto il lavoro è mio. I passi del piano con modello locale primario sono completati, con 470 test verdi nella CI (misura di novembre). Resta l'installazione definitiva: sono previsti due ambienti separati, di prova e di produzione, su contenitori Linux, e al momento non sono ancora stati creati.
