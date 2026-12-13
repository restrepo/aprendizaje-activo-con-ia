# E02 · Justificación escrita: principio, condición y conclusión

| | |
|---|---|
| **Nivel** | Específica |
| **Ataca** | Respuestas conceptuales sin razón («No, 20 cm»), con razones aritméticas («por ley de signos») o con la conclusión equivocada |
| **Estado** | Ver `registro.json` |

## Qué es

Toda respuesta conceptual se escribe con tres piezas:

1. **Principio:** la ley o el modelo que se usa («la energía mecánica se
   conserva»).
2. **Condición:** por qué aplica aquí («no hay fricción; la fuerza eléctrica es
   conservativa»).
3. **Conclusión:** la respuesta, ligada a las dos anteriores («la esfera no
   puede pasar de $y = 20\,\mathrm{cm}$, así que no llega a D»).

## Evidencia de la literatura

- Escribir argumentos favorece el cambio conceptual en física ([Kalman, Rohar y
  Wells, 2004](https://doi.org/10.1119/1.1645285)).
- La autoexplicación mejora el aprendizaje de los ejemplos ([Chi et al., 1989](https://doi.org/10.1207/s15516709cog1302_1);
  [Bisra et al., 2018](https://doi.org/10.1007/s10648-018-9434-x)).
- La retroalimentación sobre el proceso es la de mayor efecto ([Wisniewski,
  Zierer y Hattie, 2020](https://doi.org/10.3389/fpsyg.2019.03087)): la rúbrica debe decir qué pieza falta.

## Evidencia del curso

- Parcial 2: justificación escrita ≈ 40 % de logro frente a ≈ 59 % en el
  cálculo.
- Parcial 3: 2 c 21 % (5 de 7 con cero), 4 c 26 % (5 de 7 sin respuesta o con
  la conclusión equivocada) y, en 3 b, 5 de 7 no explicaron por qué la energía
  del fotón es positiva o lo atribuyeron a la «ley de signos».
- Las actividades `captura` ya tienen la clave `justificacion`, pero sin la
  estructura de tres piezas en la consigna.

## Protocolo

1. Presentar el formato con un ejemplo bueno y dos malos (sin razón; con una
   razón aritmética).
2. En cada actividad con entrega, la casilla de justificación muestra las tres
   piezas como guía.
3. En clase, 2 minutos de «justificación en parejas»: uno escribe, el otro
   revisa si están las tres piezas.
4. En los parciales, los apartados conceptuales califican cada pieza.

## Implementación en `fundamentacion_en_fisica`

- `leccion-a-deck/scripts/nueva_actividad.py`: un formato estándar para la
  clave `justificacion` con tres campos («Principio», «Condición»,
  «Conclusión»), o un ejemplo en gris con las tres piezas.
- `metodologias-activas`: la regla en la lista de chequeo de actividades
  nuevas, y que `auditar_leccion.py` avise si una entrega no tiene
  justificación.

## Implementación en `calificador-examenes`

- `examen.json`: cada parte conceptual divide su puntaje en principio,
  condición y conclusión (por ejemplo, 4 c de 5 puntos: 2 + 1 + 2).
- Modo profesor: la retroalimentación nombra la pieza que falta.
- `plantilla/examen.tex`: en las instrucciones de la portada, «Justifique con
  el principio, la condición en que aplica y la conclusión».

## Cómo saber si funcionó

- Logro de los apartados de justificación del parcial siguiente frente a los
  de cálculo. Meta: cerrar la brecha de 19 puntos porcentuales del Parcial 2 a
  menos de 10.
- Apartados conceptuales con cero: meta, menos de 2 de 7.

## Errores frecuentes

- Calificar la justificación como todo o nada: el estudiante no sabe qué le
  faltó.
- Pedir justificación solo en el examen.
