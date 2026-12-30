# fiscal-toolkit

Dal lordo al netto di un dipendente in Italia, con ogni voce legata alla sua norma.

- **Repository**: [alesop95/fiscal-toolkit](https://github.com/alesop95/fiscal-toolkit)
- **Tecnologie**: Node.js, TypeScript, SQLite (node:sqlite), Vitest
- **Periodo**: 07/2026 - in corso

Strumento personale per capire dove va lo stipendio lordo di un dipendente in Italia. Riceve una retribuzione annua e restituisce il netto voce per voce: contributi, IRPEF, detrazioni, cuneo fiscale, addizionali, ciascuna con il parametro usato e la norma da cui viene. Copre gli anni d'imposta 2025 e 2026. L'ho scritto da solo, in TypeScript. Non è consulenza fiscale.

## Le regole sono dati, il motore è aritmetica

Nel codice di calcolo non c'è nemmeno un'aliquota. Stanno in un file per anno, a blocchi, e ogni blocco cita l'atto che fissa i valori in vigore. Fanno eccezione gli oneri del datore di lavoro, che dipendono da settore e dimensione dell'azienda e li fornisce chi chiama. Questo è il tetto di deducibilità dei fondi pensione per il 2026, in centesimi, senza la nota che lo accompagna:

```ts
tettoDeducibilita: {
  valore: 530_000,
  fonte: {
    urn: 'urn:nir:stato:legge:2025-12-30;199',
    articolo: 'art. 1 co. 201 lett. a) n. 1',
  },
},
```

```mermaid
flowchart TD
  N["Parametri 2025 e<br/>2026, con fonte"] --> E["Motori puri: INPS, IRPEF,<br/>detrazioni, cuneo, addizionali"]
  E --> O["Orchestratore<br/>lordo-netto"]
  O --> R["Prospetto e curva<br/>del prelievo"]
  R --> C["Riga di comando"]
  R --> U["Pagina locale"]
  N --> S["Motori a parte: fringe<br/>benefit, premio di risultato"]
  L["Indice delle leggi<br/>di legal-consultant"] --> V["verify-params,<br/>manutenzione"]
  N --> V
  I["Lettura dei documenti<br/>fiscali (prevista)"] -.-> O
```

I motori sono funzioni pure: ricevono redditi e parametri, non leggono file né l'orologio. Gli importi sono interi in centesimi con un tipo proprio, così il compilatore rifiuta di sommare euro e centesimi. La pagina locale usa il solo modulo HTTP di Node, ascolta su `127.0.0.1` e non chiama niente all'esterno.

## Il testo di legge può essere vecchio

I parametri si confrontano con legal-consultant, un altro mio progetto, che indicizza la legislazione italiana in SQLite. L'indice ha ingannato due volte, sulla stessa aliquota.

A luglio l'articolo 11 del TUIR riportava ancora il 33% per il secondo scaglione IRPEF, mentre la legge di bilancio 2025 fissava il 35. Da lì la regola: la fonte di un valore è l'atto che lo ha modificato per ultimo, e il testo consolidato da solo non basta. Poi la legge di bilancio 2026 ha riportato quell'aliquota al 33%, e il file del 2026 sosteneva che nulla fosse cambiato, perché l'indice non conteneva la modifica. L'errore è rimasto fino al 15 dicembre 2026. Un archivio in cui una legge manca non prova che la legge non esista. Oggi quel valore è corretto, con una nota che dichiara la verifica fatta su fonti secondarie.

`verify-params` cerca le cifre di tre blocchi nel testo dell'atto citato: scaglioni, prima fascia della detrazione, tetto dei fondi pensione. Se l'atto manca, lo segnala. Gli altri blocchi si riscontrano a mano, e i valori che l'INPS fissa per circolare in quell'indice non ci sono proprio.

L'indice si legge da Node perché il motore è in TypeScript, scelto al posto di Python in vista di un'interfaccia che riusasse gli stessi moduli. La libreria prevista, `better-sqlite3`, qui non si installava senza un compilatore C++; `node:sqlite` è già nel runtime e basta, al prezzo di un avviso perché è sperimentale. Le formule sono riscritte da zero: il riferimento aperto più aggiornato è sotto GPL-3.0, e copiarne il codice avrebbe vincolato la licenza.

## Due numeri diversi nella stessa schermata

A 18.000 euro di lordo la barra della pagina dichiarava 15.240,30 euro di netto e la voce sotto 16.024,90. La differenza era la somma esentasse del cuneo: la barra ricostruiva il netto per conto suo e la dimenticava. Da allora le viste non fanno conti. Ogni grandezza nasce nel prospetto, e una prova controlla che i segmenti sommino al lordo fino al centesimo.

La curva del prelievo, che ripete il calcolo su una scala di retribuzioni, ha trovato il secondo difetto. Fra 22.000 e 23.000 euro la pressione fiscale sembrava scendere dal 19,90 al 16,44%, perché l'indicatore contava i soli prelievi e la somma esentasse gli restava invisibile. Ora misura il divario fra lordo e netto.

Altri gradini sono nella norma, e la curva esiste per mostrarli. Con i parametri 2026, passando da 16.000 a 17.000 euro lordi il netto cresce di 1.756 euro, soprattutto perché oltre i 15.000 euro di imponibile la detrazione da lavoro riparte più alta. Il salto è fedele ai parametri, ma va ancora riscontrato sul testo di legge. Più su accade l'opposto: fra 32.000 e 40.000 euro di imponibile un euro versato al fondo pensione ne fa risparmiare circa 57 centesimi, contro un'aliquota del 33%, perché rallenta anche il calo di cuneo e detrazioni.

## Che cosa è approssimato e che cosa manca

Le prove sono 141 in 22 file, tutte superate il 29 dicembre 2026; girano sulla mia macchina, senza integrazione continua. Gli attesi sono in centesimi, il caso completo di conguaglio è inventato e calcolato a mano, e una prova cerca codici fiscali nei dati di esempio.

Fringe benefit, premio di risultato, incrementi contrattuali, previdenza complementare e costo per il datore di lavoro si calcolano solo da codice: riga di comando e pagina non li mostrano ancora. Per fringe e premio il motore usa un'aliquota marginale unica, che sottostima il costo quando la somma fa passare uno scaglione. Le addizionali coprono una sola regione e un solo comune. L'aliquota contributiva è quella di base, senza le quote per gli ammortizzatori sociali, quindi il netto esce un po' più alto del vero.

Il 2024 non è modellato: quell'anno il cuneo era un esonero contributivo, e forzarlo nello schema attuale avrebbe dato un risultato finto. La lettura di Certificazione Unica e cedolini e il confronto con la partita IVA sono previsti e non iniziati. In `moduli/paypal` c'è un modulo Python indipendente, confluito a dicembre da un altro progetto, che scarica le transazioni PayPal e le scrive in Excel o Google Sheets saltando i duplicati.
