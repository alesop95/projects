# Verificación de calidad de traducciones con LLM locales y vía API

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2026 - en curso

**Rol**: Head of IT, responsable del proyecto en la dirección con modelo local primario, la gobernanza del respaldo externo y el banco de pruebas por idioma

**Tecnologías**: Python, FastAPI, HTMX, Alpine.js, Jinja2, Ollama, Anthropic API, Microsoft Entra ID, SQLite, pytest, Ruff, Mypy, GitHub Actions

## El control que había que automatizar

Los archivos exportados del sistema de traducción asistida se revisaban a mano, un segmento tras otro. Los project managers no tenían una herramienta común ni una forma de controlar el coste de las verificaciones automáticas. La aplicación web funciona en un servidor interno y se usa desde el navegador: se sube la exportación y se recibe un informe Excel que da, para cada segmento, resultado, gravedad, tipo de problema, corrección propuesta y nota.

Las filas del informe corresponden una a una a las filas de entrada. Es una restricción buscada: un informe que solo enumerara los errores dejaría la duda de si un segmento ausente está bien o se perdió por el camino.

```mermaid
flowchart TD
    X["Exportación del sistema CAT"] --> B["Lotes de unos 20 segmentos"]
    X --> K["Controles de números y unidades"]
    B --> D["Punto único de decisión"]
    K -->|"indicios"| D
    D --> L["Modelo local: Ollama en GPU"]
    D --> A["Autorización registrada del project manager"]
    A --> E["Modelo vía API, de reserva"]
    L --> R["Informe Excel, una fila por segmento"]
    E --> R
```

## Qué modelo responde y quién lo decide

La aplicación de base, desde la lectura de los archivos hasta la interfaz multiusuario, ya existía cuando asumí el proyecto a mediados de octubre de 2026. Mi parte empieza ahí, con una elección de rumbo: el motor primario es un modelo local servido por Ollama en una máquina con GPU, y el modelo vía API queda en reserva.

Para lograrlo introduje un protocolo común a los dos clientes y una cadena de respaldo con un solo punto de decisión. Todas las condiciones que permiten que un texto salga de la red están así en un lugar que se puede leer y probar. Un proyecto marcado como confidencial nunca llega al servicio externo. Los demás necesitan la autorización explícita del project manager, que se registra antes de la llamada y se conserva junto con un acuse de entrega. El orden importa: si el registro fuera posterior a la llamada, un fallo entre ambos dejaría un envío sin rastro.

Los limitadores de concurrencia son dos, porque los recursos que protegen se agotan de forma distinta. La API externa tiene límites de tráfico y un coste por petición; la GPU tiene una memoria finita. Con un límite único, el valor adecuado para una sería erróneo para la otra.

Los números y las unidades de medida pasan además por controles deterministas. Su resultado entra en la petición al modelo como indicio y nunca se convierte en veredicto, porque una cifra distinta entre original y traducción puede ser un error o una conversión correcta.

## El banco de pruebas por idioma

Qué pares de idiomas se confían al modelo local lo decide una medición. Construí un corpus de frases correctas y defectuosas para dieciséis idiomas, con defectos introducidos a propósito, y lo hice evaluar por un modelo de 14.000 millones de parámetros.

| Defectos introducidos | Reconocidos |
|---|---|
| Números y unidades | 32 de 32 |
| Omisiones | 10 de 32 |

En esta ejecución el modelo encontró todos los números equivocados y pasó por alto unas dos de cada tres omisiones. Solo dos pares de idiomas de dieciséis se admitieron en el motor local; los otros catorce siguen con el servicio externo autorizado.

El banco tiene un límite que hay que decir junto a los resultados: con once frases por idioma no distingue variaciones inferiores a quince puntos. Probé un cambio en el prompt y el efecto quedó por debajo de ese umbral, así que no puedo decir si sirvió. La próxima prueba será sobre el tamaño del modelo.

## Datos, accesos y costes

Se entra con la cuenta corporativa de Microsoft Entra ID. Cada job es visible solo para quien lo lanzó; los administradores ven los costes de todos y nunca los documentos. Los jobs permanecen en memoria ocho horas y no se escriben en disco, con la consecuencia de que un reinicio del servicio los borra. Un registro único reparte el gasto por persona, modelo y par de idiomas. Los eventos técnicos van a un recolector de logs.

Las pruebas usan una fixture sintética, de modo que ningún documento de clientes entra en el repositorio. La CI en GitHub Actions ejecuta pytest, Ruff y Mypy, con lint y tipos en cero avisos. Desde finales de noviembre se trabaja en ramas separadas, con pull requests hacia la rama de staging y revisión mutua.

## Estado en diciembre de 2026

Los pasos del plan con modelo local primario están completados y la CI contaba 470 pruebas en verde en noviembre. Falta la instalación definitiva: los dos entornos previstos, de prueba y de producción, sobre contenedores Linux, todavía no se han creado.
