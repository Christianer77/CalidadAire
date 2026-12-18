# Ruta de aprendizaje del proyecto

Guía para entender `ProjectCalidadAire` de principio a fin: qué estudiar, en qué orden, cuánto tiempo dedicarle y qué archivos abrir.

**Proyecto:** pronóstico probabilístico de PM2.5 a 24 y 48 h en las estaciones Belisario y Centro de la REMMAQ (Quito).
**Estado:** la etapa 1 (adquisición, QA/QC y consolidación 2021–2025) está completa. La etapa 2 (modelado) está pendiente.
**Notebook canónico:** `notebooks/Project_CalidadAire_final_v3.ipynb` (decidido el 6-nov-2026).

## Cómo usar esta guía

- Los tiempos son estimaciones para una persona con base en Python y pandas. Total: **unas 22 horas** en 11 módulos.
- Cada módulo tiene un objetivo, los conceptos a dominar, los archivos a leer y un control de comprensión.
- Para saber qué hace cada sección del notebook, usa la tabla del módulo 2 como mapa.
- Las secciones del notebook se tomaron de los encabezados documentados en `docs/arquitectura_pipeline.md`. El contenido de cada celda no se revisó una por una al escribir esta guía.

## Mapa general

```mermaid
flowchart LR
    M0[0 Orientación] --> M1[1 Dominio]
    M1 --> M2[2 Pipeline]
    M2 --> M3[3 Auditoría y normalización]
    M3 --> M4[4 QA/QC]
    M4 --> M5[5 Consolidación]
    M5 --> M6[6 Días sobre 15 µg/m³]
    M6 --> M7[7 Línea base y fuga]
    M7 --> M8[8 Exportación]
    M8 --> M9[9 Estado y pendientes]
    M9 --> M10[10 Preparar etapa 2]
```

| # | Módulo | Tiempo |
|---|---|---|
| 0 | Orientación | 1 h |
| 1 | Dominio: calidad del aire y la fuente | 1,5 h |
| 2 | Arquitectura del pipeline | 2 h |
| 3 | Auditoría y normalización (secciones 6–9) | 2,5 h |
| 4 | QA/QC (sección 10) | 3 h |
| 5 | Consolidación, partición y cobertura (secciones 11–15) | 2 h |
| 6 | Días sobre 15 µg/m³ (sección 16) | 1,5 h |
| 7 | Línea base, persistencia y fuga (sección 17) | 3,5 h |
| 8 | Exportación y conclusiones (secciones 18–19) | 1 h |
| 9 | Estado, decisiones y pendientes | 2 h |
| 10 | Conceptos previos a la etapa 2 | 2 h |
| | **Total** | **22 h** |

---

## Módulo 0. Orientación (1 h)

**Objetivo:** saber qué problema resuelve el proyecto y qué hay en el repositorio.

**Leer**

1. `README.md`: objetivo, integrantes, estructura y productos. Ojo: apunta a `final.ipynb` y describe carpetas que no existen. Contrástalo con la sección 3 de `docs/arquitectura_pipeline.md`.
2. `docs/README.md`: índice de la documentación.
3. `docs/plan_accion_calidad_aire.md`, secciones 1 a 4: propósito, decisiones de alcance, 12 problemas corregidos y resultado esperado.

**Conceptos:** unidad de análisis (estación-hora), periodo 2021–2025, entrenamiento 2021–2024 y prueba 2025.

**Control de comprensión**

- ¿Por qué la base final tiene exactamente 87.648 filas?
- ¿Qué entra y qué queda fuera del alcance de la etapa 1?

---

## Módulo 1. Dominio: calidad del aire y la fuente (1,5 h)

**Objetivo:** entender qué se mide, quién lo mide y cómo llegan los datos.

**Leer**

1. `docs/glosario_conceptos.md`, secciones 1 (datos y fuentes) y 4 (contaminantes y meteorología).
2. `docs/diccionario_datos.md`: las 12 variables, sus unidades y el patrón `RAW / valor / VALIDO / MOTIVO`.
3. `data/raw/ambiente_quito/Marco_QAQC_REMMAQ.pdf`: reglas oficiales de validación. Léelo con calma, porque el módulo 4 se apoya en él.
4. `reports/auditoria/catalogo_estaciones.csv` y `diccionario_datos.csv`.

**Conceptos**

- REMMAQ, estación, variable, formato ancho frente a largo.
- PM2.5 y la guía diaria de la OMS de 15 µg/m³.
- Meteorología: TMP, HUM, PRE, VEL, DIR, LLU, RS.
- Ausencia estructural (IUV y PM10) frente a dato faltante.

