# Colector central de los accesos de los administradores de sistemas

**Sector**: pyme de servicios a empresas

**Periodo**: 09/2026 - en curso

**Rol**: Head of IT, diseñador y desarrollador

**Tecnologías**: Debian, Proxmox VE, Python, Bash, PowerShell, pytest, systemd, rsyslog, SQLite, nginx, Microsoft Graph, OpenSSL, RFC 3161 timestamps, SHA-256

## El problema es quién guarda la prueba

Reunir en un solo sitio los logs de acceso de los administradores es la parte fácil. La pregunta que dio forma al proyecto es otra: si un administrador de sistemas puede escribir en la máquina que conserva sus propios accesos, esos logs demuestran poco. Por eso partí de un modelo de custodia, antes de elegir ningún software. Quien administra los sistemas no custodia la prueba de sus accesos, y el colector se divide en tres niveles, recogida, prueba y análisis, con tareas y responsabilidades separadas.

## Los tres niveles

```mermaid
flowchart TD
    A["Fuentes que envían los logs"] --> C["Recogida"]
    B["Fuentes leídas por API"] --> P["Poller con diario duradero"]
    P --> C
    C --> D["Prueba: lote con huellas"]
    D --> E["Sello de tiempo RFC 3161"]
    E --> F["Precinto del paquete"]
    F --> G["Verificación sin los originales"]
    C --> H["Análisis: consulta local"]
    C --> I["Análisis: observador y avisos"]
```

La recogida recibe los logs de las fuentes que saben enviarlos. Para los equipos que solo se pueden leer desde la API en la nube del fabricante escribí un poller que lleva un diario duradero: si se interrumpe a la mitad, al arrancar de nuevo sabe qué ha recogido ya y qué no, en lugar de volver a empezar desde una hora supuesta. Cada fuente tiene su runbook, y una matriz compara la cobertura con todo el inventario de red. Cada nodo aparece con un resultado motivado, porque una fila que falta no se distingue de un olvido.

La prueba trabaja por lotes. Una auditoría periódica cierra un lote, calcula sus huellas SHA-256, las vincula a un sello de tiempo RFC 3161 y lo precinta todo en un paquete que se puede verificar sin tener los logs originales: quien comprueba la integridad no está obligado a leer los accesos de las personas. La cadena se puede reanudar, es decir, una interrupción entre dos pasos continúa desde el paso en que se quedó. El diseño contempla también la copia en un depósito separado, releída después de escribirla, porque una escritura correcta no asegura que el archivo se pueda leer luego.

El análisis es el nivel que se consulta. Una página servida por nginx muestra los resultados en local, y un observador envía los avisos con Microsoft Graph.

## Dos decisiones y sus alternativas

Para este fin preferí un colector dedicado a un SIEM generalista, tras una comparación escrita entre ambos. Un SIEM está hecho para correlacionar eventos y buscar anomalías; aquí el requisito del que depende todo lo demás es demostrar que un registro no se ha tocado, y quién lo guarda.

La segunda decisión afecta al transporte. Un piloto de observabilidad Linux con Grafana Loki me llevó a fijar un requisito antes que cualquier otro: el transporte de los logs se acepta solo después de probar una cola duradera con límite de espacio. Duradera, porque lo que está en espera tiene que sobrevivir a un reinicio; con límite, porque una cola que crece sin fin llena el disco de la máquina que debía proteger.

## Cómo se instala y cómo se prueba

Los servicios se despliegan en la máquina siguiendo un plan con su propia huella: si el plan cambia después de aprobarse, la huella no coincide. Antes se hace una copia de seguridad, y la vuelta atrás es manual y conserva los cambios ajenos, es decir, los que otra persona haya hecho entretanto por sus propios motivos.

Las garantías se declaran una por una y cada una tiene pruebas automáticas en pytest. La suite incluye mutaciones introducidas a propósito: se altera el código en un punto que importa y se comprueba que caiga al menos una prueba. Si todas siguen en verde, esa garantía no se estaba midiendo. La validación sobre el terreno se mantiene separada de las pruebas locales, que por sí solas no bastan para declarar operativa una garantía.

## Estado

En diciembre de 2026 el proyecto está en curso. Tiene un segundo coautor; las configuraciones de las fuentes pertenecen al proyecto de [documentación de la red](network-infrastructure-documentation.md), y las intervenciones en los equipos reales las realiza el operador.
