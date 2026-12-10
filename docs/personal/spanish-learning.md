# spanish-learning

Tutoraggio di spagnolo costruito su Claude Code e su una knowledge base locale.

- **Repository**: [alesop95/spanish-learning](https://github.com/alesop95/spanish-learning)
- **Tecnologie**: Claude Code, Anki, base di conoscenza locale
- **Periodo**: 07/2026, fermo

Un sistema agentico di tutoraggio di spagnolo costruito sopra Claude Code, senza un'applicazione propria. Il lavoro è diviso in tre livelli disaccoppiati: una knowledge base locale assemblata da uno script di ingestion a costo LLM zero, che percorre una libreria personale di libri e documenti (PDF, DOCX, PPTX, XLSX, HTML, con OCR per i volumi scansionati) e produce una cache Markdown con un indice per documento; un motore di ripetizione dilazionata pensato per funzionare attraverso il bridge `ankimcp/anki-mcp-server` verso un'installazione locale di Anki; e tre subagent Claude, tutor, kb-retriever ed examiner, collegati a comandi slash che costruiscono una roadmap pedagogica, erogano lezioni fondate solo su materiale sorgente citato e chiudono ogni sessione con una verifica ad active recall prima di segnare un modulo come completato.

La knowledge base è costruita e la prima lezione, su saluti e presentazioni, è stata erogata e consolidata in due passaggi con la verifica finale dell'examiner. La seconda lezione, sui falsi amici italiano-spagnolo, è preparata ma non erogata, e il collegamento live ad Anki non è ancora attivo.
