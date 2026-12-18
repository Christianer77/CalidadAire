# 07. Metodología y desarrollo

*Fuente: Doc. capítulo 3 y Anexo B.*

## 7.1 Flujo por fases (Doc. §3.1, Tabla 3.1)
| Fase | Contenido | Estado |
|---|---|---|
| 1 Adquisición y auditoría | 14 archivos de variables + marco QA/QC de la REMMAQ; inventario con SHA-256 | Completa |
| 2 Normalización | Nombres de estación, alineación horaria, duplicados | Completa |
| 3 QA/QC y consolidación | Reglas de calidad, selección de Centro y Belisario, exclusión de IUV y PM10, base 2021–2025, partición | Completa |
| 4 Auditoría final y descriptivos | Cobertura, faltantes, proporción de días sobre 15 µg/m³ | Completa |
| 5 Características y líneas base | Muestras por horizonte, no fuga, persistencia, climatología, estadístico, margen X | Completa |
| 6 Modelado y congelación | LightGBM, diagnóstico, margen Z, intervalos, probabilidades, no fuga ampliada, configuración congelada | Completa |
| 7 Evaluación única de 2025 | Verificación del sello, entrenamiento final 2021–2024, una lectura de 2025, métricas | Completa |
| 8 Prototipo | App de consulta en modo repetición | Completa, modo repetición |

Todo corre en **un único cuaderno de Python** (`notebooks/Project_CalidadAire_final_v3.ipynb`). Principio rector: cada decisión que depende de los datos se toma con 2022–2024 y se congela antes de abrir 2025. Las tablas de modelado se filtran a 2024 como máximo y una función detiene la ejecución si encuentra un año posterior (§3.1).

## 7.2 Datos (Doc. §3.2)
- **Fuente:** REMMAQ (Secretaría de Ambiente del MDMQ), portal de datos abiertos. Variables: CO, DIR, HUM, IUV, LLU, NO2, O3, PM10, PM2.5, PRE, RS, SO2, TMP, VEL.
- **Base consolidada:** 87.648 horas-estación (43.824 por estación; 1-ene-2021 00:00 a 31-dic-2025 23:00, UTC−5), 52 columnas (4 de identificación y 4 por cada una de 12 variables: dato original, validado, indicador de validez y motivo). Entrenamiento: 70.128 filas (2021–2024); prueba: 17.520 (2025).
- **Sin imputación:** las horas sin medición quedan como nulos explícitos.
- **IUV y PM10 no están** en la base: son ausencias estructurales de la fuente para Centro y Belisario (IUV solo en Jipijapa; PM10 solo en Carapungo, San Antonio y Tumbaco).
- **Cobertura:** PM2.5 85.131 de 87.648 horas válidas (97,13 %; Belisario 97,11 %, Centro 97,15 %); meteorología 97,87 %–98,76 %; auxiliares 92,37 %–95,53 %. Racha más larga sin PM2.5: 84 h (Belisario) y 80 h (Centro). NO2 de Centro: racha de 726 h y cobertura 68,06 % en 2025 (Tablas 3.3 y 3.4).
- **Frecuencia de excedencia 2021–2024:** ver archivo 12 (Tabla 3.5).

## 7.3 Preparación (Doc. §3.3)
- **Normalización de tiempo:** cada marca se asigna a la hora en punto más cercana si la diferencia es ≤ 5 minutos. 338.057 registros tenían marca no exacta, con desviación máxima de 32,9 s; ninguno quedó fuera de la tolerancia.
- **Duplicados:** 122.212 combinaciones duplicadas en todas las fuentes (110.640 idénticas, 11.572 en conflicto, que no se promedian). Dentro del alcance (Centro y Belisario, 2021–2025) **no hay conflictos**.
- **QA/QC:** reglas del marco de la REMMAQ más decisiones propias. En contaminantes se invalida un valor solo si cumple **dos o más** criterios (fuera de rango físico; > 7 MAD de la mediana; bajo percentil 0,5 o sobre 99,5; pico aislado > 4 MAD). En meteorología se invalida por límite físico o salto imposible; dirección del viento también si se repite 6 h o más. Los umbrales estadísticos usan datos hasta 2024.
- **Resultado QA/QC:** 1.077 observaciones invalidadas en las estaciones objetivo; 738 son de radiación solar (regla de salto; pueden coincidir con nubosidad real); PM2.5 tuvo 104 (0,12 %) (Tabla 3.7).
- Un valor invalidado **conserva su valor original y su motivo**; la fila no se elimina.
- **Limitación honesta:** los umbrales estadísticos incluyen años posteriores al pliegue de 2022; el efecto no se cuantificó (nota de Tabla 3.7).

