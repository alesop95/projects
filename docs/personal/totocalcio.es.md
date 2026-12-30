# totocalcio

Brief de investigación, aún sin código, para un dataset histórico del Totocalcio.

- **Repositorio**: [alesop95/totocalcio](https://github.com/alesop95/totocalcio)
- **Tecnologías**: ninguna todavía: brief de investigación sin código
- **Periodo**: 06/2026, en pausa

Una idea puesta por escrito en junio de 2026 y dejada ahí. No hay código ni dataset: hay un documento que ordena unos apuntes sobre el Totocalcio, la quiniela italiana, y dice qué habría que construir para comprobarlos con números. No hace pronósticos, y nada de lo que sigue sirve para ganar.

## La pregunta

Quien juega un sistema parte de todas las columnas posibles y elimina una parte poniendo condiciones, por ejemplo un mínimo de empates. Los programas que he mirado lo hacen con grupos AND y OR y dicen cuántas columnas quedan. El gratuito que tomé como referencia no muestra cuáles, ni con qué frecuencia se ha cumplido de verdad la condición.

El documento pide poner juntas las dos medidas: cuántas columnas recorta una condición y en qué porcentaje de los concursos pasados se cumplía. Si una condición conserva el 40% de las columnas y se cumple el 40% de las veces, ha reducido el gasto y la probabilidad en la misma medida, y no ha dado ninguna ventaja. Es la primera comparación que habría que hacer con cada idea de los apuntes.

## Con qué partidos se puede contar

En las fórmulas actuales una parte de los partidos es igual para todos y el resto lo elige el jugador. Una estadística sobre la columna entera mezclaría por tanto boletos distintos: solo tiene sentido sobre los partidos comunes.

| Fórmula | Partidos comunes | A elegir | Combinaciones en los comunes |
|---|---|---|---|
| 13 | 8 | 5 | 6.561 |
| 11 | 7 | 4 | 2.187 |
| 9 | 6 | 3 | 729 |
| Clásico de 14 | 14 | ninguno | 4.782.969 |

Los boletines oficiales están disponibles desde enero de 2022, más o menos uno por semana. Son unos pocos cientos de concursos frente a miles de combinaciones: la frecuencia de una columna concreta no dice nada, y solo se pueden estudiar propiedades agregadas, como el número de empates o la suma de los signos.

```mermaid
flowchart TD
  B["Boletines oficiales desde 2022"] -.-> D["Dataset de concursos, previsto"]
  D -.-> S["Estadística de partidos comunes, prevista"]
  C["Condición elegida"] -.-> T["Columnas recortadas, previsto"]
  C -.-> S
  S -.-> K["Recorte frente a frecuencia, previsto"]
  T -.-> K
  K -.-> V["Vista de las columnas restantes, prevista"]
```

## Dónde se quedó

Antes del esquema del dataset, que es el primer paso. Siguen abiertos otros dos puntos del documento: entender algunos métodos en Excel que fuentes externas citan sin explicarlos y comprobar si el boleto clásico de 14 se puede jugar todavía. Desde entonces en el repositorio solo han cambiado las herramientas de trabajo.
