# Análisis de datos comerciales de dos sistemas de gestión y del correo, con leads para el CRM

**Sector**: pyme de servicios a empresas

**Periodo**: 11/2026 - en curso

**Rol**: IT Manager, propietario y revisor, desarrollador principal con un compañero colaborador

**Tecnologías**: Python 3.12, DuckDB, Parquet, SQL, Odoo XML-RPC, Microsoft Graph, Docker y MariaDB (copia aislada), Ollama (modelo de lenguaje local), GPG, pytest, Ubuntu 24.04 en Proxmox VE, SSH

## Contexto

Los datos comerciales estaban en dos sistemas de gestión, uno histórico y otro en uso, con formatos distintos, y en algunos buzones de correo. Nadie podía consultarlos juntos para entender qué clientes se parecen a los mejores y dónde buscar otros nuevos.

## Qué se hizo

Un pipeline ETL en un servidor dedicado, del que los datos no salen: hacia los puestos de trabajo solo pasan agregados o extractos concretos. Los extractores leen el sistema en uso por XML-RPC, con un cliente que admite solo métodos de lectura, y el correo por Microsoft Graph con certificado, en solo lectura y solo en los buzones autorizados por el responsable del tratamiento, mientras el histórico llega de una copia aislada de su base de datos, alojada en un contenedor temporal; todo confluye en DuckDB y Parquet, con el correo en un disco cifrado y un archivo cifrado con GPG. El sistema histórico se homogeneiza en el formato del sistema en uso, y un único archivo de vistas SQL sirve a ambas fuentes para segmentos, grupos, sectores y leads. Cada columna tiene una regla de uso declarada en un archivo de política, cada fuente tiene su propio grupo de sistema, y la consulta desde el navegador, que pasa por un túnel SSH, es de solo lectura, limitada a 500 filas y con un registro de las consultas.

Encima están la conciliación de clientes entre las dos fuentes, con reglas declaradas y un modelo de lenguaje local que solo propone similitudes y sectores, y el grafo de la historia de los clientes. Las vistas de negocio sobre leads duplicados y por sector, las herramientas de análisis y de búsqueda web y parte de las pruebas son del equipo, y pasan por la revisión de las pull request. Yo me ocupé de la arquitectura y las reglas sobre los datos, los extractores, el formato común, el despliegue, el refuerzo de la seguridad de la máquina y el generador de leads.

El último paso no es de solo lectura: un archivo de importación con vista previa lleva los leads al CRM, ya asignados a los comerciales con sus actividades. La obtención de los contactos sigue las reglas de protección de datos fijadas por el responsable del tratamiento y el flujo se detiene en el lead en el CRM. El despliegue parte solo de la rama principal, con las huellas de los archivos y el commit escrito en el servidor; la máquina tiene una base de seguridad medida y un documento vivo que registra las intervenciones de refuerzo, cada una reversible y verificada.

## Resultado

El código usa casi solo la biblioteca estándar de Python más DuckDB, y las pruebas, más de cien, se ejecutan con un único comando en el puesto y en el servidor; los despliegues numerados en la máquina son más de cincuenta. El generador de leads está desplegado, pero los leads se han cargado hasta ahora solo en una instancia de prueba del sistema de gestión, no en el CRM de producción: el paso a producción depende de la evolución del sistema de gestión, tras la cual los leads entrarán por API con un usuario dedicado.
