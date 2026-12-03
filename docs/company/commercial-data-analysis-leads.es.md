# Análisis de datos comerciales de dos sistemas de gestión y del correo, con leads en el CRM

**Sector**: empresa de servicios lingüísticos y traducción profesional

**Periodo**: 11/2026 - en curso

**Rol**: IT Manager, desarrollador principal, con un compañero

**Tecnologías**: Python 3.12, DuckDB, Parquet, SQL, Odoo XML-RPC, Microsoft Graph, Ubuntu 24.04, SSH

## Contexto

Los datos comerciales estaban en dos sistemas de gestión, uno histórico y otro en uso, con formatos distintos, y en algunos buzones de correo. Nadie podía consultarlos juntos para entender qué clientes se parecen a los mejores y dónde buscar otros nuevos.

## Qué se hizo

Un pipeline ETL en un servidor dedicado, del que los datos no salen. Los extractores leen el sistema en uso por XML-RPC y el correo por Microsoft Graph con certificado, en solo lectura y solo en los buzones autorizados por el responsable del tratamiento, mientras el histórico llega de una copia aislada de su base de datos; todo confluye en DuckDB y Parquet, con el correo en un disco cifrado. El sistema histórico se homogeneiza en el formato del sistema en uso, y un único archivo de vistas SQL sirve a ambas fuentes para segmentos, grupos, sectores y leads. Encima están la conciliación de clientes entre las dos fuentes, un modelo de lenguaje local para similitud y sectores, y el último paso, que no es de solo lectura: un archivo de importación que lleva los leads al CRM, ya asignados a los comerciales con sus actividades. La consulta pasa por SSH con la clave personal de cada uno, el despliegue desde la rama principal lleva las huellas de los archivos y el commit al servidor, y el trabajo en pareja pasa por revisiones con pull request.

## Resultado

El código usa solo la biblioteca estándar de Python más DuckDB, y las pruebas se ejecutan con un único comando en el puesto y en el servidor. El proyecto produce leads ya cargados y asignados en el CRM.
