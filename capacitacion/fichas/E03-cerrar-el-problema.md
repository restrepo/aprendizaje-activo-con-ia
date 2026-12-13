# E03 · Cerrar el problema: número, unidad, redondeo e interpretación

| | |
|---|---|
| **Nivel** | Específica |
| **Ataca** | Cálculos bien planteados que no llegan a la respuesta final o que la dejan sin sentido físico |
| **Estado** | Ver `registro.json` |

## Qué es

Una lista de cierre de cuatro preguntas que el estudiante se hace antes de
pasar al siguiente apartado:

1. ¿Llegué a un **número**, no a una expresión sin evaluar?
2. ¿Tiene **unidad**, y es la que se pidió (Hz, nm, cm)?
3. ¿El **redondeo tiene sentido físico** (vueltas enteras, cifras
   significativas de los datos)?
4. ¿Respondí **lo que se preguntó**, con la interpretación pedida (color de la
   luz, «sí llega», sentido de la fuerza)?

## Evidencia de la literatura

El paso de evaluar la respuesta es parte de la estrategia explícita de
resolución de problemas en grupos cooperativos ([Heller y Hollabaugh, 1992](https://doi.org/10.1119/1.17118);
[Heller, Keith y Anderson, 1992](https://doi.org/10.1119/1.17117)). No hay en este catálogo un estudio específico
de la lista de cierre.

## Evidencia del curso

Parcial 3:

- 1 b, 56 %: 2 de 7 dieron una fracción de vuelta como número mínimo de vueltas
  y 1 de 7 no evaluó la expresión.
- 3 d, 38 %: valor en metros correcto, pero conversión a nanómetros errada o
  ausente y, en 2 casos, sin el color de la luz.
- 4 de 7 dejaron sin unidad (o con unidad errada) algún resultado final.

## Protocolo

1. La lista de cierre se presenta en el capítulo 1 y se pega en la portada de
   los parciales.
2. En cada ejemplo resuelto en clase, el profesor hace en voz alta las cuatro
   preguntas antes de encerrar el resultado.
3. En las prácticas, el resultado se pide con su unidad y, cuando aplique, con
   una interpretación en una frase.

## Implementación en `fundamentacion_en_fisica`

- Prácticas numéricas (`pq-slide`): pedir el resultado con su unidad (menú de
  unidades validado) y, cuando aplique, una interpretación.
- `leccion-a-deck`: un pequeño bloque reutilizable «Antes de seguir» con las
  cuatro preguntas, para las diapositivas de ejemplo resuelto.

## Implementación en `calificador-examenes`

- `examen.json`: en las partes de resultado, criterios separados para el número
  y para la interpretación (como 1 b y 3 d del Parcial 3), y el criterio de
  redondeo en la solución (ya está: «se acepta 1591 o 1592»).
- `plantilla/examen.tex`: la lista de cierre en la portada.
- Se mantiene la regla vigente: las unidades se exigen solo en la respuesta
  final.

## Cómo saber si funcionó

- Logro de los apartados de cierre (tipo 1 b y 3 d). Meta: más de 75 %.
- Estudiantes con algún resultado final sin unidad: meta, menos de 2 de 7.

## Errores frecuentes

- Convertir la lista en un trámite al final del examen: se hace al terminar
  cada apartado.
- Penalizar las unidades intermedias, contra la regla del curso.
