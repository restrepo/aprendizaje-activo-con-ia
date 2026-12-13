# E04 · De la fórmula general a la situación concreta

| | |
|---|---|
| **Nivel** | Específica |
| **Ataca** | Escribir la ley general ($F = k|q_1q_2|/r^2$) sin identificar sobre qué cuerpo actúa cada fuerza, quién la ejerce, a qué distancia y en qué sentido |
| **Estado** | Ver `registro.json` |

## Qué es

Antes de escribir una ecuación, el estudiante llena una **tabla de
interacciones**: para cada fuerza, sobre quién actúa, quién la ejerce, la
distancia o altura que corresponde y el sentido. Solo después escribe cada
fuerza con sus subíndices propios. Para la energía, la tabla equivalente da la
altura de cada punto respecto a la referencia elegida.

## Evidencia de la literatura

- Las representaciones múltiples (diagramas, tablas, ecuaciones) son centrales
  en ISLE ([Etkina y Van Heuvelen, 2007](https://doi.org/10.1119/RevPERv1.1.1)) y en la instrucción por modelación
  ([Hestenes, 1987](https://doi.org/10.1119/1.15129); [Brewe, 2008](https://doi.org/10.1119/1.2983148)).
- Pasar de la estructura del conocimiento al problema concreto es una
  dificultad documentada en electromagnetismo ([Bagno y Eylon, 1997](https://doi.org/10.1119/1.18642)).
- Los ejemplos resueltos con desvanecimiento (G03) son el vehículo natural de
  esta rutina.

## Evidencia del curso

- Parcial 3, 4 a (30 %): ningún estudiante escribió las dos fuerzas sobre $q_3$
  con sus sentidos; uno calculó la fuerza entre $q_1$ y $q_2$, que no se pedía.
  4 b, el planteamiento, llegó a 38 %.
- Parcial 2: diferencias de altura en la energía y signos de los vectores entre
  los patrones de pérdida.

## Protocolo

1. Al introducir cada ley de fuerza (capítulos 3 y 4), un ejemplo con la tabla
   de interacciones completa.
2. Actividad con entrega: tabla de interacciones de una situación nueva, con
   menús validados.
3. En los parciales, el primer apartado de un problema de fuerzas pide las
   expresiones de cada fuerza con sus sentidos, sin valores numéricos (como en
   la versión corregida de 4 a).

## Implementación en `fundamentacion_en_fisica`

- Capítulos 3 y 4: actividad `captura` «¿Quién empuja a quién?» con `tabla`
  (columnas: fuerza, actúa sobre, ejercida por, distancia, sentido) y
  «✓ Comprobar».
- `metodologias-activas`: la idea previa «la ley general basta, sin identificar
  los cuerpos» en `assets/ideas_previas.json`, con la actividad asociada.

## Implementación en `calificador-examenes`

- `examen.json`: en las partes de planteamiento, criterios separados para
  «cuerpo y subíndices correctos» y «sentido de cada fuerza».
- Banco: por cada problema de fuerzas, la solución empieza con la tabla de
  interacciones (en `booktabs`).

## Cómo saber si funcionó

- Logro de los apartados de planteamiento de fuerzas. Meta: más de 60 %.
- En las capturas de la actividad, porcentaje de tablas correctas al primer
  intento.

## Errores frecuentes

- Pedir la tabla solo en los problemas fáciles.
- Aceptar el sentido «hacia afuera» sin decir respecto a qué.
