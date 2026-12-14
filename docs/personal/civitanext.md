# civitanext

Piattaforma web di partecipazione civica per i giovani di una città.

- **Repository**: privato, non consultabile
- **Tecnologie**: Next.js 16, React 19, TypeScript, Prisma 7, PostgreSQL, Auth.js
- **Periodo**: 07/2026 - in corso

Piattaforma web di partecipazione civica per i giovani di Civitanova Marche: eventi con RSVP, forum, proposte con votazione e coda di approvazione, quiz civici, sondaggi, profilo con tessera digitale, mappa della città, spazi civici, timeline, rassegna stampa, mentorship, galleria e archivio documenti, webinar, notifiche push e un pannello di amministrazione con statistiche e gestione dei soci. Nasce da un prototipo di design ad alta fedeltà, conservato come riferimento, ed è ricostruita in Next.js 16 con Prisma 7 su PostgreSQL e Auth.js (credenziali e Google).

Stato: le funzionalità previste sono implementate e in gran parte verificate nel browser, comprese le misure di protezione (limiti di frequenza, validazione degli input, moderazione, cancellazione dell'account secondo il GDPR). La suite conta 353 test (Vitest per la logica, Playwright end-to-end su un Postgres reale) e la CI avvia l'app anche sul runtime di Cloudflare Workers. L'applicazione non è ancora in produzione: la piattaforma è scelta per lo staging (Cloudflare Workers e PostgreSQL su Neon), ma il primo deploy di staging non è stato eseguito e restano da configurare i segreti e gli account dei servizi esterni.
