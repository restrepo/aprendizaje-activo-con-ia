# G05 · Predicción antes de la demostración

| | |
|---|---|
| **Nivel** | General |
| **Ataca** | Mirar un explorador o una simulación sin pensar qué va a pasar |
| **Estado** | Ver `registro.json` (implementada antes de crear este registro) |

## Qué es

Adaptación de las clases demostrativas interactivas (Sokoloff y Thornton):
antes de animar un explorador de la lección, cada estudiante escribe o vota su
predicción; luego se observa, se compara y se discute la diferencia.

## Evidencia de la literatura

- [Sokoloff y Thornton (1997)](https://doi.org/10.1119/1.2344715) describen el procedimiento de ocho pasos;
  [Sharma et al. (2010)](https://doi.org/10.1103/PhysRevSTPER.6.020119) informan diez años de uso.
- [Thornton y Sokoloff (1998)](https://doi.org/10.1119/1.18863) midieron la ganancia con el inventario FMCE.

## Evidencia del curso

Parcial 2: el tiro horizontal no se resolvió con la independencia de los
movimientos; existe la actividad `ac-tiro-horizontal`. La auditoría de
`auditar_leccion.py` lista los exploradores que aún no tienen predicción.

## Protocolo

El de `metodologias-activas` (§ 2, punto 5): actividad `individual` de
predicción antes del explorador, o la pregunta al inicio de las notas del
expositor si no cabe en la diapositiva; animar solo después del voto.

## Implementación en `fundamentacion_en_fisica`

Ya implementada en las convenciones de la skill. Pendiente: recorrer los
exploradores que la auditoría marca sin predicción en cada capítulo.

## Implementación en `calificador-examenes`

No aplica directamente. Opcional: en los parciales, un apartado de predicción
cualitativa antes del cálculo («sin calcular, ¿la velocidad en C es mayor o
menor que en B?»).

## Cómo saber si funcionó

- Número de exploradores sin predicción en la auditoría (meta: cero).
- Logro de los apartados conceptuales asociados a esos exploradores.

## Errores frecuentes

- Animar antes de que todos hayan votado.
- No volver a la predicción después de la observación.
