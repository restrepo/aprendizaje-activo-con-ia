# G02 · Práctica espaciada e intercalada

| | |
|---|---|
| **Nivel** | General |
| **Ataca** | El estudiante elige el método por el capítulo, no por la situación, y olvida lo de capítulos anteriores |
| **Estado** | Ver `registro.json` |

## Qué es

- **Espaciar:** volver sobre un tema varias veces, con días o semanas de
  separación, en lugar de practicarlo todo de una vez.
- **Intercalar:** mezclar en la misma práctica problemas que piden principios
  distintos, para que el estudiante tenga que decidir cuál usar.

## Evidencia de la literatura

- La práctica distribuida produce más retención que la concentrada ([Cepeda et
  al., 2006](https://doi.org/10.1037/0033-2909.132.3.354)) y es una de las dos técnicas de «alta utilidad» de [Dunlosky et al.
  (2013)](https://doi.org/10.1177/1529100612453266).
- Mezclar problemas de matemáticas de distintos tipos mejoró el desempeño en
  la prueba posterior frente a la práctica en bloque ([Rohrer y Taylor, 2007](https://doi.org/10.1007/s11251-007-9015-8)).
- Reaprender varias veces hasta un criterio mejoró el rendimiento en exámenes
  de un curso y la retención a largo plazo ([Rawson, Dunlosky y Sciartelli,
  2013](https://doi.org/10.1007/s10648-013-9240-4)).

## Evidencia del curso

El Parcial 3 incluye un problema de conservación de la energía (montaña rusa
eléctrica) con la misma estructura que la montaña rusa del Parcial 2, pero con
la fuerza eléctrica en lugar del peso. Fue uno de los dos problemas con menor
logro (35 %; 2 a 55 %, 2 b 49 %, 2 c 21 %, 2 d 5 %): el método de energía,
practicado en el capítulo anterior, no se transfirió con facilidad al nuevo
contexto.

## Protocolo

1. Cada quiz (G01) y cada taller lleva al menos un problema de un capítulo
   anterior, elegido para que el principio no sea obvio por el título.
2. Los talleres de repaso antes de cada parcial mezclan problemas de varios
   capítulos, sin decir cuál es de cuál.
3. Cada parcial incluye un problema acumulativo (por ejemplo, energía en el
   Parcial 3) y se anuncia así desde el primer día.
4. Primera pregunta en los problemas mezclados: «¿Qué principio usaría y por
   qué?», antes de calcular.

## Implementación en `fundamentacion_en_fisica`

- Al final de cada capítulo, en la práctica de la lección, al menos una
  pregunta de un capítulo anterior, marcada en las notas del expositor como
  «Intercalada: capítulo N».
- En la skill `metodologias-activas`: que `auditar_leccion.py` informe cuántas
  preguntas de práctica remiten a capítulos anteriores (por la marca en las
  notas).

## Implementación en `calificador-examenes`

- `banco-examenes`: los talleres y quices se arman con `armar --ids` tomando
  problemas de varios `examenes/*/examen.tex`; la tabla de `listar` ya da el
  examen de origen de cada problema.
- Plantilla de examen (`plantilla/examen.tex`): una línea en las instrucciones
  que diga que el examen incluye un problema de capítulos anteriores.
- En `examen.json`, el problema acumulativo se marca con un campo
  `"acumulativo": true`, para separarlo en el análisis.

## Cómo saber si funcionó

- Logro del problema acumulativo frente al logro del mismo principio en el
  parcial donde se enseñó. Meta: que no baje más de 10 puntos porcentuales.
- En los apartados «¿qué principio usaría?», porcentaje de elecciones
  correctas.

## Errores frecuentes

- Intercalar demasiado pronto, antes de que el estudiante conozca cada
  principio por separado: primero bloques cortos, luego mezcla.
- Problemas acumulativos que repiten literalmente uno del parcial anterior: se
  mide memoria del ejercicio, no transferencia.
