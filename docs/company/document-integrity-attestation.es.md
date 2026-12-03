# Atestación criptográfica de integridad de los documentos recibidos y de las traducciones

**Sector**: empresa de servicios lingüísticos y traducción profesional

**Periodo**: 10/2026 - en curso

**Rol**: IT Manager, diseñador y desarrollador

**Tecnologías**: C# (.NET, Windows desktop), SHA-256, RFC 3161 timestamps, CMS signatures, X.509, Outlook

## Contexto

Un cliente pedía, en los requisitos de seguridad de un pliego, poder demostrar que los documentos recibidos no se habían modificado entre la recepción y la entrega de la traducción.

## Qué se hizo

Un estudio de implementación y un prototipo de aplicación de escritorio para los project managers, que no ejecutan comandos: abren una ventana y trabajan sobre el correo, no sobre los archivos sueltos, con un clic para todos los adjuntos de un mensaje, o arrastrando los archivos recibidos por otros canales. La aplicación calcula las huellas SHA-256 de los originales, las vincula a un sello de tiempo RFC 3161 y a una firma CMS con certificado X.509, y registra lo que se ha entregado. El código versionado no contiene secretos ni direcciones internas, y el ejecutable se compila solo en su propia carpeta para no activar las defensas de los endpoints.

## Resultado

El prototipo se ha publicado en versiones fechadas y se ha probado; sigue siendo una propuesta, aún no adoptada como medida de la empresa.
