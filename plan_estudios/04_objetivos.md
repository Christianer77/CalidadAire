# 04. Objetivos

## Objetivo general (Doc. §1.4)
Desarrollar un modelo de pronóstico probabilístico de las concentraciones de PM2.5 a 24 y 48 horas para el Distrito Metropolitano de Quito, mediante aprendizaje automático supervisado, utilizando exclusivamente datos históricos de la REMMAQ y técnicas de cuantificación de la incertidumbre orientadas a evaluar posibles excedencias de la contaminación atmosférica.

**Estado según el documento:** *cumplido parcialmente* (límites: ventaja pequeña sobre la climatología, alerta de 15 µg/m³ sin ventaja clara frente a la climatológica, probabilidades que requieren recalibración) (§5.1).

## Objetivos específicos, indicador, plazo y estado (Doc. §1.6 y §5.1)

| # | Verbo y objetivo | Indicador | Plazo | Estado |
|---|---|---|---|---|
| 1 | **Construir** conjunto de datos horarios REMMAQ (PM2.5, meteorología, auxiliares) | Base de 87.648 horas-estación con cobertura documentada por variable y año | Sem. 1–2 | Cumplido |
| 2 | **Diseñar** variables rezagadas y de calendario | Ninguna variable usa datos posteriores a la emisión, comprobado con prueba automática | Sem. 3–4 | Cumplido |
| 3 | **Comparar** el gradient boosting con 4 líneas base | Tabla de MAE y RMSE por horizonte y estación (validación y 2025) y pérdida diagnóstico→operativo; en 2025 se cumplen (a) y (b) de la hipótesis y ninguna estación es peor que la persistencia | Sem. 5–7 | Cumplido, con efecto modesto frente a la climatología |
| 4 | **Cuantificar** la incertidumbre con ACI | Cobertura del intervalo al 90 % entre 85 % y 95 % en 2025, por estación y horizonte, con amplitud media | Sem. 8–9 | Cumplido, con sobrecobertura moderada |
| 5 | **Estimar** la probabilidad de superar 15 µg/m³ (y 25 µg/m³ como complemento) | 15: F1 > persistencia por estación y horizonte; BSS > 0 frente a climatología con IC (si incluye 0, no se afirma mejora). 25: Brier y BSS descriptivos, sin F1 | Sem. 10 | **Cumplido parcialmente** |
| 6 | **Desarrollar** un prototipo de consulta | Muestra pronóstico, intervalo y probabilidad para ambas estaciones e indica su alcance experimental | Sem. 11 | Cumplido |

*Nota del documento:* "No se evaluó el cumplimiento de los plazos en semanas" (§5.1). Si te preguntan por los plazos, no hay evidencia en el documento de que se cumplieran o no.

## Cómo los criterios C1–C6 de 2025 se ligan a los objetivos (Tabla 3.13 y Tabla 4.8)
| Criterio | Liga con | Regla | Veredicto en 2025 |
|---|---|---|---|
| C1 | Hipótesis (a) | Mejora ≥ 15 % vs persistencia | Se cumple (25,36 % y 25,55 %) |
| C2 | Hipótesis (b) | MAE no mayor que la climatología | Se cumple, efecto pequeño (7,58 % y 5,62 %) |
| C3 | Objetivo 3 | Ninguna estación peor que persistencia | Se cumple (25,06 % a 25,95 %) |
| C4 | Objetivo 4 | Cobertura 85–95 % | Se cumple (91,87 % a 93,23 %) |
| C5 | Objetivo 5 (15 µg/m³) | F1 > persistencia; BSS > 0 con IC sin 0 | Se cumple parcialmente |
| C6 | Objetivo 5 (25 µg/m³) | Descriptivo | No concluyente |

**Frase para memorizar:** "Cinco objetivos cumplidos (1, 2, 3, 4 y 6), el objetivo 5 cumplido parcialmente, y el objetivo general cumplido parcialmente."
> Resumen mío del §5.1 (el objetivo 3 y el 4 se cumplen con la salvedad indicada en la tabla).
