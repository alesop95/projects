# windows-status

Configuración reproducible que deja un Windows 11 recién instalado aligerado, protegido y documentado.

- **Repositorio**: [alesop95/windows-status](https://github.com/alesop95/windows-status)
- **Tecnologías**: PowerShell 5.1, Python, winget, Veeam Agent
- **Periodo**: 06/2026 - en curso

Una herramienta de línea de comandos para tres momentos de la vida de un PC con Windows 11: prepararlo desde cero, saber en qué estado está y averiguar qué se ha roto. Está escrita en Windows PowerShell 5.1, con algunas partes en Python, y se maneja desde un menú de 41 opciones (`Avvia.ps1`); 12 modifican el sistema y lo avisan antes. El repositorio es público y solo contiene los scripts: las fotografías de cada máquina, las opciones del perfil y las excepciones quedan en archivos que git ignora.

## La máquina se describe sola

La primera decisión del registro dice que el estado del PC no se escribe a mano. `Snapshot-Stato.ps1` lee hardware, cuentas, software, servicios, red y postura de seguridad, y lo vuelca en CSV y texto. `Compare-Snapshot.ps1` compara dos fotografías y termina con la lista de alertas, repartidas en 19 categorías, desde un administrador local nuevo hasta un controlador sin firmar. El formato es texto porque su razón de ser es la comparación, imposible de leer en un archivo binario.

```mermaid
flowchart TD
  M["Avvia.ps1"] --> S["Snapshot-Stato"]
  S --> R["Ocultación de secretos"]
  R --> F["Fotografía en CSV y texto"]
  F --> C["Compare-Snapshot"]
  C --> A["Alertas por categoría"]
  M --> B["Allinea-BestPractice"]
  B --> F2["Distancia a la línea base"]
  M --> P["Prima-Installazione"]
  J["strumenti.json: commit y SHA-256"] --> D["Control del digest"]
  P --> D
  D --> T["Herramientas de terceros"]
  T --> S
  P -.-> H["previsto: Prometheus, Loki y Grafana"]
```

Los secretos se tapan antes de llegar al disco. En el caso de BitLocker, la fotografía guarda el identificador del protector y nunca la clave: si cambia entre dos fechas, la clave se ha regenerado y hay que renovar la copia guardada en otro sitio.

Con la misma lógica se corrigió un punto ciego. En un caso real, una partición de recuperación se había borrado y vuelto a crear en el mismo lugar, y la copia de seguridad por volumen dejó de reconocerla. El número, la letra y el tamaño de las particiones eran los de antes, así que la comparación no decía nada. Ahora la fotografía conserva el GUID del volumen, que es el dato que recuerda el programa de copias.

## Código ajeno, con cadena de custodia

Para quitar las funciones de IA y las aplicaciones preinstaladas ya existen RemoveWindowsAI y Win11Debloat, y no tenía sentido reescribirlos. El problema era la forma de lanzarlos: una línea que descarga y ejecuta lo que haya en una dirección en ese momento. `Prima-Installazione.ps1` los toma en un commit fijado, compara el SHA-256 del archivo de entrada con el manifiesto y se detiene si no coincide. Antes de modificar nada crea un punto de restauración y pide confirmar que existe una imagen del sistema, porque los paquetes que borra RemoveWindowsAI no los recupera nadie. Nunca reinicia por su cuenta, y en un PC unido a un dominio, a un tenant o a un MDM se niega a arrancar sin una opción explícita.

El bloqueo saltó en la primera ejecución real, el 24 de diciembre de 2026, con un archivo auténtico: Git para Windows había convertido los finales de línea a CRLF al clonar. La solución fue clonar con `core.autocrlf=false` y dejar el control igual de estricto; una prueba reproduce el caso.

La línea base de seguridad tiene 15 controles. Diez se pueden aplicar, de uno en uno y con la instrucción para deshacerlos. Los otros cinco solo se señalan: Secure Boot y BitLocker, por ejemplo, no se pueden activar sin riesgo desde un script.

## Siete gigabytes al día

La investigación más larga fue la de una memoria confirmada que crecía unos 7 GB al día sin que ningún proceso la declarara. Un muestreador recogió 771 medidas en tres arranques. La correlación no bastaba, porque todo lo que crece con el tiempo se correlaciona y hasta el servicio de copias pasaba de 0,9. Lo decidió la pendiente: un solo proceso, un componente del software de ASUS para la placa base, costaba entre 259 y 274 KB por handle en los tres arranques. La herramienta contó después las secciones de memoria que ese proceso mantenía abiertas y, al terminarlo, se liberaron 5,7 GB, el 98% de lo medido.

`Diagnostica-Vincolata.ps1` repite el mismo recorrido en otros casos. Otros documentos cuentan cómo una memoria USB averiada bloqueó durante tres días las consultas a los discos, y cómo se recuperaron sesiones de trabajo desde una instantánea de volumen.

## Lo que aún no está probado

En un portátil personal se han ejecutado el debloat y la desactivación de nueve elementos entre servicios, tareas y arranques automáticos. Esto último no liberó RAM de forma visible: con más o menos los mismos programas abiertos, había 734 MB disponibles antes y 715 después. Todavía no se ha hecho una instalación completa desde un Windows limpio, y la hora y media que indica la guía es una estimación.

La monitorización continua está escrita, pero apagada. Los scripts generan la configuración de Prometheus, Loki y Grafana e instalan los agentes; falta elegir la máquina que los alojará. Netdata fue el primer candidato y se descartó en Windows porque su plan gratuito bloquea el panel local.

Hay 71 pruebas automáticas en cuatro archivos Python, que se ejecutan antes de cada commit. Cubren la primera instalación, la preparación del puesto de trabajo y la anonimización. Los demás scripts de PowerShell se comprueban a mano, incluida la ocultación de secretos, para la que se planteó una suite de Pester que nunca se llegó a decidir.
