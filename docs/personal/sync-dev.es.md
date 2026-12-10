# sync-dev

Copia de seguridad de proyectos de desarrollo en Windows solo con herramientas nativas.

- **Repositorio**: [alesop95/sync-dev](https://github.com/alesop95/sync-dev)
- **Tecnologías**: PowerShell, robocopy, Programador de tareas de Windows
- **Periodo**: 06/2026 - en curso

Copia de seguridad local de los proyectos de desarrollo en Windows 11 solo con herramientas nativas, es decir robocopy, el Programador de tareas y PowerShell, sin software de terceros ni servicios en la nube. A las horas previstas una ventana pide confirmación, y la copia solo empieza si el disco de destino es exactamente el esperado, por modelo y opcionalmente por número de serie, si el origen está presente, si el volumen está sano antes y después de la copia y si hay espacio para la nueva instantánea. Cada ejecución crea una instantánea fechada, y una retención por ventana de días conserva solo la última copia completa.

La parte más cuidada es la gestión de fallos: un límite de tiempo en las consultas a los discos, porque cualquier dispositivo averiado puede bloquear Windows; una segunda pasada antes de descartar una copia con archivos que faltan; una limpieza verificada, que registra los borrados hasta que se confirman; y un código de salida distinto para cada causa de bloqueo. Los valores de la máquina, como el número de serie del disco, están en una configuración local no versionada.
