# G07 · Examen en dos fases

| | |
|---|---|
| **Nivel** | General |
| **Ataca** | La retroalimentación del examen llega días después, cuando ya no interesa |
| **Estado** | Ver `registro.json` |

## Qué es

El parcial se resuelve primero de forma individual (fase 1, la mayor parte del
tiempo). Inmediatamente después, grupos de tres o cuatro resuelven de nuevo
algunos problemas del mismo examen (fase 2, 20–30 minutos). La nota combina las
dos fases con mucho más peso en la individual (por ejemplo, 85 % y 15 %), y la
fase grupal no puede bajar la nota individual.

## Evidencia de la literatura

- Diseño y experiencia en cursos de física de la Universidad de Columbia
  Británica: [Wieman, Rieger y Heiner (2014)](https://doi.org/10.1119/1.4849159).
- En un estudio controlado en clase, la fase colaborativa mejoró el desempeño
  posterior en las preguntas trabajadas en grupo ([Gilley y Clarkston, 2014](https://doi.org/10.2505/4/jcst14_043_03_83)).
- [Jang et al. (2017)](https://doi.org/10.1119/1.4974744) analizaron si el estudiante aprende en la fase
  colaborativa o solo copia, en cursos de física.

## Evidencia del curso

Propuesta basada sobre todo en la literatura. Se relaciona con los apartados
conceptuales de logro bajo (2 c 21 %, 4 c 26 % en el Parcial 3), que son los
que más se benefician de la discusión.

## Protocolo

1. El examen individual dura lo habitual menos 25 minutos.
2. Se recogen las hojas individuales (o se fotografían por el formulario).
3. Fase 2 con una hoja nueva: 2 o 3 problemas o apartados del examen, sobre
   todo conceptuales y de justificación.
4. Grupos formados por el profesor, heterogéneos.
5. Nota final: máximo entre la individual y 0,85 × individual + 0,15 × grupal.

## Implementación en `fundamentacion_en_fisica`

No aplica.

## Implementación en `calificador-examenes`

- Plantilla de examen: un interruptor (por ejemplo, `\fasegrupaltrue`) que
  imprima la hoja de la fase 2 con los problemas marcados con una etiqueta
  xsim (`tags={parcialN,fase2}`), verificando que la selección por etiqueta del
  examen siga funcionando.
- `examen.json`: un bloque `"fase2"` con sus partes, su rúbrica y el peso, para
  que el calificador combine las dos notas con la regla del máximo.

## Cómo saber si funcionó

- En el parcial siguiente o en el final, logro de las preguntas del mismo tipo
  que las de la fase 2 frente a las que no se trabajaron en grupo.
- Encuesta breve: percepción de utilidad y de justicia.

## Errores frecuentes

- Usar en la fase 2 problemas solo numéricos: el grupo se divide el trabajo y
  no discute.
- Peso grupal alto: premia al grupo y no al aprendizaje individual.
