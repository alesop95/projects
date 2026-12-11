# Sito aziendale intrawelt.com: migrazione, ricostruzione e messa in produzione

**Settore**: azienda di servizi linguistici e traduzione professionale

**Periodo**: 07/2026 - in corso

**Ruolo**: IT Manager e co-autore: infrastruttura, ambienti, rilascio e sicurezza; traduzione del sito in sviluppo

**Tecnologie**: Next.js, Payload CMS, PostgreSQL, TypeScript, Docker, Caddy, Proxmox VE, Microsoft Graph, Vitest, Playwright, WordPress (sito di partenza)

## Contesto

Il sito aziendale, [intrawelt.com](https://intrawelt.com/), girava su WordPress presso un hosting esterno. L'azienda ha deciso di riportarlo sotto il proprio controllo e poi di ricostruirlo su uno stack proprio. È un lavoro a più mani: il codice applicativo è in gran parte del team di sviluppo, io sono co-autore e conduco tutto ciò che sta fra il codice e la produzione.

## Cosa ho fatto

**Migrazione.** Ho portato il sito WordPress 1:1 dall'hosting esterno a una macchina virtuale interna, containerizzato con web server, database e reverse proxy separati. Quella copia resta in sola lettura come riferimento per migrare i contenuti.

**Ambienti e rilascio.** Tre rami legati a tre macchine: rami di sviluppo per tema, staging come vetrina raggiungibile solo dalla LAN, produzione su un server cloud con Caddy davanti e l'immagine costruita sulla macchina di produzione. Ho aperto e unito le pull request di rilascio, compresa quella della messa in produzione, e dopo il lancio ho fissato la regola per cui ogni correzione si sviluppa e si prova su staging e va in produzione con una sola pull request.

**Sicurezza.** Ho misurato che il firewall di sistema non protegge le porte pubblicate da Docker e ho legato il database alla sola interfaccia locale, con la verifica prima e dopo. Ho portato gli aggiornamenti di sicurezza dello stack (Next.js, React, sharp, Node) e ho reso l'immagine riproducibile fuori dalla macchina di sviluppo, con utente non privilegiato e nessun file di ambiente dentro.

**Posta, dati e salvataggi.** La posta dei moduli passa da Microsoft Graph con un permesso limitato a una sola casella e un certificato. La misura del traffico non riconosce il visitatore fra una visita e l'altra, i dati raccolti si conservano dodici mesi (la newsletter fino alla disiscrizione) e un salvataggio notturno gira in un contenitore dedicato verso lo storage di rete.

**Traduzione del sito, in sviluppo.** Sto costruendo lo strumento che esporta e reimporta i testi in XLIFF, tiene lo stato di traduzione nel CMS e protegge i segnaposto dei testi fissi del codice.

**Metodo.** Il repository lavora con memoria versionata, registro delle decisioni, prove automatiche (Vitest e Playwright, su un database di prova separato) e agenti di IA sotto regole scritte, con commit e push sempre manuali. Le decisioni di infrastruttura del sito stanno nel progetto di rete che conduco.

## Risultato

Il nuovo sito è in produzione su intrawelt.com dal 16/11/2026, con rilasci successivi fino all'aggiornamento di sicurezza dell'11/12/2026. Oggi è servito in italiano; le altre lingue e lo strumento di traduzione arriveranno dopo.
