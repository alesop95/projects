# Despliegue en contenedores de una plataforma de gestión de proyectos de código abierto

**Sector**: pyme de servicios a empresas

**Periodo**: 10/2025, instalada y sin uso

**Rol**: Head of IT, administrador de sistemas

**Tecnologías**: OpenProject autoalojado con Docker Compose, Ubuntu 24.04 sobre Proxmox VE, PostgreSQL

## La elección

Para planificar actividades con dependencias y plazos hacía falta una herramienta con diagramas de Gantt. Comparé cuatro alternativas, entre ellas aplicaciones de escritorio, herramientas basadas en texto y un complemento para hojas de cálculo, y la comparación llevó a probar OpenProject. Un Gantt hecho con un programa de escritorio o con un archivo de texto es un documento que hay que ir pasando; OpenProject es una aplicación web, y el plan está en un único sitio.

## La instalación

OpenProject funciona con el Docker Compose oficial y PostgreSQL en una máquina virtual interna Ubuntu 24.04, alojada en Proxmox. Configuré la red para acceder desde los puestos de trabajo y el correo saliente para las notificaciones. Redimensioné el disco más de una vez, ampliando el sistema de archivos cuando se agotó el espacio: un tamaño inicial pensado para la aplicación no basta, porque ahí están también las imágenes de los contenedores y los volúmenes de datos.

## Instalada y sin uso

La instancia funciona en la red interna, pero en diciembre de 2026 nadie la usa para trabajar. Esta página documenta la evaluación y la instalación, no la adopción de la herramienta.
