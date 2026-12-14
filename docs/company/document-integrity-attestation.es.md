# Atestación criptográfica de integridad de los documentos recibidos y de las traducciones

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2026 - en curso

**Rol**: IT Manager, diseñador y desarrollador

**Tecnologías**: C# (.NET Framework 4.8, WinForms, sin dependencias externas), SHA-256, RFC 3161 timestamps, CMS/X.509, Authenticode, Outlook, PowerShell

## Contexto

Un requisito contractual de seguridad pedía poder demostrar que los documentos recibidos no se habían modificado entre la recepción y la entrega de la traducción. Se trata de una propuesta: todavía no está adoptada como medida de la empresa.

## Qué se hizo

Hice el estudio de implementación, verificando antes los hechos sobre la infraestructura, y realicé un prototipo de aplicación de escritorio para los project managers, que no ejecutan comandos: abren una ventana y trabajan sobre el correo, no sobre los archivos sueltos. Elegí C# para distribuir un ejecutable firmado, compilado con el compilador que ya incluye Windows, sin Visual Studio ni paquetes externos. La aplicación calcula las huellas SHA-256 de los originales y registra cada evento en un registro en el que cada uno enlaza la huella del anterior, con un sello de tiempo RFC 3161 de una autoridad externa sobre la huella de cada evento y un sello periódico, porque quien administra no debe custodiar la prueba. El registro está en un recurso compartido dedicado con bloqueo de escritura a los diez minutos de la última escritura; la prueba en el NAS está aún por hacer. CMS y X.509 sirven para verificar la firma de la autoridad de sellado sobre los sellos; la firma propia es la Authenticode del ejecutable.

El registro se hace por canal: Outlook clásico, el nuevo Outlook mediante archivos .eml, portales y áreas de cliente. La aplicación lee la procedencia del archivo descargado y declara su propio límite, es decir, que la integridad se atestigua desde el momento de la descarga. También definí la política de firma del código, creé la autoridad de certificación de la empresa y el certificado de firma, y preparé la distribución centralizada. El ejecutable se hace reconocible con firma y huella registrada. El código versionado no contiene secretos ni direcciones internas.

## Resultado

La primera versión firmada es del 14 de octubre de 2026 y el prototipo se probó con pruebas manuales de recepción, entrega y manipulación. Después de esa versión no ha habido más trabajo en el proyecto, y sigue siendo una propuesta aún no adoptada como medida de la empresa.
