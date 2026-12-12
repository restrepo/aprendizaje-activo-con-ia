# Instrucciones para Claude en este repositorio

Este repositorio tiene dos partes:

- la **presentación** «Aprender física haciendo» (`fuente/`, `index.html`), que se
  regenera con la skill `leccion-a-deck` del repositorio
  `restrepo/fundamentacion_en_fisica` (ver `README.md`);
- la **capacitación en metodologías activas** (`capacitacion/`), que es la
  fuente canónica de qué metodologías se usan en el curso y en qué estado
  están.

## Metodologías activas: reglas obligatorias

1. **El registro manda.** `capacitacion/registro.json` dice el estado de cada
   ficha. Solo se implementan las fichas en estado `aprobada`,
   `en-implementacion` o `implementada`, y solo dentro de su `alcance`.
   Para listarlas: `python3 -B capacitacion/herramientas/verificar_registro.py --aplicables`.
2. **Una propuesta no se implementa.** Si piden «aplicar las metodologías» o
   una ficha en estado `propuesta`, pregunta primero si el profesor la aprueba.
   Si la aprueba en la conversación, actualiza el registro (responsable, fecha,
   alcance) antes de tocar los otros repositorios.
3. **Se implementa en ambos repositorios**, siguiendo las secciones
   «Implementación en `fundamentacion_en_fisica`» e «Implementación en
   `calificador-examenes`» de la ficha, con las skills de cada repositorio
   (`leccion-a-deck`, `metodologias-activas`, `banco-examenes`,
   `calificador-parcial`). Al terminar, registra en `implementacion` el commit
   de cada repositorio y cambia el estado.
4. **Datos de estudiantes, nunca.** Ni nombres, ni identificaciones, ni correos,
   ni fotos, ni notas individuales en este repositorio. La evidencia se agrega
   con `capacitacion/herramientas/resumen_apartados.py`, trabajando sobre las
   notas en una carpeta fuera del repositorio.
5. **Cifras verificadas.** Toda cifra de la literatura en las fichas debe estar
   en la fuente; las referencias nuevas se verifican en OpenAlex y se añaden a
   `capacitacion/bibliografia.md`.
6. **Antes de cada commit** en `capacitacion/`, corre
   `python3 -B capacitacion/herramientas/verificar_registro.py`; debe terminar
   sin errores.

## Convenciones

- Español de Colombia y Latinoamérica («computador»), coma decimal.
- Matemáticas en LaTeX (`$…$`), con `\mathrm` para las unidades.
- Convenciones de física del curso: «ley de la fuerza», «acción y reacción»,
  $U$ para la energía potencial.
- Crédito: «Diseño de material de estudio · W. Alexander Flórez».
