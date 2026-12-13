# G09 · Estructura del curso y transparencia

| | |
|---|---|
| **Nivel** | General |
| **Ataca** | «Siento que no aprendo» en la clase activa, estudio pasivo (releer, subrayar) y expectativas poco claras de lo que exige el examen |
| **Estado** | Ver `registro.json` |

## Qué es

Explicar desde el primer día cómo funciona el curso y por qué, qué se evalúa y
cómo estudiar; dar estructura semanal (preparación antes de clase, práctica
frecuente) y mostrarle al grupo su propio avance.

## Evidencia de la literatura

- En la clase activa, los estudiantes aprenden más y sienten que aprenden
  menos ([Deslauriers et al., 2019](https://doi.org/10.1073/pnas.1821936116)); explicarlo reduce la resistencia.
- Más estructura en el curso mejora el rendimiento y reduce brechas ([Freeman,
  Haak y Wenderoth, 2011](https://doi.org/10.1187/cbe.10-08-0105); [Haak et al., 2011](https://doi.org/10.1126/science.1204820); [Eddy y Hogan, 2014](https://doi.org/10.1187/cbe.14-03-0050)).
- Las técnicas de estudio más usadas por los estudiantes son de baja utilidad;
  las de alta utilidad son la práctica con pruebas y la distribuida ([Dunlosky
  et al., 2013](https://doi.org/10.1177/1529100612453266)).
- Una intervención breve sobre pertenencia social mejoró resultados académicos
  de estudiantes de grupos minoritarios ([Walton y Cohen, 2011](https://doi.org/10.1126/science.1198364)); en el contexto
  del curso se traduce en normalizar la dificultad del primer semestre.

## Evidencia del curso

Los apartados de justificación y de cierre se pierden aunque el examen los pide
de forma explícita: la expectativa no está clara para los estudiantes. La base
documental del proyecto ya tiene un guion de 5 minutos para el primer día.

## Protocolo

1. Primer día: guion de 5 minutos (por qué la clase es activa, qué es aprender,
   cómo se evalúa, qué es una buena justificación).
2. Cada parcial publica antes los criterios de la rúbrica por tipo de apartado
   (cálculo, justificación, cierre), con un ejemplo de respuesta completa.
3. Una guía de una página: «cómo estudiar para este curso» (recuperación,
   espaciado, problemas sin mirar la solución, hoja de corrección).
4. Después de cada prueba de salida, mostrar al grupo su ganancia.

## Implementación en `fundamentacion_en_fisica`

- Lección del capítulo 0: dos diapositivas «Cómo funciona este curso» y «Cómo
  estudiar», con una actividad `individual` («¿Qué técnica deja más recuerdo a
  una semana: releer o hacer una prueba?»).
- `README.md` e `index.html`: enlace a la guía de estudio.

## Implementación en `calificador-examenes`

- `plantilla/examen.tex`: en la portada, los criterios generales (unidades solo
  en el resultado final, justificación con principio, condición y conclusión).
- El modo estudiante del calificador muestra el puntaje por tipo de apartado,
  para que el estudiante vea dónde pierde puntos.

## Cómo saber si funcionó

- Encuesta corta al inicio y al final sobre técnicas de estudio (por ejemplo,
  porcentaje que dice estudiar haciendo problemas sin mirar la solución).
- Logro de los apartados de justificación y cierre.

## Errores frecuentes

- Explicar una vez y no volver: el guion se repite brevemente antes de cada
  parcial.
- Prometer resultados en lugar de mostrar los del propio grupo.