**Control de comprensión**

- ¿Por qué PM10 e IUV no están en la base y por qué eso no es un error de descarga?
- ¿Por qué la dirección del viento se transforma en seno y coseno?

---

## Módulo 2. Arquitectura del pipeline (2 h)

**Objetivo:** tener el mapa mental completo antes de leer código.

**Leer**

1. `docs/arquitectura_pipeline.md`: diagrama de flujo, tabla de artefactos por paso, secciones del notebook, versionado y dependencias.
2. `docs/plan_accion_calidad_aire.md`, secciones 5 (fases 1 a 3) y 7 (orden del notebook).
3. `notebooks/Project_CalidadAire_final_v3.ipynb`, secciones 1 a 5. Mira su índice antes de leer el detalle.
4. `requirements.txt` y `.gitignore`.

**Mapa de secciones del notebook**

| Sección | Contenido | Módulo |
|---|---|---|
| 1–3 | Objetivo, unidad de análisis, configuración y rutas | 2 |
| 4–5 | Descarga con SHA-256, extracción e inventario | 2 |
| 6–9 | Auditoría, estaciones, tiempo y duplicados | 3 |
| 10 | QA/QC | 4 |
| 11–15 | Selección, consolidación, partición y cobertura | 5 |
| 16 | Días sobre 15 µg/m³ | 6 |
| 17 | Umbral X, persistencia y no fuga | 7 |
| 18–19 | Exportación y conclusiones | 8 |

**Conceptos**

- Idempotencia, SHA-256, inventario de fuentes, caché `.pkl`.
- Notebook monolítico y su deuda técnica (DM-12).
- Qué se versiona en git y qué se regenera (`data/**` está ignorado).

**Control de comprensión**

- ¿Qué pasa si ejecutas dos veces la extracción?
- ¿Por qué el CSV consolidado no está en git?

---

## Módulo 3. Auditoría y normalización (2,5 h)

**Objetivo:** entender cómo se limpian estaciones y tiempo antes de unir nada.

**Leer**

1. `docs/plan_accion_calidad_aire.md`, fases 4 a 7.
2. Notebook `final_v3`, secciones 6 a 9.
3. `docs/glosario_conceptos.md`, sección 3 (tiempo) y los términos "Conflicto de duplicados" y "Vecino".
4. `reports/auditoria/`: `auditoria_archivos.csv`, `auditoria_variable_estacion.csv`, `disponibilidad_*.csv` y las tablas de excepciones temporales y duplicados que haya en la carpeta.
5. `reports/figures/g01_cobertura_estacion_variable.png` y `g02_normalizacion_temporal.png`.

**Conceptos**

- Auditar antes de filtrar: separar falta de cobertura de la fuente y huecos dentro de una serie.
- Normalización de nombres (espacios, tildes, mayúsculas, equivalencias) y por qué importa para filtrar.
- Alineación temporal: redondeo a la hora más cercana con tolerancia y tabla de excepciones (DM-06).
- Hora local `America/Guayaquil` (DM-11).
- Duplicados idénticos frente a conflictos, y por qué no se promedian en silencio.

**Control de comprensión**

- ¿Por qué el filtro de estaciones usa `isin` en lugar de combinar `|` y `&`?
- ¿Qué pierde el análisis si se une por marcas de tiempo exactas?

---

## Módulo 4. QA/QC (3 h)

**Objetivo:** entender cada regla que invalida un dato y poder explicar por qué.

Es el módulo más denso de la etapa 1. Dedícale tiempo.

**Leer**

1. `docs/plan_accion_calidad_aire.md`, fase 8.
2. Notebook `final_v3`, sección 10 completa: parámetros (10.1), vecinos y rachas (10.2), umbrales estadísticos (10.3), aplicación (10.4), resumen (10.5) y ceros y negativos (10.6).
3. `Marco_QAQC_REMMAQ.pdf`, cruzado con los códigos `_MOTIVO` (pendiente R-5).
4. `docs/glosario_conceptos.md`, sección 2 completa.
5. `docs/diccionario_datos.md`, sección "Valores de `_MOTIVO`".
6. `reports/figures/g03_qaqc_invalidados.png` y las tablas de resumen QA/QC en `reports/auditoria/`.

**Conceptos**

- Dato crudo, validado y motivo (DM-07). Invalidar frente a eliminar.
- Rango físico, salto, racha constante, valor atípico por MAD.
- Cero válido frente a faltante.
- Umbrales estadísticos calculados solo con datos hasta 2024, para no filtrar información de 2025.
- Caso a revisar: los `SALTO` en radiación solar pueden ser nubes reales.

