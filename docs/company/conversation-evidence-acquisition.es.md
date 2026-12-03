# Adquisición documentada de conversaciones con cadena de custodia

**Sector**: empresa de servicios lingüísticos y traducción profesional

**Periodo**: 11/2026 - en curso

**Rol**: IT Manager, desarrollador

**Tecnologías**: PowerShell, Python, Microsoft Graph, SHA-256, PDF

## Contexto

Cuando el responsable del tratamiento encarga a quien gestiona los sistemas extraer una conversación de la empresa, la copia tiene que ser verificable por terceros y la extracción tiene que quedar dentro del encargo, sin que sea el técnico quien decida su licitud.

## Qué se hizo

Herramientas en PowerShell y Python que adquieren una conversación directa a través de Microsoft Graph y producen cinco archivos: una vista legible e imprimible, una tabla de los mensajes, un archivo técnico con las respuestas originales y el registro de las peticiones sin tokens, un acta PDF con procedencia, controles realizados y límites declarados, y un manifiesto SHA-256. El programa se detiene antes de leer las credenciales hasta que el encargo esté firmado y vinculado por huella, busca solo el chat con exactamente esos dos miembros y solo en el periodo pedido, y compara cada mensaje entre respuesta original, copia técnica y vistas. La huella del manifiesto se conserva aparte, como referencia independiente frente a una modificación hecha junto con los archivos.

## Resultado

La herramienta verifica archivo por archivo la copia entregada, y el acta declara también lo que el programa no puede atestar.
