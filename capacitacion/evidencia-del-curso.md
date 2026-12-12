# Evidencia del curso: lo que mostraron los parciales

Este documento resume, **sin datos personales**, lo que mostraron las
calificaciones por apartado de los parciales 2 y 3 del semestre 2025-2 (las
calificaciones se hicieron en noviembre de 2026). Es la base empírica de las
fichas específicas (`E`) y de la prioridad de las generales (`G`).

> **Privacidad.** Las notas por estudiante viven en el Drive del profesor y en
> páginas privadas. Aquí solo hay agregados: porcentajes por apartado y
> conteos de estudiantes. Nunca se copian nombres, identificaciones, correos ni
> fotos a este repositorio.

## Fuentes y límites

| Parcial | Tema | Exámenes | Fuente del agregado |
|---|---|---|---|
| Parcial 2 | Dinámica newtoniana (capítulo 3) | 7 | Análisis por apartado hecho al calificar (base documental del proyecto, noviembre de 2026) y listado de la página de calificaciones. |
| Parcial 3 | Electromagnetismo (capítulo 4) | 7 | Notas por apartado del calificador (`notas-parcial-3.txt`), agregadas con [`resumen_apartados.py`](herramientas/resumen_apartados.py). |

Límites que hay que tener presentes:

- **Muestra pequeña:** 7 exámenes por parcial, de un solo grupo. Los porcentajes
  indican tendencias, no efectos medidos.
- **Calificación propuesta:** los puntajes del Parcial 3 son la propuesta del
  calificador, pendiente de revisión del profesor en algunos casos (páginas que
  no llegaron, un envío fuera de hora).
- **Sin grupo de control:** lo que sigue describe dónde se pierden puntos. No
  prueba qué metodología los recupera; eso se mide después de implementar
  (sección «Cómo saber si funcionó» de cada ficha).

## Resultados globales

| Parcial | Nota promedio (escala 0–5) | Con 3,0 o más |
|---|---|---|
| Parcial 2 | 2,5 | 3 de 7 |
| Parcial 3 | 2,6 (52 de 100 puntos) | 3 de 7 |

## Parcial 3, apartado por apartado

Logro = puntos obtenidos por el grupo / puntos posibles. «Ceros» = estudiantes
con 0 en el apartado (en blanco, ausente de las fotos o totalmente incorrecto).

| Apartado | Qué pedía | Tipo de tarea | Logro | Ceros |
|---|---|---|---|---|
| 1 a) | Despejar $N = BL/(\mu_0 I)$ y sustituir | Fórmula dada → sustitución | 95 % | 0 |
| 1 b) | Número de vueltas, $N \approx 1592$ | Cerrar el cálculo | 56 % | 2 |
| 2 a) | $U_A = qEy_A = 2{,}0\times10^{-3}\,\mathrm{J}$, $K_A = 0$ | Conversión al SI | 55 % | 0 |
| 2 b) | $v_B \approx 1{,}41\,\mathrm{m/s}$, $v_C \approx 0{,}89\,\mathrm{m/s}$ | Conservación de la energía | 49 % | 1 |
| 2 c) | ¿Llega a D? Justificar por energía | Justificación conceptual | 21 % | 5 |
| 2 d) | ¿Qué pasa si la masa se duplica? | Razonamiento de escala | 5 % | 6 |
| 3 a) | $E_3 \approx -1{,}51\,\mathrm{eV}$, $E_2 = -3{,}40\,\mathrm{eV}$ | Fórmula dada | 90 % | 0 |
| 3 b) | $E_{\text{fotón}} \approx 1{,}89\,\mathrm{eV}$ y por qué es positiva | Cálculo + explicación | 65 % | 0 |
| 3 c) | $f \approx 4{,}57\times10^{14}\,\mathrm{Hz}$ | Potencias de diez | 69 % | 0 |
| 3 d) | $\lambda \approx 657\,\mathrm{nm}$, luz roja | Conversión + interpretación | 38 % | 2 |
| 4 a) | $F_1 = kq_1q_3/x^2$, $F_2 = kq_2q_3/(d-x)^2$ y sus sentidos | Llevar la ley a la situación | 30 % | 2 |
| 4 b) | Igualar y obtener $x = 4{,}0\,\mathrm{cm}$ | Planteamiento + álgebra | 38 % | 3 |
| 4 c) | ¿Cambia si $q_3$ es negativa? No: $q_3$ se cancela | Justificación conceptual | 26 % | 5 |

