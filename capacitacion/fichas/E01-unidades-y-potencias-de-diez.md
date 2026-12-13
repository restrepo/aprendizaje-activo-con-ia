# E01 · Rutina de unidades SI y potencias de diez

| | |
|---|---|
| **Nivel** | Específica |
| **Ataca** | Datos en μC, cm, nm o eV que no se pasan al SI, y errores con los exponentes |
| **Estado** | Ver `registro.json` |

## Qué es

Una rutina fija de tres pasos que se enseña en el capítulo 1 y se exige en todo
el curso:

1. **Datos al SI antes de sustituir:** una línea por dato, con el prefijo
   escrito como potencia de diez ($2{,}0\,\mu\mathrm{C} = 2{,}0\times10^{-6}\,\mathrm{C}$).
2. **Exponentes aparte:** multiplicar las mantisas y sumar los exponentes por
   separado, y escribir el resultado en notación científica normalizada.
3. **Prueba de orden de magnitud:** antes de dar el resultado, estimarlo con
   potencias de diez y comparar.

## Evidencia de la literatura

Propuesta basada en la evidencia general de práctica de recuperación y
espaciada (G01, G02) y en el paso de verificación explícito de la resolución
de problemas en grupo ([Heller y Hollabaugh, 1992](https://doi.org/10.1119/1.17118)). No hay en la bibliografía de
este catálogo un estudio específico sobre esta rutina.

## Evidencia del curso

- Parcial 3: los 7 estudiantes cometieron al menos un error de unidades, de
  potencias de diez o aritmético con notación científica.
- 4 de 7 no pasaron μC a C o cm a m en $U_A = qEy_A$ (2 a, 55 %); el error se
  arrastró a 2 b (49 %).
- 4 de 7 erraron u omitieron la conversión a nanómetros (3 d, 38 %); 3 erraron
  el exponente de la frecuencia (3 c).
- Parcial 2: las unidades aparecen entre los patrones de pérdida.

## Protocolo

1. Capítulo 1: sesión de 30 minutos con la rutina y una actividad `captura` de
   conversión (tabla de menús con prefijos).
2. Desde entonces, en todo ejemplo resuelto el profesor escribe la línea
   «Datos en el SI» antes de sustituir.
3. Cada quiz (G01) incluye un dato con prefijo.
4. En los parciales, los datos se dan con los prefijos que se usan en la
   práctica (μC, cm, nm, eV), sin evitarlos.

## Implementación en `fundamentacion_en_fisica`

- Capítulo 1 (Preliminares): actividad `captura` «Pasa al SI» con `tabla`
  (columnas: dato, potencia de diez, valor en el SI) y «✓ Comprobar».
- Capítulos 3 y 4: en las prácticas numéricas (`pq-slide`), un campo «Datos en
  el SI» antes del resultado.
- La actividad de conversión J ↔ eV del capítulo 4 ya existe: enlazarla desde
  la rutina.
- `metodologias-activas`: añadir la idea previa «los prefijos se pueden dejar
  para el final» a `assets/ideas_previas.json`, con la actividad asociada.

## Implementación en `calificador-examenes`

- `examen.json`: en cada problema con datos no SI, una parte o un criterio
  explícito «convierte los datos al SI» (por ejemplo, 2 de los 6 puntos de 2 a),
  para que el error se vea en la retroalimentación.
- Modo profesor y modo estudiante: clasificar el error como «unidades» o
  «aritmética» (campo `tipos_error`, ficha G06).
- Banco: tres o cuatro problemas cortos de conversión por capítulo para los
  quices.

## Cómo saber si funcionó

- Número de estudiantes con al menos un error de conversión o de exponente en
  el parcial siguiente. Meta: bajar de 7 de 7 a menos de la mitad.
- Logro de los apartados equivalentes a 2 a y 3 d del Parcial 3. Meta: más de
  75 %.

## Errores frecuentes

- Exigir la rutina en el examen sin practicarla en clase.
- Corregirla solo con «faltan unidades»: la retroalimentación debe señalar el
  dato y su conversión.
