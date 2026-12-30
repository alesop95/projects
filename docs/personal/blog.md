# blog

Blog personale su Next.js, esportato statico e pubblicato su GitHub Pages.

- **Repository**: [alesop95/blog](https://github.com/alesop95/blog)
- **Tecnologie**: Next.js 16, React 19, Tailwind 4, MDX
- **Periodo**: 05/2026 - in corso

Il mio blog su ingegneria, musica e officina, con gli articoli in inglese e in italiano: [alesop95.github.io/blog](https://alesop95.github.io/blog). Il sito è fatto di soli file statici, quindi dietro non ci sono server, database o pannelli di amministrazione. Un articolo è un file MDX nel repository e per pubblicarlo basta un push.

## Dal file alla pagina

```mermaid
flowchart TD
  M["Articoli MDX, inglese e italiano"] --> Z["Controllo Zod dell'intestazione"]
  M --> O["Immagini di anteprima: Satori, sharp"]
  T["Testi dell'interfaccia: en, it, es"] --> N["next build, export statico"]
  Z --> N
  O --> N
  N --> U["Cartella out"]
  U --> P["Indice di ricerca Pagefind"]
  U -- "GitHub Actions" --> G["GitHub Pages, sotto /blog"]
  P --> G
  G --> B["Browser: pagine, ricerca, audio"]
```

Ogni articolo comincia con un'intestazione YAML che uno schema Zod controlla durante la compilazione. Una descrizione oltre i 280 caratteri, o il voto di una recensione che non cade sul mezzo punto, ferma la build prima che l'errore arrivi online. Le due versioni di un articolo hanno nomi di file e indirizzi diversi, e si ritrovano perché portano lo stesso `articleId`.

Formule e codice colorato diventano HTML durante la build, con KaTeX e Shiki, e nel browser non serve altro JavaScript per vederli. Per i circuiti disegnati in LaTeX ho scartato TikZJax, che avrebbe aggiunto diversi megabyte a ogni pagina che lo usa: li compilo a parte e nel repository entra l'SVG. La ricerca lavora nel browser su un indice già pronto, di cui scarica solo i frammenti che servono.

## Perché Next.js per un sito statico

L'alternativa era Astro, ottimo per un sito di soli testi. Ho scelto Next.js 16 con React 19 perché volevo componenti che suonano dentro gli articoli: un circolo delle quinte in cui ogni tasto fa sentire l'accordo, spartiti riproducibili con abcjs, un equalizzatore su rumore rosa la cui curva è calcolata dallo stesso filtro che si ascolta.

Il primo piano prevedeva Vercel. Lo stesso giorno sono passato a GitHub Pages, che è gratuito, dopo aver visto che nessuna funzione richiedeva un server. Il conto si paga in build: le anteprime per i social sono PNG preparati prima, le foto vanno ridimensionate in anticipo e la lingua iniziale la sceglie uno script nella pagina. Nel novembre 2026 avevo deciso di migrare a Cloudflare Pages per poter impostare gli header HTTP, e ho cambiato idea nella stessa sessione. Avrei dovuto cambiare indirizzo o pagare un dominio, per un sito senza accessi né dati degli utenti.

## Tre lingue senza un server

Gli indirizzi sono tradotti: `/en/posts/` in inglese, `/it/articoli/` in italiano. La libreria next-intl lo fa con un middleware, cioè codice eseguito a ogni richiesta, che in un export statico non esiste. I collegamenti italiani puntavano a `/it/articoli/` mentre i file finivano in `/it/posts/`, e ogni articolo italiano dava 404. Non me ne ero accorto perché erano ancora tutti bozze; il primo pubblicato ha scoperto il problema. Ora il segmento tradotto è un parametro della rotta e l'indirizzo si compone in un solo punto del codice.

Lo spagnolo, aggiunto il 9 dicembre 2026, copre l'interfaccia, l'archivio e sedici pagine di tema collegate dal mio CV spagnolo. Gli articoli restano nelle altre due lingue, e le pagine spagnole lo dicono ed elencano quelli inglesi. Una pagina di tema esiste anche senza articoli, perché contiene la descrizione dell'interesse che nel CV occupa una riga: per ora quattordici su sedici sono in questa condizione.

È rimasto a lungo un difetto meno visibile. Tutte le pagine si dichiaravano in inglese, perché l'elemento `html` stava in un layout comune che non conosceva la lingua, e Pagefind trattava l'italiano con le regole dell'inglese. La correzione usa due layout radice, uno per la pagina che sceglie la lingua e uno per tutto il resto. Tolto quello comune, la pagina 404 esportata perdeva a sua volta la lingua, e ha richiesto un documento a parte. È lavoro del 29 dicembre 2026, provato in locale e non ancora pubblicato.

## Come si controlla

Quindici test Vitest coprono lo schema e la lettura degli articoli. Playwright apre diciassette pagine, due anche in tema scuro, e con axe-core non ammette nessuna violazione di accessibilità. La prima corsa ne aveva trovate tre vere, fra cui la home senza un titolo principale; quella del 9 dicembre aveva nove prove rosse su diciannove per grigi troppo chiari, tornate verdi il 29. Il confronto delle schermate gira solo sul mio Windows, perché le immagini di riferimento cambiano da un sistema all'altro.

Queste prove, insieme alle soglie di Lighthouse, partono sulle pull request e sui rami di lavoro. Un push diretto su `main` pubblica dopo il solo controllo dei tipi e del lint: è comodo per correggere un refuso e lascia passare ciò che i test avrebbero fermato.

## Stato

Online ci sono sei articoli per lingua, l'ultimo del 5 giugno 2026, e tre di questi servono soprattutto a presentare o a provare il sito. Da allora ho lavorato più sul codice che sui testi. Commenti con Giscus e newsletter con Buttondown sono scritti ma spenti, in attesa di un account da collegare, e la biografia nella home spagnola è ancora in inglese.