**Control de comprensión**

- ¿Por qué una racha de 24 h se reporta pero no se invalida?
- ¿Por qué los umbrales MAD se calculan solo con entrenamiento?

---

## Módulo 5. Consolidación, partición y cobertura (2 h)

**Objetivo:** entender cómo se llega a la base final y cómo se mide su calidad.

**Leer**

1. `docs/plan_accion_calidad_aire.md`, fases 9 a 12 y la sección 6 (validaciones automáticas).
2. Notebook `final_v3`, secciones 11 a 15.
3. `docs/diccionario_datos.md` completo.
4. `docs/glosario_conceptos.md`: cuadrícula horaria, horas-estación, cobertura, racha de faltantes, partición.
5. `data/processed/consolidated/calidad_aire_centro_belisario_2021_2025_horaria_validada.csv`: ábrelo en pandas y verifica filas, columnas y claves.
6. `reports/figures/g04_disponibilidad_mensual.png` y `g05_serie_pm25_particion.png`.

**Conceptos**

- Cuadrícula completa y reindexado: las horas sin medición existen como nulos explícitos (DM-08).
- 2024 es bisiesto: 8.784 horas.
- `PARTICION` se deriva de la fecha (DM-05).
- Los denominadores son las horas esperadas, no el número de filas.

**Práctica sugerida**

```python
import pandas as pd

df = pd.read_csv(
    "data/processed/consolidated/"
    "calidad_aire_centro_belisario_2021_2025_horaria_validada.csv",
    parse_dates=["HORA"],
)
assert len(df) == 87_648
assert not df.duplicated(["ESTACION", "HORA"]).any()
print(df["PARTICION"].value_counts())  # 70.128 y 17.520
print(df.groupby("ESTACION")["PM2.5_VALIDO"].mean())
```

**Control de comprensión**

- ¿Cuál es la diferencia entre `SIN_MEDICION` y un valor invalidado por una regla?
- Si Centro tiene 42.000 horas válidas de PM2.5, ¿cuál es su cobertura y sobre qué denominador?

---

## Módulo 6. Días sobre 15 µg/m³ (1,5 h)

**Objetivo:** entender la primera métrica de dominio y su sensibilidad.

**Leer**

1. Notebook `final_v3`, sección 16.
2. `docs/decisiones_metodologicas.md`, DM-09.
3. `reports/auditoria/dias_superan_15ugm3_estacion_anio.csv` y `..._estacion_mes.csv`.
4. `reports/figures/g06_dias_superan_mes_anio.png` y `dias_superan_15ugm3_estacion_anio.png`.

**Conceptos**

- Promedio de 24 h y guía diaria de la OMS 2021.
- Día válido: al menos 18 horas válidas. Es un supuesto propio, no de la OMS.
- Sensibilidad al criterio de día válido y a umbrales más exigentes (25 y 50 µg/m³).
- Cambio de régimen: en 2025 los días sobre 15 µg/m³ bajaron (pendiente N-10).

**Control de comprensión**

- ¿Por qué importa que haya muchos días positivos para evaluar el F1?
- ¿Qué cambia si el día válido exige 20 horas en lugar de 18?

---

## Módulo 7. Línea base, persistencia y fuga (3,5 h)

**Objetivo:** entender cómo se mide si un futuro modelo será útil y cómo se evita la trampa de usar datos del futuro.

Este módulo conecta la etapa 1 con la etapa 2.

**Leer**

1. `docs/justificacion_exclusion_pronosticos_externos.md` y DM-01.
2. Notebook `final_v3`, sección 17: parámetros (17.1), muestras (17.2), prueba de no fuga (17.3), validación 2022–2024 (17.4), cálculo de X (17.5) y congelamiento de X (17.6).
3. `docs/glosario_conceptos.md`, sección 5 (pronóstico y modelado) y sección 8 (riesgos).
4. `docs/decisiones_metodologicas.md`, DM-10 (horizonte `HORIZONTES = {"D+1 (24 h)": 2, "D+2 (48 h)": 3}`).
5. `reports/auditoria/umbral_mejora_persistencia.json`, `mejora_validacion_2022_2024.csv` y `mejora_validacion_2022_2024_por_estacion.csv`.

**Conceptos**

- Pronóstico, horizonte y emisión a las 00:00 del día D.
- Escenario diagnóstico frente a operativo.
- Fuga de información y la prueba automática que altera datos desde la emisión.
- Persistencia (misma hora del último día completo) y climatología (promedio por estación, mes y hora).
- Mejora sobre la persistencia y umbral X, congelado antes de mirar 2025.
- Validación cronológica con ventana expansiva y pliegues anuales.
- Solo rezagos, ventanas históricas y calendario, sin pronóstico meteorológico.