Por problema: solenoide 75 %, montaña rusa eléctrica 35 %, línea roja del
hidrógeno 66 %, punto de fuerza nula 33 %.

### Patrones, con su frecuencia

| Patrón | Cuántos de 7 | Dónde | Ficha |
|---|---|---|---|
| Al menos un error de unidades, de potencias de diez o aritmético con notación científica (μC sin pasar a C, cm sin pasar a m, exponente de $f$, conversión a nm, división mal hecha) | 7 | 1 b, 2 a, 2 b, 3 c, 3 d, 4 b | [E01](fichas/E01-unidades-y-potencias-de-diez.md) |
| No pasó μC a C o cm a m en $U_A$ | 4 | 2 a | E01 |
| Conversión a nanómetros errada o ausente | 4 | 3 d | E01, E03 |
| Falta o sobra la unidad del resultado final (Hz, cm, m/s) | 4 | 1 b, 3 c, 4 b, 2 b | [E03](fichas/E03-cerrar-el-problema.md) |
| No explica por qué la energía del fotón es positiva (lo atribuye a la «ley de signos» o no lo dice) | 5 | 3 b | [E02](fichas/E02-justificacion-escrita.md) |
| 4 c) sin respuesta o con la conclusión equivocada | 5 | 4 c | E02, [E06](fichas/E06-razonamiento-de-escala.md) |
| 2 d) en blanco | 6 | 2 d | E06, [E05](fichas/E05-tiempo-y-entrega-completa.md) |
| Ningún estudiante escribió las dos fuerzas sobre $q_3$ con sus sentidos | 7 | 4 a | [E04](fichas/E04-de-la-formula-a-la-situacion.md) |
| Fracción de vuelta como respuesta, o el cálculo no llega al número | 3 | 1 b | E03 |
| Energías del átomo de Bohr sin signo negativo | 2 | 3 a | E02 |
| Páginas del examen que no llegaron por el formulario (continuaciones en el respaldo de la hoja) | 2 | envío | E05 |

## Parcial 2

El análisis de los 7 exámenes del Parcial 2 (dinámica newtoniana) mostró los
mismos tipos de pérdida:

| Patrón | Ficha |
|---|---|
| Acción y reacción: «el más grande empuja más» | [G04](fichas/G04-instruccion-entre-pares.md) |
| Tiro horizontal: no se usa la independencia de los movimientos | [G05](fichas/G05-prediccion-antes-de-la-demostracion.md) |
| Diferencias de altura mal tomadas en la energía potencial | E04 |
| Signos y vectores | E04 |
| Unidades | E01 |
| **Justificación escrita ≈ 40 % de logro frente a ≈ 59 % en el cálculo** | E02 |

## Lo que se concluye

1. **Lo que se practica en clase como «fórmula dada y sustitución» sale bien**
   (95 % y 90 % en 1 a y 3 a). Los puntos se pierden en otra parte.
2. **Se pierden en cuatro lugares**, que se repiten en los dos parciales:
   - conversión de unidades y aritmética con potencias de diez;
   - justificación escrita de respuestas conceptuales;
   - el último paso: número final, unidad, redondeo con sentido físico e interpretación;
   - los apartados del final y los de «¿qué pasa si…?», que quedan en blanco.
3. **Ninguno de los cuatro es una idea previa clásica** de física (del tipo que
   atacan la instrucción entre pares o los tutoriales). Son destrezas de
   resolución y de examen. Por eso el catálogo combina las metodologías de la
   investigación en enseñanza de la física (fichas G04, G05) con las de la
   psicología cognitiva del aprendizaje (fichas G01–G03, G06) y con rutinas
   específicas (fichas E).
4. **La evaluación misma es una oportunidad de aprendizaje que hoy se
   desaprovecha:** el estudiante recibe la nota y la retroalimentación, pero no
   tiene que corregir nada. Es la idea de las fichas G06 y G07.

## Cómo actualizar este documento

Después de cada parcial calificado con el calificador:

```bash
# en una carpeta privada, fuera de cualquier repositorio, con las notas_eN.txt
python3 -B capacitacion/herramientas/resumen_apartados.py \
  ../calificador-examenes/examenes/<examen>/examen.json /ruta/privada/notas/ --markdown
```

Copie aquí solo la tabla agregada que produce el script. Si un patrón nuevo
aparece en dos parciales seguidos, proponga una ficha `E` nueva (ver
[ciclo de aprobación](ciclo-de-aprobacion.md)).
