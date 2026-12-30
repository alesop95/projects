# template-claude-developing

Sistema de memoria, documentación y control de versiones para proyectos con Claude Code y Codex.

- **Repositorio**: [alesop95/template-claude-developing](https://github.com/alesop95/template-claude-developing)
- **Tecnologías**: Claude Code, Codex, Markdown, Python, PowerShell, shell POSIX
- **Periodo**: 06/2026 - en curso

Un agente como Claude Code o Codex lo olvida todo cuando se cierra la sesión. Esta plantilla guarda en el repositorio del proyecto lo necesario para volver a empezar: el estado, las decisiones, las fichas técnicas y las reglas de trabajo. Se instala en la carpeta `.claude` con uno de dos prompts, uno para proyectos nuevos y otro para los que ya tienen código e historia en git. Nació en junio de 2026 y la usan unos cuarenta repositorios, míos y de trabajo, entre ellos la mayor parte de los que se describen en este sitio.

## Una ficha sabe cuándo ha envejecido

Los agentes escriben mucha documentación y nadie la relee. Por eso cada ficha técnica lleva dos datos en la cabecera: el commit con el que se verificó y las rutas del código que describe. `verifica-schede.py` pregunta a git solo por esas rutas y dice qué fichas han quedado atrás; después, la skill `sync-context` propone cambiar únicamente la sección afectada. Regenerarlo todo habría sido más sencillo, pero habría borrado las correcciones hechas a mano y producido diffs que nadie lee.

La comparación tiene cinco puntos ciegos, enumerados en la propia skill. El más traicionero es una ficha que ya estaba mal cuando se ancló: ningún cambio posterior la delatará, y hay que releerla frente al código.

```mermaid
flowchart TD
  T["Plantilla y su<br/>historia git"] --> A["allinea-dal-template.py"]
  A --> V{"¿La fusión pierde o duplica líneas?"}
  V -->|"no"| P[".claude del proyecto"]
  V -->|"sí, con líneas propias"| M["Conflicto, se<br/>decide a mano"]
  M --> P
  P --> CC["Claude Code"]
  P --> K["codex-parita.py"]
  K --> CX["Codex"]
  P --> S["Fichas ancladas<br/>a un commit"]
  G["Código del proyecto"] --> W["verifica-schede.py"]
  S --> W
  P --> L["Registro de lecciones"]
  L -->|"doble filtro"| T
```

## Actualizar treinta copias sin pisarlas

Los proyectos reciben archivos y no una dependencia, así que siguen siendo legibles y funcionan aunque la plantilla desaparezca. A cambio, cualquier copia puede haberse retocado sobre la marcha. `allinea-dal-template.py` busca la huella del archivo local en la historia git de la plantilla. Si aparece, la copia es una versión antigua intacta y se actualiza. Si no, alguien la modificó y hace falta una fusión a tres bandas cuya base hay que adivinar.

En septiembre de 2026, una pasada por treinta y cinco proyectos duplicó un párrafo en dos de ellos y perdió una corrección en un tercero, todos declarados fusiones limpias. La base elegida era la versión más parecida, y fallaba en dos direcciones: si era demasiado reciente, ocultaba una corrección; si era demasiado antigua, añadía otra que ya estaba. En esos archivos ninguna otra versión histórica daba un resultado correcto, y el antepasado verdadero no se puede observar. Ahora la herramienta cuenta las líneas que el resultado pierde y las que duplica, y prueba las demás bases. Si ninguna pasa, toma la versión nueva cuando la copia no tiene líneas propias y, si las tiene, declara el conflicto. Al volver a medir los treinta y cinco proyectos, 49 archivos de nueve de ellos cambiaron de clasificación.

## Una regla sin control es una esperanza

Es el título de una sección del estándar, nacida cuando en una sola semana tres problemas distintos llevaron a la misma conclusión. Uno era una regla sobre la documentación escrita, reiterada y recordada otra vez, sin efecto. Cuando incumplir una regla sale caro y no hace ruido, una herramienta la comprueba al cerrar el trabajo. También los controles se prueban, volviendo a introducir el defecto. Así se descubrió que dos de los cinco controles previos al commit terminaban siempre con código cero, incluso mientras enumeraban los archivos que había que corregir.

Los commits y los push los confirma siempre una persona, que lanza `chiudi`, lee la lista de archivos y el mensaje, y responde.

## Lo que cuesta cada instrucción

Las reglas que se cargan en cada arranque ocupan contexto antes de escribir una palabra, y cuantas más hay, menos se sigue cada una. La plantilla tiene por eso un tope de 100.000 caracteres por proyecto y de 15.000 por regla; a 29 de diciembre de 2026 usa 81.372. Cuando en octubre llegó a 95.226, la solución fue separar la prescripción del caso que la había originado: la primera se carga siempre, el segundo está en un archivo que solo se abre para discutir la regla. Las normas que valen en ciertas situaciones pasaron a ser skills, 22 en total, que el agente abre cuando la situación se presenta. Las capacidades opcionales, desde la anonimización hasta la transcripción de audio, están en un catálogo de 113 entradas y se activan por proyecto.

## Límites

Claude Code y Codex leen la misma fuente, y una matriz de 29 funciones declara el mecanismo y la prueba de cada uno. Quedan dos diferencias: Codex solo ejecuta un hook nuevo cuando una persona lo aprueba, y su modo no interactivo no activa la limpieza de fin de sesión.

Las pruebas se ejecutan en GitHub Actions, en Ubuntu y en Windows, con cada push. Hasta diciembre la parte de Linux se lanzaba a mano, y las cuatro primeras ejecuciones automáticas fallaron. Falta, en cambio, una medida del mismo trabajo hecho con y sin el sistema: que compense lo digo por la experiencia de usarlo, en proyectos míos. Y lo que más deprisa ha crecido es la propia plantilla, cuyo README pasa ya de los 130.000 caracteres.