## 7.4 Variables y diseño de muestras (Doc. §3.4)
- **Unidad:** una hora objetivo en una estación; emisión 00:00 con datos hasta 23:00 de D−1.
- **27 predictores operativos** (Tabla 3.8): estación (1); PM2.5 rezagado a la misma hora en D−1, D−2 y D−7 (3); PM2.5 resumido: media y máximo del último día y media de 7 días (3); meteorología a la misma hora del último día: TMP, HUM, VEL, PRE, RS, LLU, seno y coseno de DIR (8); meteorología resumida del último día (8); calendario: hora, día de la semana, mes, fin de semana (4).
- Los contaminantes auxiliares y la meteorología de la hora objetivo **no** están en el modelo operativo.
- **Prueba de no fuga** (Tabla 3.9): 70 casos, 0 fugas, 0 controles positivos fallidos.

## 7.5 Validación cronológica (Doc. §3.4, Tabla 3.10)
| Pliegue | Entrena | Valida | Filas entrenamiento | Horas evaluadas D+1 | D+2 |
|---|---|---|---|---|---|
| 1 | 2021 | 2022 | 17.160 | 16.378 | 16.379 |
| 2 | 2021–2022 | 2023 | 34.080 | 16.893 | 16.877 |
| 3 | 2021–2023 | 2024 | 51.265 | 16.100 | 16.031 |

Hueco de 48 h entre entrenamiento y validación. Solo se evalúan las horas con valor observado y persistencia, así todos los métodos se comparan en las mismas filas.

## 7.6 Líneas base (Doc. §3.4, §3.5)
- **Persistencia:** sin entrenamiento.
- **Climatología:** solo con horas de entrenamiento del pliegue; si falta una combinación estación–mes–hora, usa el promedio de estación y hora.
- **Modelo estadístico:** OLS (statsmodels 0.15.0), uno por estación, horizonte y pliegue; 23 predictores numéricos + 23 indicadores de hora + 11 de mes; predicciones negativas se llevan a 0. **No se usó ARIMA**: con emisión a las 00:00 y horizontes de 24–71 h un ARIMA horario solo reproduciría el ciclo diario medio, equivalente a la climatología.
- **Diagnóstico:** mismo LightGBM y pliegues + las 8 variables meteorológicas de la hora objetivo.

## 7.7 Modelos (Doc. §3.5)
- **LightGBM 4.7.0**, `objective = l1` (coherente con el MAE). Fijos: subsample 0,8 (frecuencia 1), colsample_bytree 0,8, reg_lambda 1,0, random_state 42, modo determinista.
- **Búsqueda:** 12 configuraciones (hojas 15/31/63; tasa y árboles 0,05×300 o 0,03×600; mínimo por hoja 50/200). Criterio: menor MAE promedio de 6 casos en validación. **Elegida la configuración 8:** 31 hojas, tasa 0,03, 600 árboles, 200 mínimo por hoja; MAE 7,0305 µg/m³ (Tabla 3.12).
- La búsqueda es optimista (la misma validación elige y evalúa), pero la diferencia entre mejor y peor configuración es 0,015 µg/m³.
- **HGB** (contraste): pérdida L1, tasa 0,05, 300 iteraciones, profundidad máx. 6, 50 mínimo por hoja; fijó X.

## 7.8 Incertidumbre (Doc. §3.5)
- **Intervalos 90 % con ACI:** calibración con residuos absolutos horarios del pliegue anterior por estación y horizonte (2022 calibra 2023; 2023 calibra 2024). Por eso **2022 no tiene intervalos**. α = 0,10, γ = 0,005, retraso k = 2 (D+1) y k = 3 (D+2). El límite inferior no puede ser negativo.
- **Probabilidad de excedencia:** promedio diario pronosticado + error diario con signo del pliegue anterior (corrige el sesgo de promediar medianas horarias por entrenar con L1). Probabilidad = proporción de valores que superan el nivel. Alerta con p ≥ 0,5 (no se optimiza). Solo hay probabilidades para 2023 y 2024.
- **Nivel de 25 µg/m³:** sin F1 (con 0 a 27 días por estación y año, un día cambia el F1 varios puntos). Se evalúa con Brier y BSS, agrupando 2023 y 2024, con IC y número de eventos, sin criterio de aprobación.
- **Tolerancia declarada:** la calibración de los primeros días de cada año incluye uno o dos errores diarios cuyo día objetivo aún no se conoce a la emisión; efecto mínimo.

