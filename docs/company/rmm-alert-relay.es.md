# Reenvío de las alertas de una plataforma RMM a Telegram

**Sector**: pyme de servicios a empresas

**Periodo**: 07/2026 - en curso

**Rol**: IT Manager, diseñador y desarrollador, administrador de la plataforma

**Tecnologías**: Python, requests, OAuth2 con client credentials, API pública de una plataforma RMM, Telegram Bot API, unittest, Programador de tareas de Windows

## Contexto

La plataforma RMM monitoriza los puestos de trabajo y las alertas llegan a una consola. Hacía falta que las alertas graves llegaran al equipo por un canal que ya usa, sin exponer una dirección pública.

## Qué se hizo

Escribí yo solo un relay en Python que consulta a intervalos regulares las alertas activas de la plataforma mediante su API y las reenvía a un grupo de Telegram del equipo técnico. Elegí el polling en lugar de webhooks porque estos habrían exigido una exposición pública, y un servicio alojado por mí en lugar de herramientas no-code o de pago, que habrían introducido a un tercero. La autenticación usa OAuth2 con client credentials y un ámbito limitado a la monitorización.

El relay deduplica las alertas por identificador y gravedad, con un estado local en archivo, y reenvía solo los niveles más altos, con un mensaje HTML compacto que menciona a los responsables. El relay aplica un filtro por organización y descarta las alertas que no sabe atribuir. El código está dividido en módulos separados para configuración, cliente de la plataforma, cliente de Telegram, estado, formato y orquestación. Unas veinte pruebas usan servicios externos simulados, y el relay se ejecuta como tarea programada de Windows con un procedimiento de reinicio documentado.

## Resultado

El relay está en funcionamiento desde agosto de 2026; el proyecto tiene unas 830 líneas entre código y pruebas, y se amplió con una verificación de conformidad con la ISO/IEC 27001 para el uso del proyecto.