**Atención:** la climatología ya supera a la persistencia en un 15 a 25 % según el glosario. Un modelo que solo aprenda el ciclo mes-hora cumpliría la hipótesis sin aportar más. Por eso el plan propone un umbral adicional (17.7, aún no implementado).

**Control de comprensión**

- ¿Por qué ERA5 no sirve como covariable futura?
- ¿Qué verifica la prueba de no fuga y por qué se hace sobre los predictores?
- ¿Por qué X se congela antes de evaluar 2025?

---

## Módulo 8. Exportación y conclusiones (1 h)

**Objetivo:** ver cómo se cierra el notebook y cómo se evita que las conclusiones se desactualicen.

**Leer**

1. Notebook `final_v3`, secciones 18 y 19.
2. `docs/plan_accion_calidad_aire.md`, fases 13 y 14 y la sección 9 (definición de terminado).
3. `reports/auditoria/metadatos_ejecucion.json` si existe.

**Conceptos**

- Conclusiones con cifras calculadas, nunca escritas a mano.
- Metadatos de ejecución: fecha y parámetros.

**Control de comprensión**

- ¿Por qué se descartó la cifra de 243.312 registros?
- Las conclusiones no mencionan X (pendiente N-2). ¿Cómo la agregarías?

---

## Módulo 9. Estado, decisiones y pendientes (2 h)

**Objetivo:** saber qué está firme, qué es deuda y qué hay que decidir.

**Leer**

1. `docs/decisiones_metodologicas.md` completo (DM-01 a DM-12).
2. `docs/pendientes_y_hallazgos.md`: prioridad alta, media, baja y hallazgos R-1 a R-5.
3. `reports/informes/Informe_1_consistencia_interna_anteproyecto.md`.
4. `reports/informes/Informe_2_coherencia_anteproyecto_vs_notebook.md`.
5. `reports/informes/Plan_respuesta_observaciones_anteproyecto.md` y `Plan_accion_observaciones_3ra_version.md`.
6. Anteproyecto en `reports/informes/` (la versión más reciente, 2da o corregido).

**Conceptos**

- Coherencia entre anteproyecto y código.
- Decisiones abiertas: horizonte D+1 (N-1), esquema de validación (I-7/N-3), variante del método conforme (I-10).
- Deuda técnica: `src/calidad_aire/` y `tests/` vacíos (N-6, R-3), README desactualizado (R-1, R-2).

**Control de comprensión**

- ¿Cuáles tres pendientes bloquean el modelado?
- ¿Por qué el método conforme estándar no sirve tal cual en series temporales?

---

## Módulo 10. Conceptos previos a la etapa 2 (2 h)

**Objetivo:** llegar al modelado con las herramientas conceptuales listas.

**Leer**

1. `docs/glosario_conceptos.md`, secciones 6 (métricas) y 7 (incertidumbre).
2. Referencias del anteproyecto sobre predicción conforme en series temporales.

**Conceptos**

- Gradient boosting (`HistGradientBoostingRegressor`) y un modelo por horizonte.
- MAE, RMSE, precisión, recall, F1, puntaje de Brier.
- Probabilidad de excedencia e intervalos de predicción.
- Predicción conforme, intercambiabilidad y variantes para series (ACI, EnbPI, calibración cronológica).
- Nivel nominal de cobertura del 90 %.

**Control de comprensión**

- ¿Qué indicador evalúa si las probabilidades están bien calibradas?
- ¿Cómo calibrarías un intervalo conforme usando 2022–2024 sin romper el orden temporal?

---

## Qué ignorar al principio

| Archivo | Motivo |
|---|---|
| `notebooks/Project_CalidadAire_final.ipynb`, `final_v2`, `final_graficos`, `v2.0` y `legacy/v1.0` | Versiones históricas. El canónico es `final_v3`. |
| `data/interim/cache/*.pkl` | Caché regenerable. |
| `src/project_calidad_aire.egg-info/` | Metadatos de instalación. |
| `.claude/agents/` | Agentes de apoyo. Léelos solo si quieres reproducir el flujo de revisión. |

## Recorrido rápido (3 h)

Si solo necesitas la idea general:

1. `README.md` (10 min).
2. `docs/arquitectura_pipeline.md` (30 min).
3. `docs/decisiones_metodologicas.md` (40 min).
4. Índice del notebook `final_v3` y secciones 10, 15 y 17 (1 h 10 min).
5. `docs/pendientes_y_hallazgos.md`, prioridad alta (30 min).
