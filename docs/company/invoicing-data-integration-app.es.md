# Aplicación de integración con el ERP y parsing de datos de facturación

**Sector**: pyme de servicios a empresas

**Periodo**: 11/2024 - en curso

**Rol**: IT Manager: traspaso de una aplicación ya existente, puesta en servicio en una máquina virtual, reescritura de la conversión, entornos de prueba y producción, refuerzo de la seguridad de la máquina

**Tecnologías**: React con Material UI, Python con Flask, XML-RPC hacia un ERP de código abierto, openpyxl, nginx, systemd, Ubuntu en Proxmox VE

## Contexto

Hacía falta un informe de facturación mensual que el ERP no produce por sí solo: los datos requeridos, es decir, cantidades y tarifas de cada pedido, están en las líneas de los pedidos y no en la cabecera, y reconstruirlos a mano cada mes era lento y propenso a errores.

## Qué se hizo

La aplicación de partida ya existía; yo me hice cargo de ella y la puse en servicio en una máquina virtual interna, cuando antes funcionaba en un solo puesto de trabajo. El frontend React y el backend Python Flask reciben el periodo de referencia, leen del ERP por XML-RPC las líneas de pedido correspondientes y devuelven el archivo que hay que entregar.

El despliegue lo planteé con nginx como proxy inverso: sirve la compilación estática del frontend y reenvía al backend, reducido a solo API, las rutas de la aplicación. Los entornos están separados: la producción sale de la rama principal, el staging de una rama de desarrollo con un backend propio, y el código llega a la máquina con un pull de Git. A la sesión de conexión con el ERP le añadí una caché, que redujo en más de la mitad los tiempos de conversión.

Después reescribí la conversión. Antes el operador reconstruía a mano el archivo final a partir de una exportación intermedia; ahora la aplicación escribe los valores en su posición en la hoja del resumen del cliente, conservando fórmulas y estructura, y produce directamente el archivo entregable con una hoja de control que enumera cada valor modificado. La lógica la deduje comparando pares reales de archivo de partida y archivo entregado.

Limpié el repositorio y reduje las dependencias. Reforcé la seguridad de la máquina con intervenciones documentadas y reversibles.
