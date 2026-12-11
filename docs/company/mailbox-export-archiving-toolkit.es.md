# Toolkit de exportación y archivado de buzones de correo

**Sector**: pyme de servicios a empresas

**Periodo**: 06/2026, concluido

**Rol**: IT Manager, administrador de sistemas

**Tecnologías**: PowerShell 5.1 y 7, Exchange Online PowerShell, Microsoft Graph (verificación de licencia de solo lectura), Outlook clásico (automatización COM), archivos PST, SHA-256, rutas de red UNC

## Contexto

Dos buzones compartidos tenían el archivo en línea lleno. Antes de liberar espacio hacía falta una copia estática y verificada de todo el contenido, buzón principal y archivo, en un almacenamiento de red.

## Qué se hizo

Verifiqué el estado de los buzones en solo lectura y elegí el método. El previsto era la exportación del lado del servidor mediante eDiscovery, pero el método del lado del servidor no era practicable con la licencia disponible, así que exporté desde el cliente: lo confirmó una verificación de licencia de solo lectura. Hice la exportación desde Outlook clásico, dividiendo por intervalos de fechas las carpetas más grandes, porque los flujos largos desde el archivo en línea se interrumpían, y gestionando los errores de la automatización COM y los archivos temporales. La completitud la comprobé contando los elementos de cada archivo exportado carpeta por carpeta y comparándolos con los recuentos del servidor, sin contar los elementos no exportables, ya que el tamaño de un archivo que ha dejado de crecer no prueba que la exportación haya terminado. Los archivos se copiaron al almacenamiento de red con verificación SHA-256.

Los scripts de PowerShell son idempotentes, paramétricos y separados por responsabilidad, y solo leen y exportan: ninguno borra ni vacía buzones. El borrado es una fase aparte, descrita en una guía separada que debe autorizarse. Más adelante documenté el cumplimiento del RGPD de la operación y convertí el procedimiento en una skill reutilizable, con su verificación de cumplimiento.

## Resultado

El contenido de los dos buzones está archivado en red con recuentos coincidentes por carpeta y sumas de verificación comprobadas, y el runbook y los scripts son reutilizables en otros buzones. El vaciado es una fase aparte, manual.
