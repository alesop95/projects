# Compilazione assistita dei questionari di sicurezza e privacy e base documentale aziendale

**Settore**: PMI di servizi alle imprese

**Periodo**: 08/2026 - in corso

**Ruolo**: IT Manager, ideatore e sviluppatore unico

**Tecnologie**: Python, openpyxl, python-docx, pypdf, pytest, TF-IDF in Python puro, modello di embedding bge-m3 e modello linguistico locale su GPU, JSON e JSONL, PowerShell e Bash

## Contesto

Nella qualifica fornitori i clienti inviano questionari di sicurezza e privacy e documenti contrattuali da compilare: questionari in Excel, checklist in Word sul trattamento dei dati per conto del cliente, nomine, moduli per la notifica delle violazioni. Le domande si ripetono da un cliente all'altro con formulazioni diverse, e ogni risposta va data in modo coerente con quelle già fornite e con la postura di sicurezza reale dell'azienda.

## Cosa è stato fatto

Una pipeline in Python che riconosce da sola la struttura del documento ricevuto, Excel o Word, cerca le risposte in una base di conoscenza di coppie domanda-risposta e produce una bozza compilata che conserva formattazione, stili e celle del file originale; le risposte validate tornano poi nella base di conoscenza. Il motore di corrispondenza fra domande è scritto in Python puro, e le dipendenze di esecuzione sono ridotte alle tre librerie per leggere e scrivere i formati d'ufficio. Nel ramo Word la risposta si associa alla posizione nella tabella e non al numero visibile della domanda, perché dopo un salto di numerazione le risposte scivolerebbero tutte di un posto senza alcun errore visibile.

Da novembre il progetto è diventato un impianto documentale più ampio del compilatore. Ho aggiunto un corpus dei documenti tecnici e organizzativi dell'azienda, circa 5.600 documenti al 19 novembre 2026, letto in locale con un modello su GPU (lettura ancora in corso al 20 novembre) e indicizzato con una ricerca semantica: accanto a ogni risposta il revisore trova le prove tratte dal corpus, con la citazione che si deve ritrovare alla lettera nel documento da cui proviene, perché un'affermazione dichiarata a un cliente deve risalire a ciò che la sostiene. Il corpus passa prima da un filtro di riservatezza che oscura i dati sensibili. Ho aggiunto un generatore che porta un contenuto a un documento impaginato con lo stile aziendale, esportabile in Word e in PDF.

Codice e dati sono separati per costruzione: il repository contiene solo l'impianto, mentre la base di conoscenza e i documenti dei clienti stanno fuori, in una radice dichiarata nella configurazione locale, e controlli automatici verificano che nessun contenuto di un cliente e nessun dato del perimetro aziendale entri nei file versionati. Le prove girano su documenti inventati.

## Risultato

La compilazione di un questionario parte da una bozza coerente con le risposte già date e corredata di prove, invece che da un foglio vuoto. Il ramo Excel è in uso. Una checklist Word reale è stata trattata con la struttura riconosciuta e 29 risposte consegnate; la revisione umana completa di quel risultato è la verifica ancora da fare prima di considerare chiuso il ramo Word. Il progetto è mio dall'ideazione.
