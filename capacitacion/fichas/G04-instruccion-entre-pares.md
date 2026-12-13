# G04 · Instrucción entre pares

| | |
|---|---|
| **Nivel** | General |
| **Ataca** | Ideas previas conceptuales que la exposición no cambia |
| **Estado** | Ver `registro.json` (implementada antes de crear este registro) |

## Qué es

Pregunta conceptual de selección múltiple → voto individual → discusión en
parejas → segundo voto → explicación. Si en el primer voto acierta entre el 35
y el 70 % del grupo, la discusión es la que enseña; por debajo, hay que
reexplicar antes de discutir; por encima, basta una explicación breve.

## Evidencia de la literatura

- Diez años de resultados en Harvard: [Crouch y Mazur (2001)](https://doi.org/10.1119/1.1374249); en universidades
  de dos años: [Lasry, Mazur y Watkins (2008)](https://doi.org/10.1119/1.2978182).
- La discusión entre pares mejora el desempeño incluso en una pregunta nueva
  que nadie del par sabía responder ([Smith et al., 2009](https://doi.org/10.1126/science.1165919)).
- Revisión de implementación: [Vickrey et al. (2015)](https://doi.org/10.1187/cbe.14-11-0198).

## Evidencia del curso

Parcial 2: «el más grande empuja más» en acción y reacción. Existe la
actividad `ac-carro-camion` (capítulo 3) y otras actividades `pares` en los
capítulos 3 y 4.

## Protocolo

El de la skill `metodologias-activas` (`references/protocolos.md`): 1 minuto
para pensar, voto, 2–3 minutos de discusión, segundo voto, explicación del
profesor sobre por qué cada distractor es tentador.

## Implementación en `fundamentacion_en_fisica`

Ya implementada: tipo `pares` en `leccion-a-deck/scripts/nueva_actividad.py`,
formulario de votación, notas del expositor con la respuesta y el error de cada
distractor, auditoría con `auditar_leccion.py`.

Pendiente, si se aprueba una revisión:

- Registrar el porcentaje del primer voto en las notas del expositor después de
  cada clase, para aplicar la regla del 35–70 % el semestre siguiente.

## Implementación en `calificador-examenes`

- Cada parcial incluye al menos una pregunta conceptual que mida la misma idea
  de una actividad `pares` en otro contexto (lista de chequeo de la skill).
  En `examen.json`, el campo `"actividad": "ac-…"` en esa parte permite cruzar
  la actividad con el resultado del examen.

## Cómo saber si funcionó

- Ganancia entre el primer y el segundo voto en el formulario.
- Pruebas de entrada y salida (`analizar_pruebas.py`): $\langle g\rangle \ge 0{,}4$ y
  distractores de la idea previa por debajo del 20 % en la salida.
- Logro de la pregunta del parcial asociada a la actividad.

## Errores frecuentes

- Preguntas de cálculo disfrazadas de conceptuales.
- Discutir sin votar primero: el estudiante no se compromete con una respuesta.
- Explicar la respuesta correcta sin explicar por qué los distractores atraen.
