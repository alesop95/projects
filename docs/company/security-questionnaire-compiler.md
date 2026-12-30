# Compilazione assistita dei questionari di sicurezza e privacy e base documentale aziendale

**Settore**: PMI di servizi alle imprese

**Periodo**: 08/2026 - in corso

**Ruolo**: Head of IT, ideatore e sviluppatore unico

**Tecnologie**: Python, openpyxl, python-docx, pypdf, pytest, TF-IDF in Python puro, modello di embedding bge-m3 e modello linguistico locale su GPU, JSON e JSONL, PowerShell e Bash

## Le stesse domande, scritte ogni volta in modo diverso

Nella qualifica fornitori arrivano questionari in Excel, checklist in Word sul trattamento dei dati, nomine, moduli per la notifica delle violazioni. Le domande si somigliano da un documento all'altro ma la formulazione cambia, e due risposte diverse alla stessa domanda sono peggio di una risposta lenta. Ogni risposta deve essere coerente con quelle già date e con quello che l'azienda fa davvero.

## Dal documento ricevuto alla bozza

```mermaid
flowchart TD
    A["Documento ricevuto, Excel o Word"] --> B["Riconoscimento della struttura"]
    B --> C["Ricerca nella base di risposte"]
    K["Coppie domanda-risposta"] --> C
    C --> D["Bozza nel file originale"]
    P["Corpus dei documenti aziendali"] --> Q["Filtro di riservatezza"]
    Q --> R["Lettura locale e indice semantico"]
    R --> S["Prove con citazione alla lettera"]
    D --> V["Revisione umana"]
    S --> V
    V --> K
```

La pipeline riconosce da sola la struttura del file, cerca le risposte in una base di coppie domanda-risposta e scrive una bozza dentro il documento originale, di cui restano formattazione, stili e celle. Le risposte validate da chi rivede tornano nella base, che cresce solo con testo approvato.

La corrispondenza fra domande è un TF-IDF scritto in Python puro: pesa di più le parole rare, quindi «subresponsabile» conta e «azienda» quasi niente. A differenza di un modello linguistico, a parità di domanda dà sempre lo stesso risultato, e quando propone una risposta sbagliata si vede quali parole l'hanno portato lì. Le dipendenze di esecuzione sono tre, le librerie che leggono e scrivono i formati d'ufficio.

## Il numero della domanda non è un indirizzo

Nelle checklist Word le domande sono numerate, e il numero sembra la chiave naturale a cui agganciare la risposta. Se però la numerazione fa un salto, da 11 a 13, tutte le risposte successive scivolano di un posto. Il documento resta ordinato e plausibile, nessun errore compare, e ogni risposta sta sotto la domanda sbagliata. Per questo la risposta si associa alla posizione nella tabella, e il numero visibile non lo guarda nessuno.

## Le prove accanto alle risposte

Da novembre il progetto è diventato un impianto documentale più ampio. Un'affermazione dichiarata a un cliente deve risalire a ciò che la sostiene, quindi ho aggiunto un corpus dei documenti tecnici e organizzativi, circa 5.600 al 19 novembre 2026. Un filtro di riservatezza oscura prima i dati sensibili, poi il corpus viene letto da un modello linguistico in locale, su GPU, e indicizzato per significato con bge-m3.

Accanto a ogni risposta il revisore trova le prove tratte dal corpus. Ciascuna porta una citazione, che si deve ritrovare alla lettera nel documento di provenienza. È un controllo che un programma sa fare con un confronto di stringhe, e intercetta il difetto tipico di un modello linguistico, la citazione verosimile che nessuno ha mai scritto. I due motori restano così al loro posto: quello lessicale propone le risposte già approvate, quello semantico trova i documenti, e la decisione è di chi rivede.

Un generatore, infine, porta un contenuto in un documento impaginato con lo stile aziendale, esportabile in Word e in PDF.

## Codice da una parte, dati dall'altra

Il repository contiene soltanto l'impianto. La base di conoscenza e i documenti ricevuti stanno fuori, in una radice dichiarata nella configurazione locale, e controlli automatici verificano che nessun contenuto altrui e nessun dato aziendale entri nei file versionati. Ne discende che le prove in pytest girano su documenti inventati. Costa un po' di lavoro costruirli, ma un caso difficile, come il salto di numerazione, si scrive apposta invece di aspettare che capiti.

## Stato

Il ramo Excel è in uso. Il ramo Word è stato provato su una checklist reale, e lo considererò chiuso quando la revisione umana di quel risultato sarà completa. Quello che lo strumento consegna è una bozza, e il passo successivo è la revisione di una persona.
