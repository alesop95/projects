# Toolkit de monitorización de buzones de correo corporativos

**Sector**: pyme de servicios a empresas

**Periodo**: 05/2026 - en curso

**Rol**: IT Manager, administrador de sistemas

**Tecnologías**: PowerShell 5.1, Microsoft Graph, Exchange Online PowerShell, aplicación registrada con autenticación por certificado, Python, openpyxl, SQLite, Programador de tareas de Windows, SMTP

## Contexto

Los buzones de la empresa se llenaban sin previo aviso, y un buzón principal lleno deja de recibir correo. No existía un histórico de ocupación con el que valorar el crecimiento de cada buzón.

## Qué se hizo

Soy el único autor y operador del toolkit. Un script de PowerShell, ejecutado cada mañana por una tarea programada, lee todos los buzones mediante Microsoft Graph y Exchange Online, recoge 22 métricas de cada uno (ocupación y cuota del buzón principal y del archivo, crecimiento en los últimos 30 días, inactividad, reenvíos automáticos, retenciones legales) y las guarda en una base de datos SQLite que conserva el histórico sin caducidad. El mismo script evalúa los umbrales y envía los avisos. La autenticación usa una aplicación registrada con certificado, así que la ejecución no requiere inicios de sesión interactivos. El buzón principal y el archivo en línea se tratan como dos problemas distintos: al superar el 80% o el 95%, el departamento de TI recibe un resumen y el titular del buzón una notificación personal, con un texto distinto para cada uno de los dos umbrales, mientras que los buzones de salas y equipos quedan excluidos. PowerShell y Python se comunican con un contrato JSON explícito: PowerShell gestiona autenticación, recogida y envío, y Python produce los informes diarios en Excel, separados entre buzones con licencia y buzones funcionales, con umbrales de tres bandas de color, y un informe semanal de tendencias. Los archivos Excel se conservan en las últimas 365 copias por tipo.

Después de junio añadí herramientas de solo lectura: la exportación de usuarios con sus licencias, la baja de un buzón, una matriz de delegaciones con una hoja de fórmulas, la exportación de remitentes externos y la clasificación de proveedores.

## Resultado

El toolkit está en funcionamiento desde mayo de 2026, con una parada de 23 días en octubre por una credencial invalidada por un reinicio del equipo, y ha acumulado un histórico diario, con dos interrupciones, de la ocupación de todos los buzones, con los informes semanales de tendencias. Añadí un control de actividad externo al servicio.
