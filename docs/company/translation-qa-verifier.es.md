# Verificación de calidad de traducciones con LLM locales y vía API

**Sector**: empresa de servicios lingüísticos y traducción profesional

**Periodo**: 10/2026 - en curso

**Rol**: IT Manager, desarrollador full-stack

**Tecnologías**: Python, FastAPI, HTMX, Alpine.js, Jinja2, Ollama, Anthropic API, Microsoft Entra ID

## Contexto

El control lingüístico de los archivos exportados del sistema de traducción asistida se hacía a mano, segmento por segmento, y los project managers no tenían una herramienta común ni una forma de controlar el coste de las verificaciones automáticas.

## Qué se hizo

Una webapp compartida en un servidor interno, usada desde el navegador. El project manager sube el export, la aplicación divide los segmentos en lotes de unos veinte, los hace evaluar en paralelo por un modelo de lenguaje y recompone un informe Excel con resultado, gravedad, tipo de problema, corrección propuesta y nota para cada segmento, con cobertura uno a uno entre filas de entrada y filas del informe. El motor principal es un modelo local servido por Ollama en una máquina con GPU; el modelo vía API queda como reserva y nunca se usa para los proyectos marcados como confidenciales. El acceso pasa por la cuenta corporativa de Microsoft Entra ID, cada trabajo solo lo ve quien lo lanzó, los administradores ven los costes de todos pero nunca los documentos, la clave de la API está solo en el servidor y un registro único reparte el coste por persona, modelo y par de idiomas. Los trabajos no se guardan en disco: permanecen en memoria durante ocho horas.

## Resultado

Seis de siete fases de desarrollo completadas, desde la lectura de los archivos hasta el acceso multiusuario con coste por persona; queda la instalación definitiva en el servidor, con servicio del sistema y HTTPS.