## 7.9 Protocolo de la evaluación única 2025 (Doc. §3.6)
1. **Comprobación previa:** se recalcularon las huellas SHA-256 de 7 archivos y coincidieron; el cuaderno hasta la sección sellada es idéntico a la copia sellada; el entorno coincidió.
2. **Lectura de parámetros congelados:** X = 15 %, Z = 0 %, configuración 8, nivel 0,90, γ = 0,005, retrasos 2 y 3, corte 0,5, niveles 15 y 25, 18 h mínimas, 1.000 remuestras con bloques de 7 días.
3. **Entrenamiento final** una sola vez con datos hasta el 29-dic-2024 23:00 (hueco de 48 h): 33.920 filas Belisario y 33.990 Centro por horizonte.
4. **Lectura única de 2025.** El registro de ejecución consigna una lectura de 2025 y ninguna ejecución anterior.
5. **Intervalos y probabilidades** calibrados con residuos del pliegue 2024.
6. **Registro** de tablas, figuras y bitácora. Nada se modificó después.
- **Tamaño de la prueba** (Tabla 3.14): D+1 Belisario 8.446 horas pareadas y 349 días válidos evaluados (140 sobre 15; 5 sobre 25); D+1 Centro 8.340 y 343 (92; 1); D+2 Belisario 8.420 y 347 (140; 5); D+2 Centro 8.378 y 344 (91; 1).

## 7.10 Reproducibilidad (Doc. Anexo B)
- Python 3.14.3, pandas 3.1.1, numpy 2.5.4, scikit-learn 1.9.1, LightGBM 4.7.0, statsmodels 0.15.0. Semillas: 42 base; 43 a 47 para remuestreos y pruebas.
- Cuaderno sellado: 145 celdas (huella bc3a1dde…); al iniciar la evaluación 174 celdas (huella 22260a1b…); después de evaluar **no se modificó**. Secciones 1–28 selladas antes de 2025; evaluación en secciones 29–34.
- **Observación declarada:** el archivo CO.xlsx en disco difiere del inventario original (7.321.918 bytes frente a 9.359.019) aunque el comprimido tiene la misma huella; la huella de los datos de modelado (70.128 filas 2021–2024) no cambió.
- Modelos entrenados con 2021–2024: diez, en `models/`. Resultados en `reports/auditoria/`; figuras en `reports/figures/`.

## 7.11 Prototipo (Doc. §3.6)
- App Streamlit en **modo repetición**: lee archivos ya guardados de la evaluación de 2025; no carga modelos ni emite pronósticos en tiempo real. El usuario elige estación, horizonte (D+1/D+2) y día de 2025; ve pronóstico del promedio diario, probabilidad de superar 15 µg/m³, decisión de alerta (p ≥ 0,5), observado y pronóstico horario con intervalo del 90 %.
- 1.383 combinaciones válidas de 1.460; las 77 restantes se excluyen por observado diario insuficiente.
- Advertencia visible: prototipo experimental; no usar para decisiones de salud pública.
- **Demostración de reproducción:** para el 15-ene-2025 carga los modelos en solo lectura, reconstruye los 27 predictores y compara: las 96 predicciones coinciden (diferencia máxima nula frente a tolerancia 1×10⁻⁶); los modelos conservaron su SHA-256.
- URLs: repositorio `https://github.com/christianeruiza1977/tesis_calidad_aire_DMQ`; app `https://tesiscalidadairedmq-zecttazyvmkrjtxwgos4cq.streamlit.app/`.

## 7.12 Mini-esquema para dibujar en la defensa
```
Datos REMMAQ 2021-2025 → QA/QC → base horaria (2 estaciones)
   2021 ─ 2022 ─ 2023 ─ 2024 ─┬─ 2025
   [entrena/valida expansiva]  │ [prueba única, congelada y sellada]
         ↓ fija X, Z, config. 8, calibración
Emisión 00:00 → 27 predictores → LightGBM (1 por horizonte) → D+1 y D+2
   → intervalo 90 % (ACI) + probabilidad de superar 15 µg/m³ → alerta si p ≥ 0,5
```
(Esquema mío para estudiar, construido con §3.1, §3.4 y §3.5.)
