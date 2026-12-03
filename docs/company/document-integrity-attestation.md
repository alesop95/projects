# Attestazione crittografica d'integrità dei documenti ricevuti e delle traduzioni

**Settore**: azienda di servizi linguistici e traduzione professionale

**Periodo**: 10/2026 - in corso

**Ruolo**: IT Manager, progettista e sviluppatore

**Tecnologie**: C# (.NET, Windows desktop), SHA-256, RFC 3161 timestamps, CMS signatures, X.509, Outlook

## Contesto

Un cliente chiedeva, nei requisiti di sicurezza di un capitolato, di poter dimostrare che i documenti ricevuti non fossero stati modificati fra la ricezione e la consegna della traduzione.

## Cosa è stato fatto

Uno studio di implementazione e un prototipo di applicazione desktop per i project manager, che non lanciano comandi: aprono una finestra e lavorano sulla mail, non sui singoli file, con un clic per tutti gli allegati di un messaggio, oppure trascinando i file ricevuti da altri canali. L'applicazione calcola le impronte SHA-256 degli originali, le lega a una marca temporale RFC 3161 e a una firma CMS con certificato X.509, e registra che cosa è stato consegnato. Il codice versionato non contiene segreti né indirizzi interni, e l'eseguibile si compila solo nella propria cartella per non far scattare le difese degli endpoint.

## Risultato

Il prototipo è stato rilasciato in versioni datate e provato; resta una proposta, non ancora adottata come misura aziendale.
