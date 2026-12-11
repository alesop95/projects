# windows-status

Configuración abstracta y reproducible que deja un Windows 11 recién instalado aligerado y protegido: fotografía del estado, debloat con herramientas fijadas y verificadas, línea base de seguridad y monitorización.

- **Repositorio**: [alesop95/windows-status](https://github.com/alesop95/windows-status)
- **Tecnologías**: PowerShell 5.1, Python, winget, Veeam Agent, Prometheus, Grafana
- **Periodo**: 06/2026 - en curso

Un sistema abstracto que lleva una máquina Windows 11 recién instalada a un estado aligerado, protegido y observado, y la reconstruye cuando hace falta. Un único menú (`Avvia.ps1`) guía la secuencia en un PC nuevo: imagen de la máquina intacta, elección del perfil, descarga y verificación de las herramientas, debloat en dos fases con reinicios, control de restos; alrededor de hora y media, la mitad de espera. Los scripts son genéricos y versionados, mientras que los datos de cada máquina (fotografías del estado, perfil de elecciones, excepciones a la línea base) quedan fuera del repositorio.

El debloat usa dos herramientas de código abierto (RemoveWindowsAI para Copilot, Recall y los paquetes de IA, Win11Debloat para aplicaciones preinstaladas, telemetría y contenidos sugeridos), fijadas a un commit y verificadas con SHA-256 antes de ejecutarlas, con punto de restauración antes de cada paso, confirmación explícita y ningún reinicio automático; en una máquina de empresa la cadena se detiene sola. Una línea base de 15 controles (RDP, SMB, registro de PowerShell, LSA, ASR, Secure Boot, BitLocker y otros) produce un informe de solo lectura y se aplica una categoría cada vez, con vuelta atrás. El estado se regenera con scripts de solo lectura y dos fotografías se comparan para ver qué ha cambiado; la monitorización usa windows_exporter, Prometheus y Grafana, y la recuperación tiene dos patas: la imagen completa del sistema y el repositorio, que reconstruye software y configuraciones sin imagen. Estado: 166 commits de junio a diciembre de 2026, en uso.
