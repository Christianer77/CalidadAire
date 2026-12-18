<!-- BORRADOR 4ta versión. Capítulo 5. Las referencias citadas constan en referencias_bibliograficas.md. El apéndice "Trazabilidad de cifras" no va al documento final. -->

# CAPÍTULO 5: CONCLUSIONES Y RECOMENDACIONES

## 5.1 Conclusiones

Las conclusiones siguen el orden de los objetivos específicos (apartado 1.6), responden a la hipótesis (apartado 1.5) y cierran con el objetivo general (apartado 1.4). Cada una indica si el objetivo se cumplió, se cumplió parcialmente o no se cumplió, según su indicador. El cumplimiento de los plazos en semanas no se evaluó.

1. **Objetivo 1, construir el conjunto de datos horarios: cumplido.** La base consolidada de Centro y Belisario tiene 87.648 horas-estación y 97,13 % de horas válidas de PM2.5; la cobertura por variable, estación y año consta en las Tablas 3.3 y 3.4. No se imputó ningún valor.
2. **Objetivo 2, diseñar variables rezagadas y de calendario: cumplido.** Los 27 predictores operativos pasaron una prueba ampliada de 70 casos, sin fugas y sin controles positivos que dejaran de detectar el cambio (Tabla 3.9).
3. **Objetivo 3, comparar el modelo con cuatro líneas base: cumplido, con un efecto modesto frente a la climatología.** En 2025, el MAE promedio de LightGBM operativo fue 5,901 µg/m³ en D+1 y 6,012 en D+2. Mejoró 25,36 % y 25,55 % frente a la persistencia y 7,58 % y 5,62 % frente a la climatología, y ninguna estación quedó peor que la persistencia. HGB iguala o supera a LightGBM, y el efecto de 2025 frente a la climatología supera el máximo observado en validación.
4. **Objetivo 4, cuantificar la incertidumbre: cumplido, con sobrecobertura moderada.** El ACI cubrió entre 91,87 % y 93,23 % por estación (92,45 % y 92,55 % en promedio), con amplitudes medias de 24,54 y 24,91 µg/m³. Los intervalos alcanzan una cobertura cercana al nivel nominal y son anchos frente a un nivel de 15 µg/m³.
5. **Objetivo 5, estimar la probabilidad de excedencia: cumplido parcialmente.** Para 15 µg/m³, el F1 del modelo superó al de la persistencia en las cuatro combinaciones de estación y horizonte (0,581 frente a 0,464 en D+1 y 0,542 frente a 0,409 en D+2), pero no mostró ventaja clara frente a la alerta climatológica (0,555 y 0,556). El BSS frente a la climatología fue 0,086 en D+1, con intervalo que excluye 0, y 0,038 en D+2, con intervalo que incluye 0. Para 25 µg/m³, con 6 eventos por horizonte, el resultado es no concluyente. Las probabilidades de 2025 resultaron sobrestimadas.
6. **Objetivo 6, desarrollar un prototipo de consulta: cumplido.** Se construyó una aplicación de consulta con alcance experimental que muestra, para cada estación y horizonte, el pronóstico, el intervalo del 90 % y la probabilidad de excedencia de los días de 2025 ya evaluados (1.383 combinaciones válidas), y una demostración que reproduce sin diferencia las 96 predicciones del 15 de enero de 2025. Opera en modo de repetición y no emite pronósticos en tiempo real.
7. **Hipótesis: se cumple la regla fijada, con un efecto modesto frente a la climatología.** El modelo redujo el MAE 25,36 % y 25,55 % frente a la persistencia (X = 15 %) y no fue peor que la climatología (Z = 0 %) en los dos horizontes. El resultado está acotado a dos estaciones y a un año de prueba con menor frecuencia de excedencia que los años de validación.
8. **Objetivo general: cumplido parcialmente.** Se desarrolló y evaluó un modelo de pronóstico de PM2.5 a 24 y 48 horas para dos estaciones de Quito, con intervalos y probabilidades de excedencia, a partir exclusivamente de datos históricos de la REMMAQ. Quedan límites declarados: la ventaja sobre la climatología es pequeña, la alerta de 15 µg/m³ no supera con claridad a la alerta climatológica y las probabilidades requieren recalibración.

La climatología es la referencia más exigente. El costo de operar sin conocer la meteorología de la hora pronosticada fue de 0,700 y 0,760 µg/m³ en 2025, similar al de la validación (0,722 y 0,753). Según la importancia por permutación, que no equivale a una ablación, el calendario tiene el mayor peso en el modelo.

## 5.2 Recomendaciones

**Metodológicas.**

1. Reportar la climatología como referencia de los pronósticos de PM2.5, además de la persistencia. Con la persistencia sola, la mejora parece grande y no distingue un modelo útil de uno que apenas replica el ciclo habitual.
2. Evaluar y reportar el escenario operativo, y presentar el escenario diagnóstico solo como cota superior con la pérdida medida entre ambos.
3. Fijar y sellar los criterios antes de abrir el año de prueba, incluida la regla de lectura frente a cada referencia, y comparar las alertas también con la alerta climatológica.
4. Comparar métodos con la mejora relativa y no con el MAE absoluto entre períodos con distinta frecuencia de excedencia, y evaluar con varios años de prueba para estimar la variabilidad del efecto entre años.
5. Verificar la fiabilidad de las probabilidades por clases y reportar el F1 junto con la frecuencia de eventos del período.

