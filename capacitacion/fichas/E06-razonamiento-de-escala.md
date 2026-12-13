# E06 · Razonamiento de escala: «¿qué pasa si…?»

| | |
|---|---|
| **Nivel** | Específica |
| **Ataca** | Apartados que cambian un parámetro (la masa, el signo de una carga) y preguntan cómo cambia el resultado |
| **Estado** | Ver `registro.json` |

## Qué es

Responder «¿qué pasa si…?» desde la expresión simbólica, sin recalcular todo:

1. Escribir el resultado en forma simbólica ($v_B = \sqrt{2qEy_A/m}$).
2. Ver de qué parámetros depende y cómo (proporcional, inverso, raíz).
3. Concluir el factor de cambio ($m \to 2m \Rightarrow v_B \to v_B/\sqrt{2}$),
   o que no cambia porque el parámetro se cancela ($q_3$ en el punto de fuerza
   nula).
4. Comparar con el caso conocido: con el peso, la masa se cancela; con la
   fuerza eléctrica, no.

## Evidencia de la literatura

- Trabajar con expresiones simbólicas antes de sustituir y analizar casos
  límite es parte de la modelación ([Hestenes, 1987](https://doi.org/10.1119/1.15129); [Brewe, 2008](https://doi.org/10.1119/1.2983148)) y de ISLE
  ([Etkina y Van Heuvelen, 2007](https://doi.org/10.1119/RevPERv1.1.1)).
- La predicción antes de manipular un explorador (G05) es la forma de
  practicarlo en clase.

## Evidencia del curso

Parcial 3:

- 2 d (doble masa en la montaña rusa eléctrica), 5 %: 6 de 7 en blanco; el
  único intento planteó bien, pero no explicó por qué la masa no se cancela.
- 4 c ($q_3$ negativa), 26 %: solo un estudiante concluyó que no cambia
  porque $q_3$ se cancela; dos concluyeron lo contrario.

## Protocolo

1. En cada explorador con deslizadores de la lección, una pregunta de
   predicción de escala antes de mover el deslizador («si duplica $m$, ¿la
   rapidez se duplica, se reduce a la mitad o cambia en un factor
   $1/\sqrt{2}$?»).
2. En los ejemplos resueltos, terminar con la versión simbólica y una pregunta
   «¿qué pasa si…?».
3. En los parciales, los apartados de escala se piden después de la expresión
   simbólica, no después del número.

## Implementación en `fundamentacion_en_fisica`

- Actividades `individual` de predicción de escala antes de los exploradores de
  energía (capítulo 3) y de campos y fuerzas (capítulo 4).
- `metodologias-activas`: la idea previa «la masa siempre se cancela en la
  conservación de la energía» y «si una carga cambia de signo, cambia el
  equilibrio» en `assets/ideas_previas.json`.

## Implementación en `calificador-examenes`

- Banco: cada problema nuevo con un apartado de escala; los apartados de este
  tipo llevan `"tipo": "escala"` en `examen.json`, para medirlos aparte.
- Rúbrica: criterio para «usa la expresión simbólica» y otro para «concluye el
  factor con razón».

## Cómo saber si funcionó

- Logro de los apartados de escala. Meta: más de 50 % (desde 5 % y 26 %).
- Apartados de escala en blanco: meta, menos de 2 de 7.

## Errores frecuentes

- Preguntar la escala solo en el examen.
- Aceptar el factor correcto sin la razón.
