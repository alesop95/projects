# template-claude-developing

Sistema di memoria, documentazione e versionamento per progetti con Claude Code e Codex.

- **Repository**: [alesop95/template-claude-developing](https://github.com/alesop95/template-claude-developing)
- **Tecnologie**: Claude Code, Codex, Markdown, Python, PowerShell, shell POSIX
- **Periodo**: 06/2026 - in corso

Un agente come Claude Code o Codex dimentica tutto quando la sessione si chiude. Questo template mette nel repository del progetto ciò che serve a ripartire: lo stato, le decisioni, le schede tecniche e le regole di lavoro. Lo installano nella cartella `.claude` due prompt: uno per i progetti nuovi, l'altro per quelli che hanno già codice e storia git. È un progetto individuale, nato a giugno 2026 e usato da una quarantina di repository, miei e di lavoro, compresa gran parte di quelli descritti in questo sito.

## Una scheda sa quando è invecchiata

La documentazione scritta da un agente è abbondante e nessuno la rilegge. Per questo ogni scheda tecnica porta in testa due dati: il commit a cui è stata verificata e i percorsi del codice che descrive. `verifica-schede.py` confronta con git soltanto quei percorsi e dice quali schede sono superate; la skill `sync-context` propone poi la modifica della sola sezione interessata. Rigenerare tutto da capo sarebbe stato più semplice, ma avrebbe cancellato le correzioni fatte a mano e prodotto diff che nessuno legge.

Il confronto ha cinque punti ciechi, elencati nella skill stessa. Il più insidioso è una scheda già sbagliata quando è stata ancorata: nessuna modifica successiva la farà emergere. Va riletta contro il codice.

```mermaid
flowchart TD
  T["Template e la<br/>sua storia git"] --> A["allinea-dal-template.py"]
  A --> V{"Il merge perde o raddoppia righe?"}
  V -->|"no"| P[".claude del progetto"]
  V -->|"sì, con righe proprie"| M["Conflitto, si<br/>decide a mano"]
  M --> P
  P --> CC["Claude Code"]
  P --> K["codex-parita.py"]
  K --> CX["Codex"]
  P --> S["Schede ancorate<br/>a un commit"]
  G["Codice del progetto"] --> W["verifica-schede.py"]
  S --> W
  P --> L["Registro delle lezioni"]
  L -->|"doppio filtro"| T
```

## Aggiornare trenta copie senza calpestarle

I progetti ricevono file e non una dipendenza, così restano leggibili e funzionano anche se il template sparisce. C'è un prezzo: ogni copia può essere stata ritoccata sul posto. `allinea-dal-template.py` cerca l'impronta del file locale nella storia git del template: se la trova, quella copia è una vecchia versione intatta e si aggiorna. Se non la trova, qualcuno l'ha modificata e serve un merge a tre vie, la cui base va indovinata.

A settembre 2026 una passata su trentacinque progetti ha raddoppiato un paragrafo in due di essi e perso una correzione in un terzo, tutti dichiarati merge puliti. La base scelta era la versione più somigliante, e sbagliava in due direzioni: troppo recente nascondeva una correzione, troppo vecchia ne aggiungeva una già presente. In quei file nessun'altra versione storica dava un risultato giusto, e l'antenato vero non si può osservare. Ora lo strumento conta le righe che il risultato perde e quelle che duplica e prova le altre basi. Se nessuna passa, prende la versione nuova quando la copia non ha righe proprie e altrimenti dichiara il conflitto. Rimisurati i trentacinque progetti, 49 file in nove di essi hanno cambiato classificazione.

## Una regola senza controllo è una speranza

È il titolo di una sezione dello standard, nata quando in una settimana tre problemi diversi avevano portato alla stessa conclusione. Uno era una regola sulla documentazione scritta, ribadita e richiamata ancora, senza effetto. Quando violare una regola costa caro e non fa rumore, qui la regola ha uno strumento che la verifica alla chiusura del lavoro. Anche i controlli si provano reintroducendo il difetto: così è venuto fuori che due dei cinque controlli prima del commit uscivano sempre con codice zero, anche mentre elencavano i file da correggere.

Commit e push li conferma sempre una persona. Lancia `chiudi`, legge l'elenco dei file e il messaggio, risponde.

## Quanto costa ogni istruzione

Le regole caricate a ogni avvio occupano contesto prima che si scriva una parola, e più sono, meno ciascuna viene seguita. Il template ha quindi un tetto di 100.000 caratteri per progetto e di 15.000 per regola; al 29 dicembre 2026 ne usa 81.372. Quando in ottobre era arrivato a 95.226, la soluzione è stata separare la prescrizione dal caso che l'aveva prodotta: la prima si carica sempre, il secondo sta in un file che si apre solo per discutere la regola. Le norme che valgono in certe situazioni sono diventate skill, 22 in tutto, che l'agente apre quando la situazione si presenta. Le capacità facoltative, dall'anonimizzazione alla trascrizione audio, stanno in un catalogo di 113 voci e si attivano per progetto.

## Limiti

Claude Code e Codex leggono la stessa fonte e una matrice di 29 funzionalità dichiara il meccanismo e la prova per ciascuno. Due differenze restano: Codex esegue un hook nuovo solo dopo l'approvazione di una persona, e la sua modalità non interattiva non fa scattare la pulizia di fine sessione.

Le prove girano su GitHub Actions, su Ubuntu e su Windows, a ogni push. Prima di dicembre la parte Linux si lanciava a mano, e le prime quattro corse automatiche sono fallite. Manca invece una misura dello stesso lavoro svolto con e senza il sistema: che convenga lo dico per esperienza d'uso, su progetti miei. E ciò che è cresciuto più in fretta è il template stesso, il cui README supera ormai i 130.000 caratteri.
