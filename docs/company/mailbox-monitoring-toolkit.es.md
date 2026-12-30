# Toolkit de monitorización de buzones de correo corporativos

**Sector**: pyme de servicios a empresas

**Periodo**: 05/2026 - en curso

**Rol**: Head of IT, administrador de sistemas

**Tecnologías**: PowerShell, Microsoft Graph, Exchange Online PowerShell, aplicación registrada con autenticación por certificado, Python, openpyxl, SQLite, Programador de tareas de Windows

## El problema

Un buzón principal lleno deja de recibir correo, y a quien escribe a esa dirección le vuelve el mensaje rechazado. Los buzones de la empresa se llenaban sin previo aviso. Tampoco había un histórico de ocupación, y sin histórico no se distingue un buzón grande y parado de uno pequeño que dentro de tres meses estará lleno.

## Cómo está hecho

```mermaid
flowchart TD
    A["Tarea programada diaria"] --> B["Recogida en PowerShell"]
    K["Microsoft Graph y Exchange Online"] --> B
    B --> C["Histórico en SQLite"]
    B --> D["Umbrales del 80% y del 95%"]
    B --> E["Contrato JSON"]
    C --> F["Tendencia semanal"]
    D --> G["Resumen al departamento de TI"]
    D --> H["Aviso al titular"]
    E --> I["Informes Excel en Python"]
```

Un script de PowerShell lee cada día todos los buzones a través de Microsoft Graph y Exchange Online. De cada uno recoge 22 métricas, entre ellas la ocupación y la cuota del buzón principal y del archivo, el crecimiento en los últimos 30 días y la inactividad, y las guarda en una base de datos SQLite que conserva el histórico sin caducidad. El acceso se hace con una aplicación registrada y un certificado, así que nadie tiene que estar delante de la pantalla para confirmar un inicio de sesión.

Los lenguajes son dos porque los oficios son dos. PowerShell tiene los módulos oficiales de Exchange y se ocupa de autenticación, recogida y envío. Python escribe los archivos Excel con openpyxl, un trabajo que en PowerShell sería más incómodo. Entre ambos hay un contrato JSON explícito: cada campo tiene un nombre acordado, y los informes se pueden regenerar o probar con un archivo de ejemplo sin consultar el correo.

## Dos espacios, dos umbrales, dos textos

El buzón principal y el archivo en línea se tratan como dos problemas distintos, porque tienen cuotas separadas y consecuencias diferentes: si se llena el primero deja de llegar correo, si se llena el segundo el primero pierde su desahogo y se llenará más tarde. Un porcentaje único ocultaría los dos casos.

Al 80% y al 95% el departamento de TI recibe un resumen y el titular del buzón un aviso personal. El texto cambia de un umbral a otro. En el primero hay tiempo para poner orden, en el segundo el correo está a punto de detenerse, y un mismo mensaje enviado dos veces se aprende a ignorar.

Los informes Excel diarios separan los buzones con licencia de los funcionales y colorean la ocupación en tres franjas. Se conservan las últimas 365 copias de cada tipo: las hojas son una vista, y el dato que no se puede perder está en la base de datos. Cada semana se añade un informe de tendencia.

## El día en que no llega nada

En octubre el servicio estuvo parado 23 días, porque tras un reinicio la tarea programada ya no arrancaba. Una monitorización que calla se lee como una buena noticia, y ese es el defecto de cualquier sistema que avisa solo cuando algo supera un umbral. Añadí un control de actividad externo al servicio, con una única tarea: darse cuenta de que la ejecución no se ha hecho.

## Las herramientas que vinieron después

Con la autenticación y la recogida ya resueltas, responder a otras preguntas salía barato. Después de junio añadí la exportación de los usuarios con sus licencias, una herramienta para dar de baja un buzón, una matriz de delegaciones con una hoja de fórmulas, la exportación de los remitentes externos y la clasificación de los proveedores. Todas trabajan en solo lectura.

## Estado

El toolkit está en servicio desde mayo de 2026 y lo gestiono yo. El histórico es diario, con dos interrupciones.
