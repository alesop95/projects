# Sito aziendale intrawelt.com: migrazione, ricostruzione e messa in produzione

**Settore**: azienda di servizi linguistici e traduzione professionale

**Periodo**: 07/2026 - in corso

**Ruolo**: Head of IT e co-autore: infrastruttura, ambienti, rilascio e sicurezza; traduzione del sito in sviluppo

**Tecnologie**: Next.js, Payload CMS, PostgreSQL, TypeScript, Docker, Caddy, Proxmox VE, Microsoft Graph, Vitest, Playwright, WordPress (sito di partenza)

## Da un hosting esterno a uno stack proprio

Il sito aziendale, [intrawelt.com](https://intrawelt.com/), girava su WordPress presso un hosting esterno. L'azienda ha deciso di riportarlo sotto il proprio controllo e poi di ricostruirlo. Il lavoro è a più mani: il codice applicativo, Next.js con Payload CMS, è in gran parte del team di sviluppo; io sono co-autore e conduco ciò che sta fra il codice e la produzione.

Il primo passo è stato portare il sito WordPress com'era su una macchina virtuale interna, in contenitori separati per web server, database e reverse proxy. Quella copia è servita da riferimento per migrare i contenuti: si poteva confrontare pagina per pagina senza dipendere dall'hosting che si stava lasciando.

## Tre rami, tre macchine

```mermaid
flowchart TD
    S["Rami di sviluppo per tema"] --> T["Staging, solo LAN"]
    T -->|"una sola pull request"| M["Ramo di produzione"]
    M --> I["Immagine costruita in produzione"]
    I --> N["Next.js e Payload CMS"]
    C["Caddy"] --> N
    N --> D["PostgreSQL, solo interfaccia locale"]
    N --> G["Microsoft Graph, posta dei moduli"]
    N --> B["Salvataggio notturno"]
```

Lo staging è una vetrina raggiungibile solo dalla rete locale; la produzione sta su un server cloud, con Caddy davanti. L'immagine si costruisce direttamente sulla macchina di produzione. Ho aperto e unito le pull request di rilascio, compresa quella della messa in produzione. Dopo il lancio ho fissato una regola: ogni correzione si sviluppa e si prova su staging e va in produzione con una sola pull request. Il ramo di produzione racconta così che cosa è uscito e quando, senza commit intermedi da interpretare.

## Quello che Docker fa al firewall

Docker scrive da sé le regole di rete per le porte che pubblica, e quelle regole vengono valutate prima del firewall di sistema. Una porta che il firewall dichiara chiusa può quindi rispondere. L'ho misurato invece di fidarmi della configurazione, e ho legato il database alla sola interfaccia locale, con la stessa verifica prima e dopo.

L'immagine si costruisce anche fuori dalla macchina di sviluppo, gira con un utente non privilegiato e non contiene file di ambiente. Ho portato anche aggiornamenti di sicurezza dello stack: Next.js, React, sharp e Node.

## Posta, dati e salvataggi

La posta dei moduli passa da Microsoft Graph, autenticata con un certificato e con un permesso limitato a una sola casella. Il permesso predefinito a livello di applicazione varrebbe per tutte le caselle dell'organizzazione, troppo per un modulo di contatto. Oggi la misura del traffico non riconosce il visitatore fra una visita e l'altra. I dati raccolti si conservano dodici mesi, quelli della newsletter fino alla disiscrizione, e il salvataggio notturno gira in un contenitore dedicato verso lo storage di rete.

## La traduzione, in sviluppo

Sto costruendo lo strumento che esporta i testi del sito in XLIFF, il formato di scambio dei programmi di traduzione, e li reimporta. Lo stato di traduzione resta nel CMS. La parte delicata sono i testi fissi del codice, che contengono segnaposto: se una traduzione ne altera uno la pagina si rompe, e lo strumento li protegge.

## Metodo e stato a dicembre 2026

Il repository ha memoria versionata, registro delle decisioni e prove automatiche con Vitest e Playwright su un database di prova separato. Gli agenti di IA lavorano sotto regole scritte, con commit e push sempre manuali. Le decisioni di infrastruttura stanno nel progetto di rete che conduco.

Il nuovo sito è in produzione dal 16/11/2026, con altri rilasci fino a dicembre. È servito in italiano; le altre lingue e lo strumento di traduzione arriveranno dopo.
