# Análisis de datos comerciales de dos sistemas de gestión y del correo, con leads para el CRM

**Sector**: pyme de servicios a empresas

**Periodo**: 11/2026 - en curso

**Rol**: Head of IT, propietario y revisor, desarrollador principal con un compañero colaborador

**Tecnologías**: Python 3.12, DuckDB, Parquet, SQL, Odoo XML-RPC, Microsoft Graph, Docker y MariaDB (copia aislada), Ollama (modelo de lenguaje local), GPG, pytest, Ubuntu 24.04 en Proxmox VE, SSH

## Dos sistemas de gestión que no se hablan

Los datos comerciales estaban en dos sistemas de gestión, uno histórico y otro en uso, con formatos distintos, y en algunos buzones de correo. Nadie podía consultarlos juntos para ver qué clientes se parecen a los mejores y dónde buscar otros nuevos.

## El recorrido de los datos

```mermaid
flowchart TD
    G1["Sistema en uso"] -->|"XML-RPC, solo lectura"| E["Extractores Python"]
    G2["Sistema histórico, copia aislada"] --> E
    P["Correo autorizado"] -->|"Microsoft Graph"| E
    E --> D["DuckDB y Parquet, formato común"]
    D --> V["Vistas SQL"]
    D --> R["Conciliación de clientes"]
    M["Modelo de lenguaje local"] -->|"propone"| R
    R --> V
    V --> C["Consulta por túnel SSH"]
    V --> L["Archivo de leads con vista previa"]
    L --> T["CRM, instancia de prueba"]
```

Todo funciona en un servidor dedicado del que los datos no salen: hacia los puestos de trabajo solo pasan agregados o extractos concretos. Cada fuente se lee de la manera que menos la expone. El cliente XML-RPC del sistema en uso admite solo métodos de lectura, de modo que un error en el código no puede escribir un pedido. El histórico no se consulta en vivo: sus datos llegan de una copia aislada de su base de datos MariaDB, en un contenedor temporal. El correo pasa por Microsoft Graph con un certificado, en solo lectura y solo en los buzones autorizados por el responsable del tratamiento, y se queda en un disco cifrado, con un archivo cifrado con GPG.

DuckDB trabaja sobre archivos, sin un servidor de base de datos que administrar, y para consultas analíticas lanzadas por pocas personas es suficiente. El código usa casi solo la biblioteca estándar de Python más DuckDB.

## Un solo formato

De los dos sistemas tomé como referencia el formato del que está en uso, y el histórico se traduce a él. Así un único archivo de vistas SQL sirve a ambas fuentes para segmentos, grupos, sectores y leads. Con dos formatos en paralelo, cada vista habría existido en dos versiones que corregir a la vez.

Queda por saber cuándo dos fichas son el mismo cliente. Las reglas de conciliación están declaradas, y el modelo de lenguaje local, servido por Ollama, se limita a proponer similitudes y sectores. Sobre la conciliación está el grafo de la historia de los clientes.

El acceso sigue la misma cautela que la recogida. Cada columna tiene una regla de uso en un archivo de política y cada fuente tiene su propio grupo de sistema. Desde el navegador se consulta en solo lectura a través de un túnel SSH, con un máximo de 500 filas por consulta y un registro de lo que se pide.

## El único paso que escribe

Los leads llegan al CRM con un archivo de importación, ya asignados a los comerciales con sus actividades. El archivo tiene vista previa, porque aquí un error acabaría en el trabajo de otras personas. La obtención de los contactos sigue las reglas de protección de datos fijadas por el responsable del tratamiento, y el flujo se detiene en el lead.

## Quién hizo qué

Me ocupé de la arquitectura y las reglas sobre los datos, los extractores, el formato común, el despliegue, el refuerzo de la seguridad de la máquina y el generador de leads. Las vistas de negocio sobre leads duplicados y por sector, las herramientas de análisis y de búsqueda web y parte de las pruebas son del equipo, y pasan por la revisión de las pull requests.

El despliegue parte solo de la rama principal y escribe en el servidor el commit y las huellas de los archivos: siempre se puede comprobar qué se está ejecutando. Las pruebas son más de cien y se lanzan con un único comando, en el puesto y en el servidor; los despliegues numerados son más de cincuenta. Las intervenciones de refuerzo de la máquina están en un documento que se actualiza a cada paso, cada una reversible y verificada.

## Estado en diciembre de 2026

El generador de leads está desplegado, pero hasta ahora los leads se han cargado solo en una instancia de prueba del sistema de gestión. En el CRM de producción entrarán por API, con un usuario dedicado, tras la evolución del sistema de gestión de la que depende ese paso. Por eso el efecto comercial todavía no se puede medir.
