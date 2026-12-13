# G06 · Corrección de exámenes y diagnóstico de errores

| | |
|---|---|
| **Nivel** | General |
| **Ataca** | El estudiante recibe la nota, mira la retroalimentación y repite el error en el parcial siguiente |
| **Estado** | Ver `registro.json` |

## Qué es

Después de cada parcial, el estudiante hace una **hoja de corrección**: para
cada apartado en que perdió puntos, clasifica el error (concepto, planteamiento,
unidades, aritmética, no terminó, no justificó), escribe la corrección y explica
qué hará distinto. Recupera una parte de los puntos perdidos (por ejemplo, la
tercera parte) si la corrección es correcta y la explicación es suya.

## Evidencia de la literatura

- Sin una intervención explícita, incluso estudiantes avanzados de física no
  aprenden de sus errores en los exámenes ([Mason y Singh, 2010](https://doi.org/10.1119/1.3318805)).
- Pedir que diagnostiquen sus errores con una guía ayuda a mejorar en
  problemas posteriores ([Yerushalmi et al., 2012](https://doi.org/10.1103/PhysRevSTPER.8.020109)).
- Las correcciones de quices con explicación escrita mejoraron el aprendizaje
  en cursos de física ([Henderson y Harper, 2009](https://doi.org/10.1119/1.3264589)).
- La retroalimentación útil responde «qué sigue» ([Hattie y Timperley, 2007](https://doi.org/10.3102/003465430298487)),
  y la información sobre la tarea y el proceso es la de mayor efecto
  ([Wisniewski, Zierer y Hattie, 2020](https://doi.org/10.3389/fpsyg.2019.03087)).

## Evidencia del curso

El calificador ya entrega, por apartado, lo que escribió el estudiante y una
frase de por qué perdió puntos. Los mismos tipos de error (unidades,
justificación, último paso) aparecen en los parciales 2 y 3: la información
llega, pero no se usa.

## Protocolo

1. El mismo día de la devolución, el estudiante abre el calificador en modo
   estudiante con las fotos de su examen (ya lo hace hoy para autoevaluarse).
2. Llena la hoja de corrección: tabla de apartados con puntos perdidos, tipo de
   error, corrección y «qué haré distinto». Plazo: una semana.
3. La entrega por el formulario del curso, como foto o PDF.
4. El profesor revisa una muestra o todas, y suma la recuperación parcial.
5. En la clase siguiente, 10 minutos sobre los dos tipos de error más
   frecuentes, con ejemplos anónimos.

## Implementación en `fundamentacion_en_fisica`

No aplica a las lecciones. Opcional: una diapositiva en el capítulo 0 que
explique la hoja de corrección y los tipos de error.

## Implementación en `calificador-examenes`

- `calificador-parcial`: en las instrucciones del modo estudiante, un paso
  final que pida al asistente producir la hoja de corrección con la tabla de
  tipos de error, **sin escribir la corrección por el estudiante** (ver G08).
- `examen.json`: un campo opcional `"tipos_error"` con la lista del curso
  (concepto, planteamiento, unidades, aritmética, no terminó, no justificó),
  para que el modo profesor clasifique cada apartado y `resumen_apartados.py`
  cuente los tipos.
- Plantilla de hoja de corrección en LaTeX en `plantilla/` (una tabla con
  `booktabs`).
- Corrección conversada: las instrucciones del modo estudiante no cierran con
  una oferta genérica de ayuda. El asistente invita a resolver juntos el examen,
  en orden, con una pregunta concreta sobre el primer error; revisa cada
  corrección del estudiante sin resolverla por él y la da por buena si la
  solución queda completa y sin errores (unidades en el resultado final, datos
  en el SI, aritmética, signos), sin exigir una redacción exacta. Al final
  muestra el puntaje orientativo antes y después. El modelo es la autoevaluación
  real de un estudiante del Parcial 3, que corrigió los cuatro problemas en una
  sola conversación.
- Páginas adicionales: el modo profesor acepta, además de las páginas impresas,
  las hojas adicionales y los respaldos donde el estudiante continuó una
  respuesta, para que lo que escribió fuera de la página no se califique con 0.

## Cómo saber si funcionó

- Frecuencia de cada tipo de error en el parcial siguiente, comparada con el
  anterior (`resumen_apartados.py` con `tipos_error`).
- Porcentaje de estudiantes que entregan la hoja. Meta: 70 %.

## Errores frecuentes

- Permitir copiar la solución publicada como «corrección»: la explicación del
  error debe ser propia.
- Recuperar todos los puntos perdidos: desincentiva prepararse para el parcial.
