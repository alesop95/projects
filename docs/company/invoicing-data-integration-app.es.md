# Aplicación de integración con el ERP y parsing de datos de facturación

**Sector**: pyme de servicios a empresas

**Periodo**: 11/2024 - en curso

**Rol**: Head of IT: traspaso de una aplicación ya existente, puesta en servicio en una máquina virtual, reescritura de la conversión, entornos de prueba y producción, refuerzo de la seguridad de la máquina

**Tecnologías**: React con Material UI, Python con Flask, XML-RPC hacia un ERP de código abierto, openpyxl, nginx, systemd, Ubuntu en Proxmox VE

## El informe que el ERP no genera

Hacía falta un informe de facturación mensual con las cantidades y tarifas de cada pedido. En el ERP esos datos están en las líneas de los pedidos y no en la cabecera, de modo que ningún listado estándar los devuelve en la forma requerida, y reconstruirlos a mano cada mes era lento y propenso a errores. Ya existía una aplicación, pero funcionaba en un solo puesto de trabajo. Me hice cargo de ella, la llevé a una máquina virtual interna y después reescribí la conversión.

## Cómo funciona hoy

```mermaid
flowchart TD
    U["Navegador del operador"] --> N["nginx"]
    N --> R["Compilación estática de React"]
    N --> F["API Flask"]
    F --> S["Caché de la sesión"]
    S -->|"XML-RPC"| G["ERP"]
    F --> X["Hoja del cliente rellenada"]
    X --> C["Hoja de control"]
```

El operador indica el periodo de referencia, el backend lee del ERP las líneas de pedido correspondientes y devuelve el archivo que hay que entregar. Con nginx delante, Flask ya no se ocupa de las páginas: nginx sirve la compilación del frontend y reenvía al backend solo las rutas de la aplicación, y cada parte se actualiza sin tocar la otra.

Lo lento era la conexión con el ERP. Guardar la sesión en caché, en lugar de abrir una nueva en cada petición, redujo en más de la mitad los tiempos de conversión.

La producción sale de la rama principal y el staging de una rama de desarrollo con un backend propio, así que una prueba nunca pasa por el proceso que usan los operadores. El código llega a la máquina con un pull de Git.

## La conversión reescrita

Antes el operador reconstruía a mano el archivo final a partir de una exportación intermedia. Ahora la aplicación escribe los valores en su sitio, dentro de la hoja de resumen del cliente. Generar una hoja nueva habría sido más fácil de programar, pero se habrían perdido las fórmulas y la estructura que el cliente espera encontrar.

Las reglas para rellenarla las deduje comparando pares reales de archivo de partida y archivo entregado. Una lógica sacada de ejemplos puede fallar ante un caso que los ejemplos no contenían. Por eso el archivo sale con una hoja de control que enumera cada valor modificado, y quien lo entrega puede comprobarlo sin rehacer el trabajo.

## Estado en diciembre de 2026

La aplicación está en servicio y produce directamente el archivo entregable. Limpié el repositorio, reduje las dependencias y reforcé la seguridad de la máquina con intervenciones documentadas y reversibles.
