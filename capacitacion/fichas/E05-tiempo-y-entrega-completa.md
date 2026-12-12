# E05 · Gestión del tiempo y entrega completa del examen

| | |
|---|---|
| **Nivel** | Específica |
| **Ataca** | Últimos apartados en blanco y páginas del examen que no llegan por el formulario |
| **Estado** | Ver `registro.json` |

## Qué es

Dos rutinas cortas:

1. **Estrategia de examen:** leer todo el examen en los primeros 3 minutos,
   empezar por lo que se sabe, asignar el tiempo según los puntos y dejar 10
   minutos para revisar con la lista de cierre (E03).
2. **Entrega completa:** escribir solo en el frente de las hojas o marcar
   «continúa en la página N» y fotografiar esa cara; antes de enviar el
   formulario, contar las fotos.

## Evidencia de la literatura

Propuesta basada en la experiencia del curso. Se apoya en la práctica de
recuperación con tiempo (G01) y en la transparencia sobre lo que exige el
examen (G09).

## Evidencia del curso

Parcial 3:

- 2 d en blanco en 6 de 7 exámenes; 2 c con cero en 5 de 7; el problema 4 con
  cero o casi cero en 3 de 7.
- En 2 exámenes, las continuaciones escritas en el respaldo de la hoja no se
  fotografiaron y esos apartados se calificaron con cero, pendientes de revisar
  en papel.

## Protocolo

1. Antes del primer parcial, un simulacro de 30 minutos con un examen corto del
   banco, con tiempo controlado.
2. En la portada de cada parcial, la estrategia en cuatro líneas y el tiempo
   sugerido por problema.
3. El formulario de entrega pide confirmar «Subí todas las páginas, incluidas
   las continuaciones» y el número de fotos.
4. El profesor anuncia en voz alta el tiempo restante a la mitad y 15 minutos
   antes del final.

## Implementación en `fundamentacion_en_fisica`

No aplica a las lecciones.

## Implementación en `calificador-examenes`

- `plantilla/examen.tex`: recuadro de estrategia y de entrega en la portada, y
  el tiempo sugerido junto a los puntos de cada problema (por ejemplo, un campo
  `minutos` en el entorno `exercise`).
- `banco-examenes`: un comando o una receta para armar el simulacro corto.
- Calificador, modo profesor: ya anota las páginas que dicen «continúa»; añadir
  un aviso al profesor y al estudiante cuando falte una página.
- Formulario del curso: las dos preguntas de confirmación (lo cambia el
  profesor en Google Forms).

## Cómo saber si funcionó

- Apartados en blanco por examen en el parcial siguiente. Meta: la mitad que en
  el Parcial 3.
- Exámenes con páginas faltantes: meta, cero.

## Errores frecuentes

- Exámenes demasiado largos para el tiempo: si más de la mitad del grupo deja en
  blanco el último problema, el problema es el examen, no el estudiante.
- Ordenar los problemas de difícil a fácil.
