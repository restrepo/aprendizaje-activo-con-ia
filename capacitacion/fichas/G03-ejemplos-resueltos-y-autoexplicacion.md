# G03 · Ejemplos resueltos con desvanecimiento y autoexplicación

| | |
|---|---|
| **Nivel** | General |
| **Ataca** | Saber la fórmula y no saber llevarla a un problema de varios pasos |
| **Estado** | Ver `registro.json` |

## Qué es

Se enseña a resolver con una secuencia que retira el apoyo poco a poco:

1. ejemplo completamente resuelto, que el estudiante **explica** paso a paso;
2. el mismo tipo de problema con uno o dos pasos en blanco;
3. el problema sin ayuda.

En cada paso el estudiante escribe por qué se hace (principio o condición), no
solo qué se hace.

## Evidencia de la literatura

- Para principiantes, estudiar ejemplos resueltos es más eficiente que resolver
  sin guía ([Atkinson et al., 2000](https://doi.org/10.3102/00346543070002181); [Kirschner, Sweller y Clark, 2006](https://doi.org/10.1207/s15326985ep4102_1)).
- Retirar los pasos de forma gradual ayuda a pasar del ejemplo al problema
  ([Renkl y Atkinson, 2003](https://doi.org/10.1207/S15326985EP3801_3)).
- Con estudiantes que ya dominan el tema, el ejemplo completo deja de ayudar
  (efecto de inversión por pericia, [Kalyuga et al., 2003](https://doi.org/10.1207/S15326985EP3801_4)): el desvanecimiento
  debe avanzar.
- Los estudiantes que se explican los ejemplos aprenden más de ellos ([Chi et al.,
  1989](https://doi.org/10.1207/s15516709cog1302_1)); inducir la autoexplicación tiene un efecto positivo en el metaanálisis
  de [Bisra et al. (2018)](https://doi.org/10.1007/s10648-018-9434-x).

## Evidencia del curso

Parcial 3: 95 % en sustituir en la fórmula dada del solenoide, pero 30 % al
escribir las fuerzas sobre la carga $q_3$ y 38 % al plantear el equilibrio. Las
soluciones del banco xsim ya son ejemplos resueltos de alta calidad, pero hoy
solo se usan como solucionario.

## Protocolo

1. En clase, después de introducir un principio, un ejemplo resuelto en la
   lección con los pasos revelados uno a uno. En cada paso, una pregunta
   rápida: «¿Por qué este paso?» (autoexplicación, 1 minuto en parejas).
2. Inmediatamente, un problema gemelo con 1 o 2 pasos en blanco (actividad
   `captura` con menús o campos).
3. De tarea o en el quiz, un problema del mismo tipo sin ayuda.
4. En el siguiente capítulo, el ejemplo resuelto se reduce: solo el plan, sin
   los cálculos.

## Implementación en `fundamentacion_en_fisica`

- Nuevo patrón de diapositiva «Ejemplo resuelto» en `leccion-a-deck`: pasos
  como fragmentos (ya existen las revelaciones paso a paso) con una casilla
  «¿Por qué?» por paso.
- Problema gemelo con pasos en blanco: actividad `captura` con `tabla` (menús
  validados con «✓ Comprobar») o `trabajo` con `<select data-ok>`, y la clave
  `justificacion`.
- `metodologias-activas`: el patrón en `references/protocolos.md` y la regla de
  que cada sección con un procedimiento nuevo tenga ejemplo → gemelo.

## Implementación en `calificador-examenes`

- Los talleres se arman desde el banco con soluciones **parciales**: el
  mecanismo `\phantom` de la plantilla ya permite ocultar partes de la
  solución. Se define en `banco-examenes` una opción para imprimir solo el
  planteamiento de la solución (por ejemplo, un entorno `planteamiento` dentro
  de `solution`) y dejar los cálculos en blanco.
- Cada problema nuevo del banco se escribe con la solución en pasos
  numerados con su justificación, para que sirva de ejemplo resuelto.

## Cómo saber si funcionó

- Apartados de planteamiento (tipo 4 a y 4 b del Parcial 3) en el parcial
  siguiente. Meta: pasar de 30–38 % a más de 55 %.
- En las capturas de los problemas gemelos, porcentaje de pasos con una razón
  correcta.

## Errores frecuentes

- Mostrar el ejemplo sin pedir la explicación: el estudiante lo lee como un
  texto más.
- No retirar el apoyo: el estudiante se acostumbra a completar plantillas.
- Ejemplos con trucos especiales: el gemelo debe tener la misma estructura.
