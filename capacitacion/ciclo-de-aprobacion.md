# Ciclo de aprobación e implementación

Una metodología pasa por cinco estados. El estado vigente de cada ficha está en
[`registro.json`](registro.json); la ficha (`fichas/*.md`) dice **qué** hacer y
el registro dice **si ya se puede hacer**.

```
propuesta ──► aprobada ──► en-implementacion ──► implementada ──► (evaluada: se mantiene, se ajusta o se descarta)
     │
     └──────► descartada
```

| Estado | Significa | Quién lo cambia | Qué se exige |
|---|---|---|---|
| `propuesta` | Ficha escrita con evidencia y protocolo. **No se implementa.** | Cualquier profesor o Claude | Ficha con todas las secciones (`verificar_registro.py`). |
| `aprobada` | Un profesor responsable decidió adoptarla, con alcance definido. | Profesor responsable del curso | `aprobada_por`, `fecha_aprobacion` y `alcance` (`general` o lista de capítulos o exámenes). |
| `en-implementacion` | Hay cambios en curso en uno o ambos repositorios. | Quien implementa | `implementacion` con el estado de cada repositorio. |
| `implementada` | Los cambios están publicados en ambos repositorios (o en el único que aplica). | Quien implementa | Commit o enlace de cada repositorio en `implementacion`. |
| `descartada` | Se decidió no adoptarla o se retiró tras evaluarla. | Profesor responsable | `motivo`. |

## Reglas

1. **Nada se implementa en estado `propuesta`.** Ni en las lecciones, ni en los
   exámenes, ni en las skills. Esto también vale para Claude: si una
   conversación pide «aplicar las metodologías», Claude solo aplica las fichas
   `aprobada` o posteriores, y para una propuesta pregunta primero.
2. **Una aprobación tiene alcance.** «General» significa todo el curso (todas
   las lecciones y todos los exámenes futuros). Un alcance específico nombra
   capítulos (`capitulo-4`) o exámenes (`parcial-3-2025-2`).
3. **Se implementa en los dos repositorios a la vez**, siguiendo las secciones
   «Implementación en `fundamentacion_en_fisica`» e «Implementación en
   `calificador-examenes`» de la ficha. Si una de las dos dice «No aplica», se
   implementa solo la otra.
4. **Toda ficha implementada se evalúa** con su sección «Cómo saber si
   funcionó», con datos del parcial siguiente (`resumen_apartados.py`) o de las
   pruebas de entrada y salida (`analizar_pruebas.py` de la skill
   `metodologias-activas`).
5. **Los datos de estudiantes no entran a ningún repositorio**, ni al aprobar ni
   al evaluar. Solo agregados.

## Cómo aprobar una ficha

Edite su entrada en `registro.json`:

```json
{
  "id": "E01",
  "estado": "aprobada",
  "aprobada_por": "Nombre del profesor",
  "fecha_aprobacion": "2027-01-20",
  "alcance": "general",
  "notas": "Empezar con el capítulo 1 en 2026-1."
}
```

y corra:

```bash
python3 -B capacitacion/herramientas/verificar_registro.py
```

## Cómo implementar una ficha aprobada (con Claude o a mano)

1. Leer la ficha completa y su alcance en el registro.
2. En `restrepo/fundamentacion_en_fisica`:
   - aplicar los cambios de la sección correspondiente (actividades con
     `leccion-a-deck/scripts/nueva_actividad.py`, catálogo y protocolos de la
     skill `metodologias-activas`, convenciones en `instructions.md`);
   - regenerar las lecciones, verificarlas con `verificar_html.py` y auditar con
     `auditar_leccion.py`;
   - reempaquetar las skills que cambien.
3. En `restrepo/calificador-examenes`:
   - aplicar los cambios de la sección correspondiente (problemas del banco
     xsim, rúbricas en `examen.json`, plantilla de examen, instrucciones del
     calificador);
   - actualizar `ESTADO.md` y reempaquetar las skills que cambien con
     `scripts/empaquetar_skills.py`.
4. Volver a este registro: estado `implementada` y, en `implementacion`, el
   commit de cada repositorio.
5. Programar la evaluación: qué parcial o prueba la medirá.

## Cómo proponer una ficha nueva

1. Copiar [`fichas/PLANTILLA.md`](fichas/PLANTILLA.md) con el siguiente número
   libre (`G10`, `E07`…).
2. Llenar todas las secciones. La sección «Evidencia del curso» debe citar un
   agregado real ([evidencia del curso](evidencia-del-curso.md)) o decir que es
   una propuesta solo de la literatura.
3. Añadir la entrada en `registro.json` con estado `propuesta`.
4. Correr `verificar_registro.py`.