**Para trabajo futuro.**

1. Ampliar a más estaciones de la red y validar en una estación no usada en el entrenamiento.
2. Repetir la evaluación con más años de prueba, y con reentrenamiento periódico para reflejar una operación real.
3. Incorporar pronósticos meteorológicos externos cuando exista un archivo histórico homogéneo de pronósticos emitidos con 24 y 48 horas de antelación; la pérdida medida entre diagnóstico y operativo indica el margen que podrían reducir, y esto es una hipótesis por contrastar.
4. Evaluar los contaminantes auxiliares ya presentes en la base (CO, NO2, O3 y SO2), con ablación por familias de variables.
5. Recalibrar las probabilidades con datos más recientes y evaluar la cobertura condicional de los intervalos en los días con concentraciones altas.
6. Ampliar el prototipo de consulta (objetivo 6), hoy en modo de repetición, hacia un pronóstico con datos recientes, con indicación de su alcance experimental.

**Para un eventual uso por la autoridad ambiental, con cautela.**

1. Tratar el sistema como apoyo experimental a la decisión y no como sustituto del monitoreo ni de los criterios oficiales.
2. Comunicar la probabilidad y el intervalo solo después de recalibrarlos con datos recientes, porque en 2025 las probabilidades fueron sobrestimadas y los intervalos son anchos; y no emitir una alerta binaria, ya que con una precisión cercana a 0,53 alrededor de la mitad de las alertas serían falsas alarmas.
3. No usar el nivel de 25 µg/m³ para decisiones: con 6 eventos, la prueba no permite afirmar que el modelo detecte los días de mayor concentración.
4. Antes de cualquier uso operativo, exigir la validación en más años y estaciones, un protocolo de reentrenamiento y recalibración, y el seguimiento continuo del desempeño frente a la climatología.

---

## Apéndice de trabajo: Trazabilidad de cifras (Capítulo 5) — no va al documento final

| Cifra en el texto | Archivo de origen | Columna o clave |
|---|---|---|
| 87.648 horas-estación; 97,13 % | `reports/auditoria/disponibilidad_total.csv` | `HORAS_ESPERADAS`, `PCT_VALIDO` (PM2.5) |
| 70 casos, 0 fugas | `reports/auditoria/prueba_no_fuga_ampliada_resumen.csv` | `CASOS`, `CON_FUGA`, `CONTROL_POSITIVO_SIN_CAMBIO` |
| MAE 5,901 / 6,012; mejoras 25,36 / 25,55 / 7,58 / 5,62 % | `reports/auditoria/contraste_hipotesis_prueba_2025.csv` | `MAE_MODELO`, `MEJORA_VS_*` |
| Ninguna estación peor que la persistencia | `reports/auditoria/mejora_lightgbm_por_estacion_prueba_2025.csv` | `MEJORA_PCT` |
| HGB 5,900 / 6,006 (iguala o supera a LightGBM) | `reports/auditoria/errores_mae_rmse_todos_los_metodos_prueba_2025.csv` | `MAE` (PROMEDIO, HGB) |
| Efecto 2025 frente a la climatología superior al máximo de validación (5,46 y 3,32 %) | `comparacion_validacion_vs_prueba_prueba_2025.csv` | `VALIDACION_MAXIMO` |
| Pérdida 0,700 / 0,760; 0,722 / 0,753 (validación) | `perdida_diagnostico_a_operativo_prueba_2025.csv`; `comparacion_validacion_vs_prueba_prueba_2025.csv` | `PERDIDA_MAE`; `VALIDACION` |
| Cobertura 91,87 a 93,23 %; 92,45 / 92,55 %; amplitud 24,54 / 24,91 | `cobertura_amplitud_intervalos_90_prueba_2025.csv` | `COBERTURA`, `AMPLITUD_MEDIA` |
| F1 0,581 / 0,464 / 0,542 / 0,409; BSS 0,086 y 0,038 e intervalos; 6 eventos | `bss_f1_excedencia_15_y_25_agrupado_prueba_2025.csv` | `F1_*`, `BSS_*`, `EVENTOS` |
| F1 de la alerta climatológica 0,555 / 0,556 | `reports/auditoria/f1_alerta_climatologica_15ugm3_derivado.csv` | F1 agrupado de la alerta climatológica, 2025, D+1 y D+2 |
| Precisión cercana a 0,53 (0,528 y 0,534) | `bss_f1_excedencia_15_y_25_agrupado_prueba_2025.csv` | `PRECISION_MODELO` |
| Sobrestimación de probabilidades | `curva_fiabilidad_15_prueba_2025.csv` | `PROBABILIDAD_MEDIA`, `FRECUENCIA_OBSERVADA` |
| Prototipo de consulta (1.383 días válidos de 1.460; 96 predicciones reproducidas) | `reports/auditoria/probabilidades_diarias_excedencia_prueba_2025.csv`; `prototipo/demo_reproduccion_dia.py` | Ver `cambios_objetivo6_prototipo.md` |
