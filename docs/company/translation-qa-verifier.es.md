# Verificación de calidad de traducciones con LLM locales y vía API

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2026 - en curso

**Rol**: IT Manager, responsable del proyecto en la dirección con modelo local primario, la gobernanza del respaldo externo y el banco de pruebas por idioma

**Tecnologías**: Python, FastAPI, HTMX, Alpine.js, Jinja2, Ollama, Anthropic API, Microsoft Entra ID, SQLite, pytest, Ruff, Mypy, GitHub Actions

## Contexto

El control lingüístico de los archivos exportados del sistema de traducción asistida se hacía a mano, segmento por segmento, y los project managers no tenían una herramienta común ni una forma de controlar el coste de las verificaciones automáticas.

## Qué se hizo

Una aplicación web compartida en un servidor interno, usada desde el navegador por los project managers. El project manager sube la exportación, la aplicación divide los segmentos en lotes de unos veinte, los hace evaluar en paralelo por un modelo de lenguaje y recompone un informe Excel con resultado, gravedad, tipo de problema, corrección propuesta y nota para cada segmento, con cobertura uno a uno entre filas de entrada y filas del informe. El acceso pasa por la cuenta corporativa Microsoft Entra ID, cada job es visible solo para quien lo lanzó, los administradores ven los costes de todos pero nunca los documentos, la clave de la API está solo en el servidor y un registro único reparte el coste por persona, modelo y par de idiomas. Los jobs no se guardan en disco: permanecen en memoria ocho horas.

La aplicación de partida, con lectura de archivos, división en lotes, cliente del modelo, informe, interfaz y multiusuario, la escribieron otros, y el código se copió al repositorio a mediados de octubre. A partir de ahí el trabajo es mío. Decidí la dirección con el modelo local como motor primario, servido por Ollama en una máquina con GPU, y escribí la capa que hace la aplicación neutra respecto al modelo: un protocolo común para el cliente local y el de la API, y una cadena de respaldo con un único punto de decisión. El modelo vía API es solo de reserva: nunca se usa para los proyectos marcados como confidenciales, y para los demás arranca únicamente con la autorización explícita del project manager, registrada antes de la llamada y conservada con un acuse de entrega. Añadí dos limitadores de concurrencia distintos, uno para la API externa y otro para la GPU, controles deterministas sobre números y unidades que entran como indicios y nunca como evaluaciones, y la entrega de los eventos técnicos a un recolector de logs.

También construí un banco de pruebas por idioma: un corpus de frases correctas y defectuosas para dieciséis idiomas, con defectos inyectados, que decide qué pares de idiomas puede servir el motor local. La primera ejecución, con un modelo local de 14.000 millones de parámetros, reconoció 32 defectos de 32 entre números y unidades y 10 de 32 entre omisiones. Solo dos pares de idiomas de dieciséis fueron admitidos al motor local, y los otros catorce siguen con el servicio externo autorizado. Con once frases por idioma el banco no distingue variaciones inferiores a quince puntos, y así lo he declarado: el cambio de prompt que probé queda por debajo de ese umbral, y la siguiente palanca es el tamaño del modelo. Además monté la CI con lint y comprobación de tipos en cero avisos, una fixture sintética para probar sin documentos de los clientes y los registros del proyecto. Desde finales de noviembre cada desarrollador trabaja en ramas propias con pull requests hacia la rama de staging, con revisión mutua.

## Resultado

A partir de ese punto el trabajo es mío. Los pasos del plan con modelo local primario están completados, con 470 pruebas en verde en la CI (medición de noviembre). Queda la instalación definitiva: están previstos dos entornos separados, de prueba y de producción, sobre contenedores Linux, y todavía no se han creado.
