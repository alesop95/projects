# windows-status

Impianto astratto e riproducibile per allestire un Windows 11 alleggerito e protetto su una macchina vergine: fotografia dello stato, debloat con strumenti appuntati e verificati, baseline di sicurezza, monitoraggio.

- **Repository**: [alesop95/windows-status](https://github.com/alesop95/windows-status)
- **Tecnologie**: PowerShell 5.1, Python, winget, Veeam Agent, Prometheus, Grafana
- **Periodo**: 06/2026 - in corso

Impianto astratto per portare una macchina Windows 11 vergine a uno stato alleggerito, protetto e osservato, e per ricostruirla quando serve. Un unico menu (`Avvia.ps1`) guida la sequenza su un PC nuovo: immagine della macchina intatta, scelta del profilo, download e verifica degli strumenti, debloat in due tempi con riavvii, controllo dei residui; circa un'ora e mezza, metà attesa. Gli script sono generici e versionati, mentre i dati di ogni macchina (fotografie dello stato, profilo delle scelte, eccezioni al baseline) restano fuori dal repository.

Il debloat usa due strumenti open source (RemoveWindowsAI per Copilot, Recall e i pacchetti di IA, Win11Debloat per app preinstallate, telemetria e contenuti suggeriti), appuntati a un commit e verificati con SHA-256 prima di eseguirli, con punto di ripristino prima di ogni passo, conferma esplicita e nessun riavvio automatico; su una macchina aziendale la catena si ferma da sola. Un baseline di 15 controlli (RDP, SMB, logging di PowerShell, LSA, ASR, Secure Boot, BitLocker e altri) produce un report di sola lettura e si applica una categoria alla volta, con rollback. Lo stato si rigenera con script di sola lettura e due fotografie si confrontano per vedere che cosa è cambiato; il monitoraggio usa windows_exporter, Prometheus e Grafana, e il ripristino ha due gambe: l'immagine completa del sistema e il repository, che ricostruisce software e configurazioni senza immagine. Stato: 166 commit da giugno a dicembre 2026, in uso.
