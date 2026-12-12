# Aprender física haciendo · Aprendizaje activo con IA

Presentación de 20 minutos, en español, sobre la tecnología del curso
**Fundamentación en Física** (302133, Universidad de Antioquia). Está dirigida a
directivos que evalúan llevar un sistema parecido a otros cursos de primer
semestre, por ejemplo álgebra y trigonometría.

**Verla:** <https://restrepo.github.io/aprendizaje-activo-con-ia/>
· Con notas del expositor: <https://restrepo.github.io/aprendizaje-activo-con-ia/?profesor>
(tecla **N**; «↗ Ventana aparte» las abre en otra pantalla).

## Contenido (21 diapositivas)

| Sección | Diapositivas |
|---|---|
| Inicio | Portada; el semestre en cifras |
| La tecnología | De las notas de clase a la lección (skill `leccion-a-deck`); cuatro capítulos, cuatro lecciones |
| Aprendizaje activo | La evidencia, con una pregunta para el público; votar, discutir, volver a votar; tres tipos de actividad con formularios de Google; la experiencia de los estudiantes |
| Calidad | Fórmulas en LaTeX, ventanas de símbolos y siglas, control de calidad automático |
| Evaluación | Banco de problemas en xsim; las fotos del examen llegan por un formulario de Google y Claude las lee desde Drive; el calificador con modo profesor y modo estudiante; ¿califica como el profesor?; autoevaluación con Claude, Gemini o ChatGPT; un estudiante corrige su tercer parcial con la IA, que pregunta en vez de dar la respuesta |
| Mejora continua | Dónde se pierden los puntos en los exámenes; de cada error, una ficha de capacitación que se aprueba y se mide; las tres primeras fichas, ya en el curso |
| Propuesta | Álgebra y trigonometría, con un explorador del círculo unitario; un kit para replicarlo; enlaces y códigos QR |

Las capturas son de las lecciones y el calificador reales. No contienen datos de estudiantes.

## Capacitación en metodologías activas

La carpeta [`capacitacion/`](capacitacion/README.md) tiene el material de
formación para profesores: fundamentos de la investigación educativa, la
evidencia de los parciales del curso (agregada, sin datos personales), un
catálogo de 15 metodologías generales y específicas con su implementación en
los repositorios de lecciones y de exámenes, el registro de aprobación y una
ruta de cuatro sesiones de taller.

## Estructura

| Ruta | Qué es |
|---|---|
| `fuente/leccion-fuente.html` | Fuente editable de la presentación. |
| `fuente/img/` | Capturas en WebP. Se incrustan al construir. |
| `_ds/fundamentacion/` | Sistema de diseño del curso. |
| `index.html` | **Generado**: un solo archivo autocontenido, que funciona sin internet. |
| `capacitacion/` | Capacitación en metodologías activas: fichas, registro de aprobación, evidencia del curso y herramientas. |
| `CLAUDE.md` | Reglas para trabajar con Claude: solo se implementan las metodologías aprobadas en el registro. |

## Regenerar

Con la skill `leccion-a-deck` del repositorio
[`restrepo/fundamentacion_en_fisica`](https://github.com/restrepo/fundamentacion_en_fisica):

```bash
K=../fundamentacion_en_fisica/claude-kit/skills/leccion-a-deck
python3 -B $K/scripts/build_html.py fuente/leccion-fuente.html --ds _ds/fundamentacion --out index.html
python3 -B $K/scripts/verificar_html.py index.html /tmp/caps
```

## Repositorios relacionados

- Lecciones interactivas y skills: [`restrepo/fundamentacion_en_fisica`](https://github.com/restrepo/fundamentacion_en_fisica)
- Exámenes, banco de problemas y calificador: [`restrepo/calificador-examenes`](https://github.com/restrepo/calificador-examenes)
- Plantilla de examen en xsim (Overleaf): [`restrepo/exam_template`](https://github.com/restrepo/exam_template)

Diseño de material de estudio · W. Alexander Flórez
