# 05. Hipótesis

## Enunciado (Doc. §1.5)
Un modelo de *gradient boosting* (LightGBM), entrenado con registros históricos de PM2.5, covariables meteorológicas observadas hasta el instante de emisión y variables de calendario de la REMMAQ:
- **(a)** reduce el MAE **al menos 15 %** respecto de la persistencia, y
- **(b)** presenta un MAE **no mayor** que el de la climatología.

Ambas se evalúan, en promedio de Centro y Belisario y en cada horizonte (D+1 y D+2), en la evaluación cronológica fuera de muestra de **2025**.

## Los márgenes (Doc. §1.5, §3.4, Tabla 3.11)
- **X = 15 %** frente a la persistencia. Peor percentil 10 en validación: 17,64 % (HGB, 2024 D+1) y 17,86 % (LightGBM) → se redondea hacia abajo a 15 %.
- **Z = 0 %** frente a la climatología. Peor percentil 10 con LightGBM: **−0,59 %** (2022, D+2); con HGB: −1,63 %. Como no es positivo, la validación **no demuestra superioridad** sobre la climatología y la hipótesis solo exige "no ser peor".
- Se fijaron con validación 2022–2024, **antes** de evaluar 2025, sin tolerancia posterior.

**Por qué es importante defenderlo bien:** Z = 0 % no es una rebaja hecha después de ver datos; es lo que dictó la regla fijada de antemano (§3.4).

## Cómo se decide (Doc. §3.6, Tabla 3.13)
La hipótesis se considera sustentada **solo si C1 y C2 se cumplen a la vez en ambos horizontes**. Cumplir C1 solo no basta, porque la climatología ya reduce bastante el MAE de la persistencia (7,906 → 6,385 en D+1; 8,074 → 6,370 en D+2) (Tabla 4.4 y §4.2).

## Resultado (Doc. §4.2, Tabla 4.11)
| Horizonte | MAE modelo | MAE persist. | MAE climat. | Mejora vs persist. | P10 | Mejora vs climat. | P10 | Veredicto |
|---|---|---|---|---|---|---|---|---|
| D+1 | 5,901 | 7,906 | 6,385 | 25,36 % | 24,01 % | 7,58 % | 6,09 % | Se cumple |
| D+2 | 6,012 | 8,074 | 6,370 | 25,55 % | 24,06 % | 5,62 % | 4,14 % | Se cumple |

**Conclusión del documento:** la hipótesis se cumple según la regla fijada, **con efecto modesto frente a la climatología**, limitado a dos estaciones y un año de prueba (§5.1).

## Cómo leer el tamaño del efecto (Doc. §4.2 "Lectura del tamaño del efecto")
1. La persistencia es una referencia débil; la climatología ya recoge buena parte de la mejora.
2. Frente a la climatología la ganancia es pequeña. En **validación** la mejora promedio fue **3,55 % (D+1) y 1,84 % (D+2)**; los valores de 2025 superan el máximo de validación (5,46 % y 3,32 %), así que **no deben tomarse como el efecto esperado en un año típico**.
3. HGB iguala a LightGBM (diferencia < 0,01 µg/m³ en MAE promedio); el modelo estadístico queda detrás en 2025 (mejoras de 3,91 % y 2,80 % sobre la climatología). No se aplicó prueba de significancia entre modelos; la comparación es descriptiva.
4. Por estación (Tabla 4.12), la menor mejora frente a la climatología es Belisario D+2: **2,66 %**.

## Frases listas para el tribunal
- "La hipótesis se cumplió según la regla fijada antes de abrir 2025, pero lo hacemos explícito: frente a la climatología el efecto es modesto y se mide en un solo año."
- "Z = 0 % no fue una decisión posterior: salió de aplicar la regla del percentil 10 sobre la validación 2022–2024, donde el peor caso fue −0,59 %."

## Pendiente
- El documento no incluye una prueba estadística formal de la hipótesis (lo declara en la limitación 9, §4.2). Si el tribunal la pide, la respuesta es "decisión puntual con percentil 10 descriptivo". **PENDIENTE:** definir con el equipo si se agregará algo antes de la defensa (ver archivo 13).
