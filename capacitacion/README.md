# Capacitación en metodologías activas

Material de formación para profesores, construido a partir de la evidencia real
del curso **Fundamentación en Física** (302133, Universidad de Antioquia) y de la
literatura de investigación educativa. El objetivo es que los estudiantes
**aprendan de verdad y aprueben las evaluaciones**. Por eso cada metodología se
liga a un error concreto observado en los parciales y a una forma de medir si
funcionó.

El material sirve en dos niveles:

- **General:** metodologías que funcionan en cualquier curso de ciencias o
  matemáticas de primer semestre (fichas `G`).
- **Específico:** metodologías diseñadas para los errores que aparecieron en
  los exámenes de este curso (fichas `E`).

Ninguna metodología se implementa por estar escrita aquí. Primero se aprueba en
el [registro](registro.json) y solo entonces se lleva a los dos repositorios del
curso, siguiendo su ficha:

| Repositorio | Qué cambia cuando se aprueba una metodología |
|---|---|
| [`restrepo/fundamentacion_en_fisica`](https://github.com/restrepo/fundamentacion_en_fisica) | Lecciones interactivas, actividades (`nueva_actividad.py`), skill `metodologias-activas`, `instructions.md`. |
| [`restrepo/calificador-examenes`](https://github.com/restrepo/calificador-examenes) | Banco de problemas (xsim), rúbricas en `examen.json`, plantilla de examen, calificador (modos profesor y estudiante). |

## Ruta de lectura

| Paso | Documento | Para qué |
|---|---|---|
| 1 | [Fundamentos](fundamentos.md) | Qué dice la investigación sobre cómo se aprende y qué prácticas suben el rendimiento en los exámenes. |
| 2 | [Evidencia del curso](evidencia-del-curso.md) | Qué mostraron los parciales 2 y 3 de 2025-2, apartado por apartado, sin datos personales. |
| 3 | [Catálogo de fichas](#catálogo-de-fichas) | Cada metodología: evidencia, protocolo, implementación en ambos repositorios y métrica. |
| 4 | [Ciclo de aprobación](ciclo-de-aprobacion.md) | Cómo se propone, se aprueba, se implementa y se evalúa una metodología. |
| 5 | [Ruta de capacitación](ruta-de-capacitacion.md) | Cuatro sesiones de taller para profesores, hechas con las mismas metodologías. |
| — | [Bibliografía](bibliografia.md) | Referencias verificadas en OpenAlex, con DOI. |

## Catálogo de fichas

El estado vigente está en [`registro.json`](registro.json). La tabla resume el
estado al 12 de diciembre de 2026.

| Ficha | Nivel | Metodología | Ataca | Estado |
|---|---|---|---|---|
| [G01](fichas/G01-practica-de-recuperacion.md) | General | Práctica de recuperación (quices cortos de bajo riesgo) | Olvido entre la clase y el parcial | implementada |
| [G02](fichas/G02-practica-espaciada-e-intercalada.md) | General | Práctica espaciada e intercalada | Elegir el método solo por el tema del capítulo | implementada |
| [G03](fichas/G03-ejemplos-resueltos-y-autoexplicacion.md) | General | Ejemplos resueltos con desvanecimiento y autoexplicación | Saber la fórmula sin saber llevarla al problema | implementada |
| [G04](fichas/G04-instruccion-entre-pares.md) | General | Instrucción entre pares | Ideas previas conceptuales | implementada |
| [G05](fichas/G05-prediccion-antes-de-la-demostracion.md) | General | Predicción antes de la demostración | Ver sin pensar en los exploradores | implementada |
| [G06](fichas/G06-correccion-de-examenes-y-diagnostico-de-errores.md) | General | Corrección de exámenes y diagnóstico de errores | Repetir el mismo error en el parcial siguiente | implementada |
| [G07](fichas/G07-examen-en-dos-fases.md) | General | Examen en dos fases | Retroalimentación que llega tarde | implementada |
| [G08](fichas/G08-tutor-de-ia-con-salvaguardas.md) | General | Tutor de IA con salvaguardas | Usar la IA como muleta | implementada |
| [G09](fichas/G09-estructura-y-transparencia.md) | General | Estructura del curso y transparencia | «Siento que no aprendo», estudio pasivo | implementada |
| [E01](fichas/E01-unidades-y-potencias-de-diez.md) | Específica | Rutina de unidades SI y potencias de diez | μC, cm y exponentes mal convertidos | implementada |
| [E02](fichas/E02-justificacion-escrita.md) | Específica | Justificación escrita principio–condición–conclusión | Respuestas «sí/no» sin razón | implementada |
| [E03](fichas/E03-cerrar-el-problema.md) | Específica | Cerrar el problema: número, unidad, redondeo e interpretación | Cálculos que no llegan al resultado final | implementada |
| [E04](fichas/E04-de-la-formula-a-la-situacion.md) | Específica | De la fórmula general a la situación concreta | Fórmulas genéricas sin sentidos ni subíndices | implementada |
| [E05](fichas/E05-tiempo-y-entrega-completa.md) | Específica | Gestión del tiempo y entrega completa del examen | Últimos apartados en blanco y páginas sin subir | implementada |
| [E06](fichas/E06-razonamiento-de-escala.md) | Específica | Razonamiento de escala: «¿qué pasa si…?» | Apartados de variación de parámetros | implementada |

## Herramientas

| Script | Qué hace |
|---|---|
| [`herramientas/resumen_apartados.py`](herramientas/resumen_apartados.py) | Lee las notas de calificación (`notas_eN.txt` del calificador) y el `examen.json`, y da el porcentaje de logro y el número de ceros por apartado, **sin nombres**. Es la forma de convertir cada parcial en evidencia para este catálogo. |
| [`herramientas/verificar_registro.py`](herramientas/verificar_registro.py) | Revisa que el registro y las fichas sean coherentes: estados válidos, secciones obligatorias, aprobación con fecha y responsable. |

<details>
<summary><b>📌 Cómo correr las herramientas</b></summary>
<br>

```bash
python3 -B capacitacion/herramientas/verificar_registro.py
python3 -B capacitacion/herramientas/resumen_apartados.py ../calificador-examenes/examenes/parcial-3-2025-2/examen.json /ruta/privada/notas/
```
</details>

## Para otros cursos

Las fichas `G` se pueden adoptar tal cual en álgebra, trigonometría o cálculo.
Para crear fichas específicas de otro curso, repita el ciclo: califique con
rúbrica por apartados, corra `resumen_apartados.py`, identifique los apartados
con logro bajo y escriba una ficha con la [plantilla](fichas/PLANTILLA.md).

<details>
<summary><b>📌 Haz clic aquí para ver las variables de entorno requeridas</b></summary>
<br>

Para ejecutar este proyecto en local, crea un archivo `.env` con los siguientes valores:

```env
API_KEY=tu_clave_secreta
PORT=3000
```
</details>


Diseño de material de estudio · W. Alexander Flórez
