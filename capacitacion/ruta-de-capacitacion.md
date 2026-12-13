# Ruta de capacitación para profesores

Cuatro sesiones de 2 horas, pensadas para un grupo de 6 a 20 profesores de
cursos de primer semestre (física, álgebra, trigonometría, cálculo). Cada
sesión **usa con los profesores las mismas metodologías que se proponen para
los estudiantes**: el profesor vive la clase activa antes de diseñarla.

Material previo para todas las sesiones: [fundamentos](fundamentos.md) y
[evidencia del curso](evidencia-del-curso.md).

## Sesión 1 · Por qué cambiar: evidencia y sensación de aprender

| Minutos | Actividad | Metodología que se modela |
|---|---|---|
| 0–10 | Tres preguntas de recuperación sobre la lectura previa, en un formulario | G01 |
| 10–30 | Pregunta de pares: «¿qué técnica deja más recuerdo a una semana: releer el capítulo o hacer una prueba sin mirar?». Voto, discusión, segundo voto | G04 |
| 30–60 | Lectura guiada de [Deslauriers et al. (2019)](https://doi.org/10.1073/pnas.1821936116) y [Freeman et al. (2014)](https://doi.org/10.1073/pnas.1319030111): qué midieron y qué no | — |
| 60–90 | En grupos: con los datos de [evidencia del curso](evidencia-del-curso.md), clasificar los apartados por tipo de tarea y explicar dónde se pierden los puntos | E02 (justificar con principio, condición y conclusión) |
| 90–115 | Puesta en común y elección de 2 fichas que cada profesor quisiera probar | — |
| 115–120 | Papel de un minuto: lo más importante y lo más confuso | G09 |

**Producto:** cada profesor elige dos fichas candidatas para su curso.

## Sesión 2 · Diseñar actividades para la clase

| Minutos | Actividad | Metodología que se modela |
|---|---|---|
| 0–10 | Recuperación: tres preguntas de la sesión 1, una de ellas intercalada con la lectura previa | G01, G02 |
| 10–40 | Demostración en vivo de una lección del repositorio con una actividad `pares` y una `individual` de predicción, desde la vista del estudiante y la del profesor (`?profesor`) | G04, G05 |
| 40–80 | Cada profesor escribe una pregunta conceptual para su curso: un concepto, cuatro opciones con errores reales, notas con el error de cada distractor | G04 |
| 80–110 | Revisión entre pares de las preguntas con la lista de chequeo de `metodologias-activas` | G04 |
| 110–120 | Papel de un minuto | G09 |

**Producto:** una pregunta conceptual revisada por profesor, lista para
convertirse en actividad con `nueva_actividad.py`.

## Sesión 3 · Práctica que se transfiere al examen

| Minutos | Actividad | Metodología que se modela |
|---|---|---|
| 0–10 | Recuperación intercalada de las sesiones 1 y 2 | G01, G02 |
| 10–40 | Ejemplo resuelto con desvanecimiento: un problema del Parcial 3 (punto de fuerza nula) presentado completo, luego un gemelo con pasos en blanco | G03, E04 |
| 40–70 | Cada profesor diseña la tabla de interacciones o la lista de cierre de un problema de su curso | E03, E04 |
| 70–100 | Armar un quiz semanal con el banco (`banco-examenes`, `armar --ids`), con un problema intercalado | G01, G02 |
| 100–120 | Simulacro: los profesores resuelven el quiz en 10 minutos, con la estrategia de examen | E05 |

**Producto:** un quiz de 10 minutos con un problema intercalado y su rúbrica.

## Sesión 4 · Evaluar para aprender, y la IA

| Minutos | Actividad | Metodología que se modela |
|---|---|---|
| 0–40 | Examen en dos fases: el quiz de la sesión 3, primero solo (15 min) y luego en grupo (15 min) | G07 |
| 40–70 | Calificador en modo profesor y modo estudiante con un examen de ejemplo; discusión de [Kestin et al. (2025)](https://doi.org/10.1038/s41598-025-97652-6) y [Bastani et al. (2025)](https://doi.org/10.1073/pnas.2422633122) | G08 |
| 70–95 | Hoja de corrección: cada profesor diagnostica los errores de un examen anónimo de ejemplo con la lista de tipos de error | G06 |
| 95–115 | Propuesta: cada profesor escribe, con la [plantilla](fichas/PLANTILLA.md), una ficha específica para su curso o la decisión de aprobar una ficha existente | — |
| 115–120 | Cierre: qué se medirá y cuándo | — |

**Producto:** una ficha propuesta o aprobada por profesor, con su métrica.

## Después de la capacitación

- Cada ficha aprobada se registra en [`registro.json`](registro.json) siguiendo
  el [ciclo de aprobación](ciclo-de-aprobacion.md).
- A mitad del semestre, una sesión de 1 hora para revisar los primeros datos
  (`resumen_apartados.py`, `analizar_pruebas.py`).
- Al final del semestre, actualizar la [evidencia del curso](evidencia-del-curso.md)
  y decidir qué fichas se mantienen, se ajustan o se descartan.

## Para profesores de álgebra y trigonometría

Las fichas generales se aplican sin cambios. Las específicas tienen
equivalentes directos:

| Ficha del curso de física | Equivalente en álgebra y trigonometría |
|---|---|
| E01 Unidades y potencias de diez | Leyes de exponentes y conversión grados ↔ radianes |
| E02 Justificación escrita | Justificar cada paso algebraico con la propiedad que lo permite |
| E03 Cerrar el problema | Verificar la solución en la ecuación original y descartar las extrañas |
| E04 De la fórmula a la situación | Del enunciado al modelo: variables, unidades y dominio |
| E05 Tiempo y entrega | Igual |
| E06 Razonamiento de escala | «¿Qué pasa con la gráfica si cambia el parámetro?» |
