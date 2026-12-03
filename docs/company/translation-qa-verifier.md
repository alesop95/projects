# Verifica di qualità delle traduzioni con LLM locali e via API

**Settore**: azienda di servizi linguistici e traduzione professionale

**Periodo**: 10/2026 - in corso

**Ruolo**: IT Manager, sviluppatore full-stack

**Tecnologie**: Python, FastAPI, HTMX, Alpine.js, Jinja2, Ollama, Anthropic API, Microsoft Entra ID

## Contesto

Il controllo linguistico dei file esportati dal sistema di traduzione assistita si faceva a mano, segmento per segmento, e i project manager non avevano uno strumento comune né un modo di tenere sotto controllo il costo delle verifiche automatiche.

## Cosa è stato fatto

Una webapp condivisa su un server interno, usata dal browser. Il project manager carica l'export, l'applicazione divide i segmenti in lotti di circa venti, li fa valutare in parallelo da un modello linguistico e ricompone un report Excel con esito, gravità, tipo di problema, correzione proposta e nota per ogni segmento, con copertura uno a uno fra righe in ingresso e righe del report. Il motore primario è un modello locale servito da Ollama su una macchina con GPU; il modello via API resta di riserva e non si usa mai per i progetti marcati come riservati. L'accesso passa dall'account aziendale Microsoft Entra ID, ogni job è visibile solo a chi l'ha lanciato, gli amministratori vedono i costi di tutti ma mai i documenti, la chiave API sta solo sul server e un registro unico ripartisce il costo per persona, modello e coppia di lingue. I job non si salvano su disco: restano in memoria per otto ore.

## Risultato

Sei fasi di sviluppo su sette completate, dalla lettura dei file al multiutente con costo per persona; resta l'installazione definitiva sul server, con servizio di sistema e HTTPS.
