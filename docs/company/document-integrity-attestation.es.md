# Atestación criptográfica de integridad de los documentos recibidos y de las traducciones

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2026 - en curso

**Rol**: Head of IT, diseñador y desarrollador

**Tecnologías**: C# (.NET Framework, WinForms, sin dependencias externas), SHA-256, RFC 3161 timestamps, CMS/X.509, Authenticode, Outlook, PowerShell

## La pregunta de partida

Un requisito contractual de seguridad pedía poder demostrar que un documento recibido no se había modificado entre la recepción y la entrega de la traducción. Calcular una huella es trivial. Lo difícil es convencer a alguien, meses después, de que la huella se escribió ese día y de que nadie, ni siquiera quien administra los sistemas, la ha reescrito desde entonces.

Hice el estudio de implementación, comprobando antes los hechos sobre la infraestructura, y un prototipo. Es una propuesta: no está adoptada como medida de la empresa.

## El registro

La aplicación calcula la huella SHA-256 de los originales y escribe un evento en un registro. Cada evento contiene la huella del anterior, así que cambiar una línea antigua rompe todas las siguientes. La cadena sola no basta, porque quien tenga el registro completo podría recalcularla desde el principio. Por eso la huella de cada evento lleva un sello de tiempo RFC 3161 de una autoridad externa, que recibe solo la huella y nunca el documento.

La alternativa era firmar los eventos con una clave guardada en casa. La descarté por el principio del que parte todo el diseño: quien administra no debe custodiar la prueba, y una clave interna acaba necesariamente en manos de alguien que administra.

```mermaid
flowchart TD
    A["Correo o archivo de un portal"] --> B["Huellas SHA-256 de los originales"]
    B --> C["Evento enlazado al anterior"]
    C --> D["Sello de tiempo externo RFC 3161"]
    D --> E["Registro con bloqueo de escritura"]
    E --> F["Precinto periódico"]
    E --> G["Verificación en la entrega"]
    H["Originales en el momento de la entrega"] --> G
```

El registro está en un recurso compartido dedicado, que bloquea la modificación de los archivos ya escritos, y un precinto periódico fija su estado. CMS y X.509 sirven para verificar la firma de la autoridad en los sellos de tiempo. La firma propia del proyecto es otra cosa, la Authenticode del ejecutable.

## Una ventana en lugar de un comando

Quien recibe los documentos es un project manager, que no abre una terminal. El prototipo es por tanto una aplicación de escritorio con una ventana, y trabaja con el correo entero y no con los adjuntos sueltos, porque el correo es la unidad con la que razona un project manager.

El registro se hace por canal: Outlook clásico, el nuevo Outlook mediante un archivo .eml, los portales y las áreas de cliente. En los archivos descargados la aplicación lee la procedencia que Windows anota junto al archivo. Aquí hay un límite que el programa declara a quien lo usa: la integridad se atestigua desde el momento de la descarga, y de lo ocurrido antes no puede decir nada.

## Por qué C# y el compilador de Windows

Elegí C# para distribuir un ejecutable único y firmado. Lo compilo con el compilador ya presente en Windows, sin Visual Studio ni paquetes externos: quien tenga que revisar el programa ve el código fuente y no tiene bibliotecas de terceros que comprobar, algo que en una herramienta que produce pruebas pesa más que la comodidad al escribir.

Alrededor del ejecutable definí la política de firma de código, creé la autoridad de certificación de la empresa y el certificado de firma, y preparé la distribución centralizada. El programa se hace reconocible con la firma y con la huella registrada. El código versionado no contiene secretos ni direcciones internas.

## Estado

La primera versión firmada es del 14 de octubre de 2026. El prototipo se probó a mano en tres situaciones: la recepción, la entrega y la manipulación de un archivo. Después de esa versión el trabajo se detuvo, y en diciembre de 2026 el proyecto sigue siendo una propuesta.
