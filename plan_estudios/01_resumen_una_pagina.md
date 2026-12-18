# 01. La tesis en una página

*Todo este resumen sale del Resumen y los capítulos 1 a 5 del documento.*

## En 30 segundos
En Quito el promedio diario de PM2.5 supera con frecuencia los 15 µg/m³ que recomienda la OMS: entre 2021 y 2024 lo superó el 46,5 % de los días válidos en Belisario y el 44,5 % en Centro (Doc. Resumen; §3.2, Tabla 3.5). Construimos un modelo de *gradient boosting* (LightGBM) que, con datos históricos de la REMMAQ observados hasta las 00:00, pronostica el PM2.5 del día siguiente (D+1) y del subsiguiente (D+2), con intervalo del 90 % y probabilidad de superar 15 µg/m³.

## En 2 minutos: las 6 ideas
1. **Problema.** No hay un pronóstico probabilístico anticipado a 24 y 48 h evaluado de forma operativa para Quito en los estudios revisados (§1.2, §2.1).
2. **Datos.** Solo REMMAQ, estaciones Centro y Belisario, 2021–2025: 87.648 horas-estación, 97,13 % de horas válidas de PM2.5 (§3.2).
3. **Modelo.** LightGBM operativo con 27 predictores disponibles a las 00:00 (§3.4, Tabla 3.8). Se compara con persistencia, climatología, modelo estadístico (regresión lineal) y un escenario diagnóstico que no es operativo (§2.2).
4. **Rigor.** Validación cronológica 2022–2024; márgenes X y Z fijados antes de mirar 2025; 2025 evaluado **una sola vez** con la configuración congelada y sellada con SHA-256; prueba automática de no fuga con 70 casos y 0 fugas (§3.4, §3.6, Anexo B).
5. **Resultado 2025.** MAE de 5,901 (D+1) y 6,012 µg/m³ (D+2). Mejora de 25,36 % y 25,55 % frente a la persistencia y de 7,58 % y 5,62 % frente a la climatología. La hipótesis se cumple, con efecto modesto frente a la climatología (§4.2, Tabla 4.11).
6. **Honestidad.** Intervalos con cobertura 92,45 % y 92,55 % (algo conservadores) pero anchos (~24–25 µg/m³); la alerta de 15 µg/m³ supera a la persistencia pero no claramente a la climatología; las probabilidades salieron sobrestimadas; 25 µg/m³ no es concluyente (§4.2).

## Qué aporta frente a lo existente
- Entrena el mismo algoritmo en escenario **diagnóstico** y **operativo** con las mismas particiones y mide la pérdida: **0,700 µg/m³ (D+1) y 0,760 µg/m³ (D+2)** de MAE en 2025 (§4.2, Tabla 4.14).
- Usa la **climatología** como referencia exigente, no solo la persistencia (§4.2).
- Aplica **inferencia conforme adaptativa (ACI)** a series horarias de monitoreo urbano de Quito (§2.1, vacío 2).

## Qué NO es
No es un sistema operativo ni un pronóstico en vivo. El prototipo (Streamlit) repite resultados de 2025 ya guardados y lleva una advertencia de que no debe usarse para decisiones de salud pública (§3.6).
