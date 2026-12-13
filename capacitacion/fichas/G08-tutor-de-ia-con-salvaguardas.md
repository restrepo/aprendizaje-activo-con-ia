# G08 · Tutor de IA con salvaguardas

| | |
|---|---|
| **Nivel** | General |
| **Ataca** | Usar la IA para obtener la solución en lugar de aprender a resolver |
| **Estado** | Ver `registro.json` |

## Qué es

Toda ayuda de IA del curso (calificador en modo estudiante, asistentes para
talleres) sigue tres reglas: **pide primero el intento del estudiante**,
**orienta con preguntas y pistas en lugar de resolver**, y **cierra con un
problema gemelo que el estudiante resuelve sin ayuda**.

## Evidencia de la literatura

- Un tutor de IA diseñado con los principios de la clase activa produjo más
  aprendizaje, en menos tiempo, que la clase activa misma, en un ensayo
  controlado en un curso de física ([Kestin et al., 2025](https://doi.org/10.1038/s41598-025-97652-6)).
- Con acceso libre a GPT-4, estudiantes de matemáticas mejoraron mientras lo
  usaban y rindieron un 17 % menos al quitarles el acceso que quienes nunca lo
  tuvieron; un tutor con salvaguardas mitigó en buena parte ese daño ([Bastani
  et al., 2025](https://doi.org/10.1073/pnas.2422633122)).

## Evidencia del curso

Los estudiantes ya usan el modo estudiante del calificador con Claude, Gemini o
ChatGPT para autoevaluarse después del examen. Las instrucciones actuales
califican y explican, pero no piden un intento nuevo ni un problema gemelo.

## Protocolo

1. Antes de mostrar la solución de un apartado, el asistente pregunta qué
   intentó el estudiante y en qué paso se detuvo.
2. Pistas en escalera: pregunta orientadora → principio que aplica → primer
   paso. Nunca la solución completa en la primera respuesta.
3. Al terminar un apartado, un problema gemelo (mismos principios, otros
   datos) para resolver sin ayuda; el asistente solo verifica.
4. Al final, un resumen de los tipos de error para la hoja de corrección (G06).

## Implementación en `fundamentacion_en_fisica`

- Si se agrega un asistente a las lecciones (por ejemplo, el botón «Pregúntale
  a Claude» en una práctica), sus instrucciones deben incluir estas reglas.
  Registrar la convención en `instructions.md`.

## Implementación en `calificador-examenes`

- `calificador-parcial`, plantilla del modo estudiante
  (`assets/plantilla.html`): añadir las reglas 1–4 a las instrucciones que
  copia el estudiante, para Claude, Gemini y ChatGPT.
- `scripts/construir.py`: generar el problema gemelo de cada parte a partir de
  `examen.json` (campo opcional `"gemelo"` con enunciado y respuesta), para que
  el asistente no lo invente.
- `scripts/verificar.py`: comprobar que las instrucciones generadas contienen
  las reglas.

## Cómo saber si funcionó

- En las conversaciones compartidas voluntariamente, porcentaje de apartados
  en que el estudiante resolvió el gemelo sin ayuda.
- Logro en el parcial siguiente de quienes usaron el modo estudiante frente a
  quienes no (con cautela: no es un experimento aleatorio).

## Errores frecuentes

- Instrucciones que el estudiante puede saltarse con «dame la respuesta»: las
  reglas deben decir qué hacer en ese caso.
- Problemas gemelos inventados por el asistente con errores: mejor escritos
  por el profesor en `examen.json`.
