# G01 · Práctica de recuperación (quices cortos de bajo riesgo)

| | |
|---|---|
| **Nivel** | General |
| **Ataca** | Lo que se entendió en clase no está disponible el día del parcial |
| **Estado** | Ver `registro.json` |

## Qué es

El estudiante trae de memoria lo aprendido, sin mirar el material: un quiz de
10 minutos, dos o tres preguntas al empezar la clase, un problema resuelto «a
libro cerrado». Recuperar fortalece el recuerdo más que volver a leer. La nota
es baja o nula, para que el quiz sea práctica y no amenaza.

## Evidencia de la literatura

- Hacer una prueba deja más recuerdo a una semana que volver a estudiar
  ([Roediger y Karpicke, 2006](https://doi.org/10.1111/j.1467-9280.2006.01693.x)), y más que elaborar mapas conceptuales ([Karpicke
  y Blunt, 2011](https://doi.org/10.1126/science.1199327)).
- El metaanálisis de [Adesope, Trevisan y Sundararajan (2017)](https://doi.org/10.3102/0034654316689306) encontró que las
  pruebas de práctica superan a releer y a las demás condiciones de comparación.
- La revisión de aula de [Agarwal, Nunes y Blunt (2021)](https://doi.org/10.1007/s10648-021-09595-9) encontró beneficios
  consistentes en contextos escolares y universitarios reales.
- [Dunlosky et al. (2013)](https://doi.org/10.1177/1529100612453266) calificaron la práctica con pruebas como técnica de
  «alta utilidad».
- Guía para cursos universitarios de ciencias: [Brame y Biel (2015)](https://doi.org/10.1187/cbe.14-11-0208).

## Evidencia del curso

Los apartados que se practican muchas veces en clase con la fórmula a la vista
salen bien (95 % y 90 % en 1 a y 3 a del Parcial 3); los que exigen recordar y
combinar pasos sin apoyo caen a 30–56 %. No hay quices entre parciales: el
parcial es hoy la primera recuperación sin apoyo.

## Protocolo

1. **Cada semana**, un quiz de 10 minutos con 2 o 3 problemas cortos: uno del
   tema de la semana y uno de semanas anteriores (ver G02).
2. **Al empezar cada sesión**, 2 o 3 preguntas de recuperación de la sesión
   anterior en el formulario del curso (5 minutos).
3. Nota baja: por ejemplo, el conjunto de quices vale 10 % y se descartan los
   dos peores.
4. Retroalimentación inmediata: la solución se muestra al cerrar el quiz y se
   discute el error más frecuente (2 minutos).
5. Enseñar a estudiar así: «cierre el cuaderno, resuelva, luego compare».

## Implementación en `fundamentacion_en_fisica`

- Al inicio de cada sección de las lecciones, una actividad `individual` de
  recuperación con 2 o 3 preguntas sobre la sección anterior:
  `leccion-a-deck/scripts/nueva_actividad.py` con `"tipo": "individual"` y ceja
  «Recuerda sin mirar».
- En la skill `metodologias-activas`: añadir el tipo «recuperación» a la tabla
  «Elige el tipo según el objetivo» y a `references/protocolos.md`, y que
  `auditar_leccion.py` cuente las secciones que no empiezan con recuperación.
- En `instructions.md`: la convención de la ceja y de la posición.

## Implementación en `calificador-examenes`

- Un quiz semanal se arma con la skill `banco-examenes`:
  `python3 -B $B armar --ids "<ids>" --etiqueta quiz-sN --titulo "Quiz N" -o /tmp/banco/quiz-sN.tex`.
- Para que haya material, cada parcial nuevo deja en el banco (`tags={banco}`)
  al menos dos problemas cortos por tema.
- Opcional: un `examen.json` por quiz para que el calificador en modo
  estudiante dé la retroalimentación (ficha G08).

## Cómo saber si funcionó

- En el parcial siguiente, logro de los apartados del mismo tipo que se
  practicaron en los quices frente a los del parcial anterior
  (`resumen_apartados.py`). Meta: subir 15 puntos porcentuales en los apartados
  con logro inicial bajo el 60 %.
- Participación en los quices: meta 80 % de los estudiantes cada semana.

## Errores frecuentes

- Darle demasiado peso a la nota del quiz: vuelve la práctica en examen y
  aumenta la ansiedad.
- Preguntas de memoria literal («escriba la fórmula de…»): la recuperación debe
  pedir usar el concepto en una situación.
- No dar la solución pronto: sin retroalimentación, el error se consolida.
