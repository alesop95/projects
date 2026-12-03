# sync-dev

Just a simple repo for syncing development personal projects among different SSDs

- **Repository**: [alesop95/sync-dev](https://github.com/alesop95/sync-dev)
- **Tecnologie**: PowerShell, robocopy, Utilità di pianificazione di Windows
- **Periodo**: 06/2026 - in corso

Backup locale dei progetti di sviluppo su Windows 11 con soli strumenti nativi, cioè robocopy, Utilità di pianificazione e PowerShell, senza software di terze parti né servizi cloud. Agli orari previsti un pop-up chiede conferma, e la copia parte solo se il disco di destinazione è proprio quello atteso, per modello e, facoltativamente, numero di serie, se la sorgente è presente, se il volume risulta sano prima e dopo la copia e se c'è spazio per il nuovo snapshot. Ogni esecuzione crea uno snapshot datato e una retention a finestra di giorni tiene solo l'ultima copia completa.

La parte più curata è la gestione dei guasti: un tetto di tempo sulle interrogazioni dei dischi, perché un dispositivo guasto qualunque può bloccare Windows; una seconda passata prima di scartare una copia con file mancanti; la pulizia verificata, che registra le cancellazioni finché non sono confermate; codici di uscita distinti per ogni causa di blocco. I valori della macchina, come il numero di serie del disco, stanno in una configurazione locale non versionata.
