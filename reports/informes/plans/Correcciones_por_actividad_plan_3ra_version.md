# Correcciones por actividad (sección 9 del plan de la 3ra. versión)

**Fecha:** 6 de noviembre de 2026
**Documento que se corrige:** `Plan_accion_observaciones_3ra_version.md`, sección 9 (Actividades).
**Insumos revisados:** el plan; `Project_CalidadAire_final_v3.ipynb` (80 celdas, leídas una por una); `Anteproyecto_Titulo_Maestria_UIDE (3ra version).pdf` (18 páginas, documento base definitivo; la primera versión de este archivo se redactó sobre el `.docx` de la 2da versión); `requirements.txt`; `Observaciones anteproyecto (3ra. version).pdf`.

**Cómo leer este archivo.** Primero van los hallazgos transversales (sección 1), que cambian el plan. Después, cada actividad tiene cuatro partes: *Corrección al plan* (qué estaba mal o incompleto), *Pasos* (qué hacer, con celdas y nombres exactos), *Aceptación* (cómo se sabe que terminó) y *Estado real (3ra versión)* cuando aplica. Las decisiones se renombran **DEC-n** para no confundirlas con las actividades D1–D8. Los números de celda son índices base 0 del notebook v3 original; al insertar las celdas nuevas, los índices desde la 73 se desplazan.

---

## 1. Hallazgos transversales

| # | Hallazgo | Efecto sobre el plan |
|---|---|---|
| T1 | **La regla de Z quedaba ambigua y sin fecha de congelación.** El plan traía la fórmula y una tabla de decisión (sección 10), pero V1 (día 7) decía "decidir la redacción según Z", y no fijaba el redondeo ni el momento en que la regla se congela. El propio notebook (celda 61) dice que la regla es "definida de antemano, no se cambia después". | Nueva actividad **A0** (día 1): se fija por escrito la regla, el redondeo, la tabla de decisión y las definiciones *antes* de ejecutar A2. V1 pasa a aplicar la regla, no a elegirla. |
| T2 | **El Brier necesita probabilidades y el notebook solo produce puntos.** `evaluar_pliegue` (celda 69) devuelve `PREDICCION` puntual con pérdida `absolute_error`. No existe código de probabilidad de excedencia, cuantiles, conforme ni clasificador (verificado). Tampoco hay conjunto de calibración (la celda 61 lo declara "no definido"). | A3 no se puede ejecutar como estaba escrita. Se rediseña (sección 2, A3) y aparece la decisión **DEC-7** (cómo obtener la probabilidad). |
| T3 | **El notebook nunca evalúa 2025.** `datos_modelado` es `base_horaria[ANIO < 2025]` (celda 63) y `muestras_por_horizonte` solo cubre 2021–2024. | A2 y A3 producen resultados de **validación 2022–2024**. Todo indicador "en 2025" (hipótesis, objetivos 3 a 5) es diseño para la Etapa 2, no algo que el cuaderno v4 reporte. Hay que decirlo así en el documento. |
| T4 | **El redondeo del notebook es de 5 puntos** (`REDONDEO_PUNTOS = 5`, celda 63; `umbral_x = floor(candidato/5)*5`). Con ese redondeo, cualquier Z menor que 5 % queda en 0. La tabla de decisión del plan (DEC-1: "Z ≥ 3 %") es incoherente con eso. | A0 fija un redondeo propio para Z de **1 punto** y lo declara; el de X no se toca. |
| T5 | **Precisión sobre el tamaño de celda (plan, sección 3):** el plan dice "entre 60 y 120 observaciones" por celda, cifra válida para 2 a 4 años de entrenamiento. Los pliegues de validación tienen **1, 2 y 3 años** de entrenamiento: ~30, ~60 y ~90 por celda (verificado: medianas 30, 60 y 90; mínimos 25, 54 y 79; las 576 celdas están pobladas, así que el respaldo de A0 no se usará en validación). Solo la prueba de 2025, con 4 años, tendría ~120. | Corregir la frase del plan. En A1 se reporta el tamaño de celda por pliegue y se declara la limitación del pliegue 2022. |
| T6 | **Colisión de nombres:** el plan usa D1–D8 para actividades y D1–D6 para decisiones, y el cronograma dice "D5 de decisiones". | Decisiones renombradas **DEC-1 a DEC-6** (más DEC-7 a DEC-11 nuevas, ver sección 3). |
| T7 | **La 2da versión no contenía lo que las actividades D suponen.** La 3ra versión real ya está en el repositorio. | Las actividades D se ajustan al estado real de la 3ra: ver sección 1b. |
| T8 | **Restricciones de integración en el notebook:** (i) las celdas 50, 76 y 78 tienen `assert` sobre `base_horaria` (87 648 filas; columnas = diccionario de datos), así que no se le agregan columnas ni filas; (ii) la celda 74 compara con `assert` las claves `horizontes`, `anios_validacion`, `gap_horas`, `hiperparametros_gb`, `bootstrap` de su JSON; (iii) el `generador` de la celda 71 se consume en secuencia, y insertar otro bootstrap antes de él cambiaría los índices y el P10, con riesgo de mover X (margen actual ≈ 2,6 puntos: peor caso 17,64 % frente a 15 %). | Todo código nuevo va **entre las celdas 72 y 73**, con `np.random.default_rng` propio, DataFrames propios y un JSON propio. No se edita ninguna celda existente de las secciones 4 a 17, salvo el texto de la celda 61. Las celdas 1, 3, 4 y 79 se editan solo en A5, y la celda de verificación de cifras va justo antes de la 79. La celda 0 no necesita cambios. |
| T9 | **Las cifras de las conclusiones (celda 79) están escritas a mano**, no generadas. | A5 añade una celda de `assert` que compara cada cifra citada con su origen. |
| T10 | **Faltan en el notebook los conteos de días sobre 25 µg/m³.** La sección 16 solo cuenta sobre 15. Las cifras de 25 del plan salieron de un script externo, y el propio plan exige que toda cifra salga del notebook. | Se agrega a A3 una tabla de días sobre 15 y sobre 25 (con fila total 2021–2025), generada en el notebook entre las celdas 72 y 73. `contar_dias_que_superan` (celda 58) usa el global `UMBRAL_PM25_DIARIO = 15`, así que hace falta una función nueva con el umbral como parámetro. |

**(Superado por la sección 1b, que usa la 3ra versión real.) Estado de la 2da versión frente a lo que cada actividad supone (T7):**

| Actividad | Qué supone el plan | Qué hay en la 2da versión |
|---|---|---|
| D1 | Hipótesis con persistencia y 15 % | Hipótesis antigua: MAE "inferior al de una línea base temporal de referencia predefinida en al menos uno de los horizontes". Los 6 objetivos no tienen indicador ni plazo. |
| D2 | Marco teórico existente al que añadir | **No existe** sección de Marco Teórico; solo aparece como título en el bosquejo. |
| D3 | Descripción de datos con cifras | **No hay cifras reales**: solo "máximo teórico aproximadamente de 88.000 observaciones". No hay 15 µg/m³, 25 µg/m³ ni porcentajes de días. |
| D4 | Pasajes absolutos a matizar | Sí están: "ningún estudio… y hoy se desconoce", "No existe evidencia publicada… veinticuatro, cuarenta y ocho o setenta y dos horas". También persiste "pronósticos meteorológicos" en la Definición [P12] y la Justificación [P18]; el Vacío 1 [P111] habla de "pronósticos disponibles con antelación" y de un "experimento pareado". |
| D5 | Faltan 4 referencias | Faltan OMS, Gibbs y Candès y Acuerdo 097-A; **Valencia sí está** en la lista pero se cita como "En 2020, Valencia aplico…" (sin "et al.", sin tilde). Rybarczyk y Zalakeviciute (2018) está en la lista y **no se cita**. Mora González no tiene URL. |
| D6 | Frase repetida de Valencia | **No está repetida** en la 2da. |
| D7 | Numeración 1.4/1.5/1.6 | Hay "2.2 Estado del Arte" y "2.2 Dataset" duplicados; el bosquejo está dentro del capítulo 2 como 2.1; solo 6 títulos usan estilo `Heading`; "CAPITULO" y "CAPÍTULO" mezclados. |
| D8 | Oración sin verbo | **Ya tiene verbo** ("se examinará") en la 2da. |

---

## 1b. Actualización con la 3ra versión real (6-nov-2026)

Documento base definitivo: `Anteproyecto_Titulo_Maestria_UIDE (3ra version).pdf` (18 páginas). Notebook definitivo: `Project_CalidadAire_final_v3.ipynb` (sin cambios desde el 24-oct, así que el análisis de celdas sigue vigente). Lo que sigue **reemplaza** a la tabla T7 y a los "Paso 0" de las actividades D.

**Numeración real de la 3ra:** capítulo 1 con 1.1 a 1.6; capítulo 2 con "2.1 Bosquejo", "2.2 Estado del Arte", "2.3 Marco Teórico", "2.4 Dataset o fuente de datos" y "2.5 Descripción de Dataset". El bosquejo anuncia 1.4.1 y 1.4.2, 2.1 Estado del Arte, 2.2 Marco Teórico, 2.3 Terminología (que no existe en el cuerpo) y el dataset en 3.2.

| Actividad | Qué dice la 3ra real | Ajuste |
|---|---|---|
| D1 | Hipótesis (1.5) con 15 % frente a persistencia y "covariables meteorológicas y contaminantes auxiliares". Los 6 objetivos ya tienen indicador y plazo. El 3 compara con persistencia, modelo estadístico y modelo diagnóstico (ya no menciona la persistencia estacional). El 5 es "Estimar la probabilidad… F1 mayor que el de la persistencia, en 2025". | Añadir climatología; resolver N1 y N4 (abajo). |
| D2 | **El Marco Teórico ya existe** (2.3, nueve párrafos), incluido "Regla horaria a diaria" y la inferencia conforme adaptativa (Gibbs y Candès, 2021). "Líneas base y métricas" solo define la persistencia y termina en "precisión, exhaustividad, entre otros". | Solo añadir climatología, F1, Brier y BSS, y la regla de alerta. |
| D3 | 2.5 ya trae las cifras del 15 (45,2 % y 41,0 %) y menciona el nivel de 25 (3,0 % y 2,3 %) solo como frecuencia. | Añadir eventos por año y remitir al método. |
| D4 | 1.2: "Ningún estudio sobre Quito…", "hoy se desconoce", "No existe evidencia publicada…". Vacío 4 (2.2): "veinticuatro, cuarenta y ocho horas" (se quitó el "setenta y dos" y quedó una coma sin conjunción). Vacíos 1 y 2 conservan absolutos. | Matizar; corregir la conjunción. |
| D5 | Lista de 10 entradas. **Faltan** Valencia (citada en 2.2), OMS, Gibbs y Candès y el Acuerdo 097-A (citados en 2.3 y 2.5). Rybarczyk (2018) ya fue retirada. Mora González ya trae URL. Brier no está citado todavía. | Añadir 4 entradas (más Brier si D2 lo cita). |
| D6 | **Confirmado:** en 2.2, "La línea determinista", la frase sobre el inventario de emisiones aparece dos veces. Ya dice "Valencia et al. (2020) aplicaron". | Borrar la repetición. |
| D7 | Tres listas de numeración distintas (1.x, bosquejo y 2.x, "Descripción de Dataset") y un título con número tecleado (2.4); "CAPITULO" sin tilde en los capítulos 1, 2, 4 y 5; "2.1 Bosquejo" dentro del capítulo 2; Dataset en 2.4 y 2.5. | Ver D7. |
| D8 | **Confirmado** en 1.3: "La posibilidad de generar intervalos de incertidumbre y probabilidades de excedencia del nivel guía diario de PM2.5 a partir de los pronósticos horarios y de la distribución de los errores de calibración." No tiene verbo. | Ver D8. |

**Hallazgos nuevos al contrastar la 3ra con el notebook:**

| # | Hallazgo | Acción |
|---|---|---|
| N1 | **La hipótesis (1.5) incluye "contaminantes auxiliares", pero el modelo con el que se fijó X no los usa** (celda 61 del notebook: "la hipótesis solo incluye PM2.5, meteorología y calendario"). Hoy la hipótesis y el X congelado describen modelos distintos. | DEC-10, resuelta: quitar "y contaminantes auxiliares" de la hipótesis; el texto exacto está en D1, paso 6. |
| N2 | **DEC-7 está encaminada, pero el texto de 2.3 es ambiguo.** Suma al promedio pronosticado los errores diarios del conjunto de calibración y dice que se calibra "con períodos anteriores al evaluado", pero también habla de "tramos finales" para calibración (más cercano a la opción a). | Recomendar la opción b, consultarla y congelarla el día 2 (A0); escribir la elección en 2.3 (D2, paso 5). |
| N3 | 2.3 dice "dentro de 2022–2024, se separan tramos finales para validación y calibración", y 1.3 y 2.4 hablan de cuatro conjuntos, pero el notebook valida con **años completos** (2022, 2023, 2024, ventana expansiva). | DEC-11: reescribir 1.3, 2.3 y 2.4 para que describan lo que hace el notebook. |
| N4 | El F1 del objetivo 5 no define el corte de alerta. | DEC-9: alerta si la probabilidad es ≥ 0,5; escribirlo en "Regla horaria a diaria". |
| N5 | La 3ra menciona LightGBM y MAPIE en 1.2 (viabilidad), mientras X se fijó con `HistGradientBoostingRegressor`. | DEC-8 confirmada como discrepancia: declararla. |

---

## 2. Correcciones por actividad

### A0 (nueva). Protocolo previo, antes de ejecutar nada
**Responsable sugerido:** Integrante 1 con revisión del grupo. **Duración:** día 1. **Depende de:** nada.

**Corrección al plan.** No existía. Sin ella, V1 elige la regla mirando Z (T1) y A3 no tiene definiciones (T2).

**Pasos.**
1. Redactar el protocolo como celda **17.5b "Protocolo definido antes de ejecutar"** (se inserta entre las celdas 72 y 73; el nombre evita romper el orden con "17.6 Congelar X") con:
   - **Climatología:** media de `Y` por (`ESTACION`, `MES`, `HORA_DIA`) de la hora objetivo, calculada solo con `HORA < inicio_validacion − GAP_HORAS` (igual que el entrenamiento de `evaluar_pliegue`). Celda vacía: `reindex` y respaldo a la media de (`ESTACION`, `HORA_DIA`), con conteo de casos de respaldo.
   - **Regla de Z:** misma que X (peor caso entre las 6 combinaciones año × horizonte del percentil 10 del bootstrap por bloques de 7 días, 1 000 remuestras), `DESCUENTO_PUNTOS = 0.0`, **`REDONDEO_PUNTOS_Z = 1`** (T4). Si Z ≤ 0 se fija en 0 con aviso, igual que X.
   - **Tabla de decisión (DEC-1), fijada hoy y aplicada sobre `candidato` (el valor *antes* de redondear), no sobre Z:**
     - `candidato ≥ 3 %`: la hipótesis exige Z = `floor(candidato)`.
     - `0 < candidato < 3 %`: la hipótesis exige que el P10 del bootstrap sea mayor que 0, sin margen numérico.
     - `candidato ≤ 0` en algún año u horizonte: no se demuestra superioridad sobre la climatología. La hipótesis no exige margen sobre la climatología; se declara que la superioridad no se demuestra y se reporta la diferencia por estación, año y horizonte como hallazgo, **sin tolerancia numérica** (no se inventa una después de ver los datos). Si el grupo prefiere una tolerancia (por ejemplo, P10 ≥ −2 %), debe fijarse hoy, antes de A2.
     - **Escenario más probable.** Una réplica preliminar hecha por el revisor (otra semilla, mismo método) dio un P10 de −1,63 % en el peor caso (D+2, 2022; estimación puntual −0,66 %) y entre +0,03 % y +3,77 % en los demás. Hay que contar con que se active la tercera rama y preparar desde ya la redacción y la consulta al tutor. Esta cifra no fija nada: Z se calcula en A2.
   - **Evento:** el promedio diario de PM2.5 del día pronosticado supera 15 µg/m³ (principal) o 25 µg/m³ (secundario). Día válido de observación: al menos `HORAS_MINIMAS_DIA_VALIDO = 18` horas con dato. El promedio pronosticado usa las 24 horas del día objetivo.
   - **Método de probabilidad (DEC-7):** ver A3. La 3ra versión (2.3, "Regla horaria a diaria") ya fija el método: promedio de las 24 predicciones horarias más los errores diarios del conjunto de calibración, y proporción de resultados sobre 15 µg/m³. El protocolo debe ser coherente con ese texto.
   - **Referencia del BSS:** frecuencia climatológica de excedencia por estación y mes, calculada con los mismos años de entrenamiento del pliegue.
   - **Criterio del BSS para 15 µg/m³ (objetivo 5), fijado hoy:** BSS mayor que 0 en los pliegues con probabilidad (2023 y 2024 con la opción b); si el intervalo bootstrap incluye 0, se reporta sin afirmar mejora.
   - **Regla de alerta para el F1 del umbral de 15 (DEC-9):** una sola regla, **alerta si la probabilidad es ≥ 0,5**. No se optimiza el corte: maximizar el F1 sobre predicciones dentro de la muestra de entrenamiento sobreajustaría el umbral.
2. **Consulta al tutor (días 1–2) y congelación.** Enviar el día 1 las preguntas sobre DEC-7 y DEC-9 y congelarlas el día 2 con su respuesta; si no responde, se congelan con la recomendación de este archivo y se declara así. Después del día 2 no cambian: no se consultan en V1.
3. **Huella ejecutable.** Un código no puede leer el texto de una celda markdown mientras corre. Guardar el protocolo como constante `PROTOCOLO_17_5B = """..."""` en una celda de código, mostrarla con `display(Markdown(PROTOCOLO_17_5B))` y calcular el SHA-256 de esa constante para el JSON de A2.

**Aceptación.** La celda existe, está fechada y no se modifica después de ejecutar A2 y A3. Si hay que cambiarla, se registra un cambio explícito en la sección de limitaciones.

---

### A1. Climatología por pliegue
**Depende de:** A0.

**Corrección al plan.** (a) "Función y tabla de MAE" no dice dónde ni cómo sin tocar `evaluar_pliegue`. (b) El tamaño de celda era incorrecto (T5). (c) Faltaba el pareado: las horas evaluadas deben ser las mismas que las del MAE de la persistencia.

**Pasos.**
1. Celda de código nueva tras la celda 72. **No** modificar `evaluar_pliegue` ni las celdas 65 a 74.
2. Función `climatologia_por_pliegue(muestras, anio_validacion)`:
   - Entrenamiento = `muestras[(muestras["HORA"] < inicio_validacion − pd.Timedelta(hours=GAP_HORAS)) & muestras["Y"].notna()]`, el mismo filtro de `evaluar_pliegue`.
   - Devuelve `entrenamiento.groupby(["ESTACION","MES","HORA_DIA"])["Y"].mean()` y el conteo por celda.
3. Unir a `resultados_validacion` (salida de la celda 69, ya pareada) usando `ESTACION` y `HORA.dt.month` y `HORA.dt.hour`; crear `resultados_climatologia` con `PRED_CLIMATOLOGIA` y `ERROR_CLIMATOLOGIA = |Y − PRED_CLIMATOLOGIA|`.
4. Asserts: ninguna fila sin climatología tras el respaldo (o contar y declarar los respaldos); mismas filas que `resultados_validacion`; `max(HORA de entrenamiento) < inicio_validacion − 47 h`.
5. Tabla: MAE por horizonte, año y estación para persistencia, climatología y modelo, más tamaño mediano de celda por pliegue.

**Aceptación.** La tabla reproduce, con diferencia máxima de 0,05 µg/m³, los MAE de la sección 2 del plan (por ejemplo Belisario D+1 2022: persistencia 9,14 y climatología 7,32; Centro D+1 2023: 8,41 y 6,73). Las diferencias menores se explican porque el cálculo de referencia excluía solo años completos y el pliegue excluye además 48 h de hueco. `resumen_mejora` y `umbral_x` no cambian.

---

### A2. Margen Z frente a la climatología
**Depende de:** A1 y A0.

**Corrección al plan.** Faltaba especificar: el generador aleatorio nuevo (T8), que el redondeo es 1 punto (T4), que el JSON nuevo es independiente del de X y que el "guardián" contra sobrescritura debe replicarse.

**Pasos.**
1. Reutilizar `indices_por_bloques` y `mejora_porcentual` (celda 71) tal cual. Construir las sumas por día y estación con `ERROR_MODELO` y `ERROR_CLIMATOLOGIA`. Nombrar las variables nuevas con sufijo `_clim` (`fila_peor_clim`, `candidato_clim`, `suma_modelo_clim`, `conteo_clim`…) para no pisar las de la celda 71.
2. `generador_clim = np.random.default_rng(SEMILLA + 1)`. No usar ni avanzar `generador`.
3. Resumen paralelo a `resumen_mejora`: `HORIZONTE, ANIO_VALIDACION, HORAS_EVALUADAS, MAE_MODELO, MAE_CLIMATOLOGIA, MEJORA_PCT, MEJORA_P10_PCT`, y detalle por estación.
4. Z con la regla de A0: `fila_peor` = mínimo del P10; `Z = floor(candidato / 1) * 1`; si `Z ≤ 0`, `Z = 0.0` con aviso.
5. Congelar en `reports/auditoria/umbral_mejora_climatologia.json` con los mismos campos que el de X más `huella_protocolo_a0`, `referencia_x_pct` y el rng usado. Si el archivo existe, afirmar con `assert` que Z, el protocolo y los parámetros coinciden y no sobrescribir; si no coinciden, detener la celda (mismo patrón que la celda 74, que también compara el valor de X). Escribir también `mejora_vs_climatologia_2022_2024.csv` y su versión por estación.
6. Reportar si alguna estación queda peor que la climatología (insumo del objetivo 3: "ninguna estación peor").

**Aceptación.** `umbral_x == 15.0` y el hash de `resumen_mejora` idénticos antes y después; el JSON nuevo existe; 2025 no aparece en ninguna tabla (`assert ANIO_PRUEBA not in ANIOS_VALIDACION`).

---

### A3. Probabilidad de excedencia y Brier skill score (rediseñada)
**Depende de:** A0, A1 y DEC-7.

**Corrección al plan.** Como estaba escrita no se puede ejecutar (T2). Además:
- `evaluar_pliegue` solo devuelve filas pareadas (con `Y` y `PERSISTENCIA`), pero el promedio diario pronosticado necesita las **24 horas** del día. Hay que predecir todas las horas del año de validación, no solo las pareadas.
- La función no devuelve el modelo. Hay que reajustarlo con `HistGradientBoostingRegressor(**HIPERPARAMETROS_GB)`; con `random_state = 42` y `early_stopping = False` el ajuste es determinista y reproduce el de la celda 69.
- Los conteos de días sobre 25 deben salir del notebook (T10).

**Pasos.**
1. **Tabla de días sobre 15 y 25** generada con `promedio_diario` (celda 57): por estación y año, `dias_validos`, `dias_sobre_15`, `dias_sobre_25`, porcentaje, más una **fila total 2021–2025**. `contar_dias_que_superan` (celda 58) usa el global `UMBRAL_PM25_DIARIO = 15`: escribir una función nueva con el umbral como parámetro, sin tocar la existente. Celda nueva entre la 72 y la 73 (no tras la 58: eso desplazaría todos los índices citados). Debe reproducir la tabla de la sección 2 del plan (por ejemplo Belisario 2025: 143 y 5; Centro 2025: 96 y 1; porcentajes totales sobre 25: 3,04 % y 2,28 %; en 2021 hay 0 eventos sobre 25).
2. **Método de probabilidad (DEC-7).** Opciones y recomendación:

| Opción | Cómo | Ventaja | Desventaja |
|---|---|---|---|
| a. Calibración final del entrenamiento | Dentro de cada pliegue se reservan los últimos `CAL_DIAS` (p. ej. 120) del entrenamiento como calibración; se ajusta el modelo con el resto; los residuos del promedio diario de la calibración forman la distribución; P(excede u) = fracción de `pred_dia + residuos > u` | Cubre los 3 pliegues; coincide con el esquema "entrenamiento, validación, calibración" del anteproyecto | **Sesgo (ver abajo)** y entrena con menos datos que el modelo de X |
| b. **Residuos del pliegue anterior (recomendada)** | Los residuos diarios (fuera de muestra) de la validación del año anterior calibran el siguiente: 2022 → 2023 y 2023 → 2024 | Residuos de un año completo, sin tocar el entrenamiento ni el modelo de X | Solo 2 pliegues con probabilidad (2023 y 2024); el pliegue 2022 se reporta solo con métricas puntuales |
| c. Clasificador directo | `HistGradientBoostingClassifier` sobre el evento diario | Simple | Cambia el modelo, no se conecta con el objetivo 4 (intervalos conformes) |

**Por qué la recomendación cambió a la opción b.** Una réplica del revisor independiente con la opción a mostró un sesgo: los últimos 120 días del entrenamiento son de septiembre a diciembre y el PM2.5 es estacional, así que esa ventana no representa los 12 meses a validar; en el pliegue 2022 el modelo ni siquiera ve septiembre a diciembre (entrena con enero a agosto de 2021 descontando la calibración). El residuo medio en calibración fue 0,62, 3,89 y 0,76 µg/m³ frente a 3,73, 1,36 y 1,35 en el año validado (D+1, pliegues 2022, 2023 y 2024). Además, con pérdida `absolute_error` el modelo entrega una mediana horaria, y el promedio de medianas subestima la media diaria, lo que da un residuo positivo sistemático. En esa réplica el BSS osciló de +0,20 a −0,06 para 15 µg/m³ y llegó a −0,51 para 25 µg/m³ (5 a 6 eventos), es decir, dependía del artefacto de calibración. Los residuos de un año completo, calculados fuera de muestra, corrigen ese sesgo por construcción. Declarar el sesgo residual en la celda 79 de todos modos. La 3ra versión (2.3) ya describe este método (errores diarios de calibración sumados al promedio pronosticado) y dice que se calibra "con períodos anteriores al evaluado", lo que coincide con la opción b.

3. Con la opción elegida: predecir todas las horas del año de validación, promediar las 24 horas por día y estación, construir `P_EXCEDE_15` y `P_EXCEDE_25`.
4. **Brier score** `BS = media((p − o)²)` por estación, horizonte y año; **BSS** `= 1 − BS_modelo / BS_referencia` con la referencia de A0. Para el umbral de 15, calcular además el F1 con la regla de alerta de DEC-9 y el F1 de la persistencia (alerta si la persistencia diaria supera 15).
5. **BSS agrupado:** además del cálculo por estación, horizonte y año, calcular el BSS **agrupado** de los pliegues con probabilidad (2023 y 2024 con la opción b) y por umbral, promediando las dos estaciones como hace `mejora_porcentual`. Con 5 a 27 eventos por celda año-estación, el cálculo anual es solo descriptivo; el agrupado es el que sustenta el objetivo 5.
6. **Incertidumbre:** bootstrap por bloques de 7 días con `np.random.default_rng(SEMILLA + 2)`. Informar el intervalo del BSS. Si incluye 0, declararlo. Para el nivel de 25, informar siempre el número de eventos por año y estación; **no** fijar criterio de aprobación.
7. Guardar `bss_excedencia_2022_2024.csv` y la tabla de eventos.

**Aceptación.** El número de eventos observados por año y estación coincide con la tabla del paso 1; el BSS se calcula sobre las mismas filas que el modelo; ningún código usa 2025; X y Z no cambian. Informar que el F1 del umbral de 15 y el BSS de ambos umbrales son de **validación**; su reporte en 2025 es de la Etapa 2.

---

### A4. Prueba de no fuga para climatología y calibración
**Depende de:** A1 y A3 (la parte de residuos).

**Corrección al plan.** "Ampliar la prueba existente" es el mecanismo equivocado. La prueba de la celda 67 altera **entradas posteriores a la emisión** y comprueba que los predictores no cambian. La climatología no tiene entradas posteriores a la emisión: su riesgo es usar **datos de entrenamiento mal recortados** (el año de validación). Hace falta una prueba distinta.

**Pasos.**
1. Celda nueva con generador propio `np.random.default_rng(SEMILLA + 3)` (no reutilizar `generador_prueba`).
2. **Prueba principal:** para cada pliegue, copiar `muestras`, reemplazar `Y` por ruido absurdo (media 500) en todas las filas con `HORA ≥ inicio_validacion − GAP_HORAS`, recalcular la climatología y comprobar **igualdad exacta** con la original.
3. **Control positivo:** alterar un valor de `Y` dentro del entrenamiento y comprobar que la climatología **sí** cambia en esa celda. Sin esto la prueba podría pasar por casualidad.
4. **Calibración (A3, opción b), con un corte distinto al de la climatología:** los residuos que calibran el pliegue 2023 son los de la validación 2022, y son legítimos para cualquier emisión de 2023 (incluidos los días 30 y 31 de diciembre de 2022, que están disponibles antes de la emisión del 1 de enero). Por eso aquí **no** vale el corte con hueco de 48 h del paso 2: daría un falso fallo. Alterar `Y` desde el 1 de enero del año **evaluado** y comprobar que los residuos del año calibrado no cambian; como control positivo, alterar `Y` dentro del año calibrado y comprobar que los residuos sí cambian.
5. Mantener la prueba existente de la celda 67 intacta y re-ejecutarla.

**Aceptación.** Todas las pruebas pasan y el control positivo detecta el cambio; el resumen impreso sigue el formato de la celda 67 ("Casos probados: N | con fuga: 0 | control positivo sin cambio: 0").

---

### A5. Cuaderno v4 completo
**Depende de:** A2, A3 y A4.

**Corrección al plan.** "Actualizar título" es incorrecto: el título (celda 0) ya dice 24 y 48 horas, y el "72" de la celda 61 es el rezago de 72 h de la persistencia a D+2, que es correcto. Faltaban varias tareas.

**Pasos.**
1. **Celda 1 (sección 1):** la fila "Modelado" dice que solo se calcula X. Actualizar a "X sobre la persistencia, Z sobre la climatología y Brier de excedencia, con validación 2022–2024". Mantener "Prueba 2025: no se usa en este notebook".
2. **Celda 61:** añadir un párrafo que remita a la celda 17.5b (protocolo) y actualizar el párrafo "Esquema de particiones", que hoy dice que la calibración no está definida.
3. **Celda 79:** añadir ítems con X, Z, BSS y conteos de eventos, y actualizar el ítem 12 (limitaciones) con: ~30 observaciones por celda en el pliegue 2022; pocos eventos en 25 µg/m³; probabilidad disponible solo en 2 pliegues y residuos aditivos (si se confirma DEC-7b), con el sesgo de la mediana horaria; 2025 no usado.
4. **Cifras con origen (T9).** Una celda markdown no puede leerse desde código mientras corre. Hacer dos cosas, ambas **inmediatamente antes de la celda 79** (entre la 78 y la 79): (i) una celda de código que muestre con `display(Markdown(f"..."))` los resultados nuevos (X, Z, BSS, conteos) usando f-strings, de modo que esas cifras nunca se escriban a mano; (ii) una celda de código con un diccionario `CIFRAS_ESCRITAS = {"x": 15, "peor_caso": 17.64, "rango": (17.6, 22.7), ...}` con las cifras que ya están a mano en el ítem 11, y `assert` contra las variables de origen. Si cambia el modelo, la celda falla y avisa que hay que reescribir el texto. V3 comprueba que el diccionario coincide con el markdown.
5. **Celdas 3 y 4:** la celda 3 dice que las dependencias "no se instalan dentro del notebook" y la 4 ejecuta `%pip install` sin `scikit-learn` ni `matplotlib`. Elegir una: instalar todo en la 4 o quitar el `%pip` y remitir a `requirements.txt`.
6. **`requirements.txt`:** usa rangos (`>=`) en **todos** los paquetes (pandas, numpy, requests, beautifulsoup4, rarfile, openpyxl, matplotlib, scikit-learn, lightgbm, statsmodels, mapie, streamlit, jupyter…), mientras que su cabecera dice "Python 3.14.3, pandas 3.0.6, numpy 2.5.4". Fijar versiones exactas con `pip freeze` del entorno de ejecución.
7. **DEC-8:** el texto de viabilidad propuesto en el plan previo y el `(corregido).docx` mencionan LightGBM, y la 3ra versión también (1.2: "scikit-learn y LightGBM para los modelos… MAPIE para la predicción conforme"), y el notebook usa `HistGradientBoostingRegressor`. Declarar en el documento que X y Z se fijaron con el segundo y que LightGBM entra en la Etapa 2 (recomendado), o cambiarlo.
8. Reiniciar el kernel y ejecutar todo de punta a punta; guardar el notebook con salidas como `Project_CalidadAire_final_v4.ipynb` (conservar v3 como respaldo y actualizar la memoria "notebook canónico").
9. Verificar que los 25 reportes y los archivos nuevos se escriben, que los `assert` de las celdas 50, 76 y 78 siguen pasando, y que el JSON de X quedó idéntico.

**Aceptación.** El notebook corre completo sin intervención, los archivos de auditoría nuevos existen y `umbral_mejora_persistencia.json` no cambió (misma huella).

---

### V1. Aplicar la regla de Z y comunicar al tutor
**Depende de:** A2.

**Corrección al plan.** No es "decidir": la regla la fijó A0. V1 aplica la regla y comunica el resultado; no puede cambiar el margen ni el criterio.

**Pasos.**
1. Leer Z y clasificar según la tabla de A0.
2. Redactar una nota de media página con: Z, el peor caso (año, horizonte), el intervalo, si alguna estación queda peor que la climatología, y la formulación de la hipótesis que corresponde.
3. Incluir en la misma nota las consultas pendientes al tutor: DEC-4 (¿rige la regla de 5 años para fuentes teóricas?) y DEC-8 (HistGradientBoosting en X y Z, LightGBM en la Etapa 2). DEC-7 y DEC-9 **ya se congelaron en A0** y aquí solo se informan.

**Aceptación.** Hay una decisión escrita y fechada antes de redactar D1.

---

### D1. Hipótesis y objetivos 3, 4 y 5
**Depende de:** V1 y A3.

**Estado real (3ra versión).** La hipótesis (1.5) y los 6 objetivos (1.6) ya tienen indicador y plazo. El objetivo 3 compara con persistencia, modelo estadístico y modelo diagnóstico (sin climatología), el 4 usa "un método conforme adaptado a series temporales" y el 5 es "Estimar la probabilidad… F1 mayor que el de la persistencia, en 2025". Ver la sección 1b para N1 (contaminantes auxiliares) y N4 (corte de alerta).

**Corrección al plan.** (a) El objetivo 4 solo debe revisarse por coherencia con DEC-7; el BSS pertenece al objetivo 5. (b) El F1 del objetivo 5 requiere la regla de alerta (DEC-9). (c) Los indicadores "en 2025" deben decir que son de la Etapa 2.

**Pasos.**
1. **Hipótesis (1.5):** aplicar el texto de la sección 3 del plan con el Z de V1; mantener "en promedio de las estaciones… en cada horizonte, 2025". Si `candidato ≤ 0` (tercera rama de A0), no exigir Z: usar la redacción de esa rama.
2. **Objetivo 3:** líneas base = persistencia, **climatología**, modelo estadístico y modelo diagnóstico (la 3ra ya no incluye la persistencia estacional: no reintroducirla); indicador con "ninguna estación peor que la persistencia ni que la climatología" **solo si A2 lo respalda**. Si alguna estación o año queda peor que la climatología (escenario probable, ver A0), la frase se reemplaza por "se reporta la diferencia frente a la climatología por estación", y la hipótesis sigue la rama de A0 que corresponda.
3. **Objetivo 4:** sin cambios de fondo; verificar solo que "método conforme adaptado a series temporales" sea coherente con la elección de DEC-7. El BSS va únicamente en el objetivo 5.
4. **Objetivo 5:** texto de la sección 4 del plan, con la regla de alerta explícita; aclarar que el nivel de 25 µg/m³ es descriptivo. Sustituir "2022–2024 agrupados" por "2023–2024 agrupados" (con la opción b solo esos pliegues tienen probabilidad) y usar el criterio de BSS congelado en A0.
5. Un verbo, un indicador y un plazo por objetivo (se mantiene el formato de la 3ra versión).

6. **N1 (DEC-10, resuelta):** en la hipótesis (1.5), cambiar "registros históricos de PM2.5, covariables meteorológicas y contaminantes auxiliares observadas hasta el instante de emisión y variables de calendario" por "registros históricos de PM2.5, covariables meteorológicas observadas hasta el instante de emisión y variables de calendario". El modelo con el que se fijó X no usa CO, NO2, O3 ni SO2. Los contaminantes auxiliares siguen en la base de datos (objetivo 1) y pueden evaluarse en la Etapa 2 sin afectar la hipótesis; declararlo en una frase del alcance o de la descripción de datos para que no parezca una omisión. Corregir también 2.4 ("Como variables explicativas se considerarán… contaminantes auxiliares disponibles"): indicar que pueden evaluarse en la Etapa 2 y que el modelo con el que se fijaron X y Z no los usa.

**Aceptación.** Los márgenes del texto coinciden con `umbral_mejora_persistencia.json` (15 %) y `umbral_mejora_climatologia.json` (Z); cada objetivo tiene verbo único, indicador y plazo.

---

### D2. Marco teórico: climatología y Brier
**Depende de:** A0 (no necesita A2: la definición no depende del resultado, así que puede avanzar en paralelo).

**Estado real (3ra versión).** El Marco Teórico existe en 2.3 (el bosquejo lo llama 2.2), con nueve párrafos, incluido "Regla horaria a diaria", que ya describe la probabilidad por errores de calibración. Faltan la climatología y el Brier/BSS; "Líneas base y métricas" solo define la persistencia y cierra con "indicadores de precisión, exhaustividad, entre otros", que debe nombrar F1, Brier score y BSS. Además, resolver N3 (DEC-11): la frase "se separan tramos finales para validación y calibración" no describe la validación por años completos del notebook, y N4 (corte de alerta) se escribe en "Regla horaria a diaria".

**Pasos.**
1. En "Líneas base y métricas" añadir la climatología (texto del plan, sección 3).
2. Añadir la definición formal: *Brier score* `BS = (1/N) Σ (p_i − o_i)²`, con `p_i` la probabilidad pronosticada y `o_i` igual a 1 si el día superó el umbral y 0 si no; *Brier skill score* `BSS = 1 − BS / BS_ref`, positivo si mejora a la referencia (la frecuencia climatológica).
3. Citar Brier (1950) y, para el ajuste conforme en series temporales, Gibbs y Candès (2021), que debe estar en la lista (D5).
4. Una frase que distinga el umbral principal (15 µg/m³, evaluado con F1 y BSS) del secundario (25 µg/m³, descriptivo).
5. **N3 / DEC-11.** Reemplazar en 2.3 la frase "se reserva 2025 como prueba y, dentro de 2022–2024, se separan tramos finales para validación y calibración" por: "Se reserva 2025 como prueba; dentro de 2022–2024 se valida con ventana expansiva por años completos (2022, 2023 y 2024), y la calibración de las probabilidades usa los errores diarios del año de validación anterior." Ajustar con el mismo criterio 1.3 ("separación estricta de entrenamiento, validación, calibración y prueba") y 2.4 ("conjuntos de entrenamiento, validación, calibración y prueba"), que también describen cuatro conjuntos; con la opción b no hay un conjunto de calibración separado.
6. **N4 / DEC-9.** En "Regla horaria a diaria", añadir: "Se emite alerta cuando la probabilidad de excedencia es ≥ 0,5."

**Aceptación.** Todo concepto usado en los indicadores y en los capítulos siguientes (climatología, Brier, BSS, persistencia, F1) está definido en 2.2 o 2.3; los objetivos del capítulo 1 pueden usarlos porque el bosquejo remite a esas definiciones.

---

### D3. Nivel de 25 µg/m³ en la descripción de datos
**Depende de:** A3 (tabla del paso 1).

**Estado real (3ra versión).** El apartado 2.5 "Descripción de Dataset" ya tiene las cifras del 15 µg/m³ (45,2 % y 41,0 %) y menciona el segundo nivel de 25 µg/m³ (3,0 % y 2,3 %) solo como frecuencia. Falta el número de eventos por año y la nota de cómo se evaluará; las cifras nuevas deben salir de la tabla de A3.

**Corrección al plan.** El plan ubicaba aquí "el tratamiento" del nivel de 25. La **descripción de datos (3.1) solo debe contener frecuencias**: porcentaje de días y número de eventos por año. La **forma de evaluarlo** (Brier, validación más prueba, sin F1) va en el Marco Teórico (D2) y en 3.5.

**Pasos.**
1. En 2.5 (3.1 tras D7), tras el párrafo del 15 µg/m³, añadir: porcentaje de días sobre 25 (3,0 % y 2,3 %) y eventos por año (Belisario: 16, 5, 27, 5 en 2022–2025; Centro: 16, 6, 17, 1; en 2021 hay 0 en ambas, y por eso los totales 2021–2025 son 53 y 40), con la nota de que son pocos.
2. Copiar las cifras desde la tabla generada en A3, no desde este archivo.
3. Añadir una frase que remita al Marco Teórico (2.3 hoy, 2.2 tras D7) y a 3.5 para el método.

**Aceptación.** Cada cifra aparece en la salida de A3.

---

### V2. Búsqueda ampliada de literatura
**Depende de:** nada. **Duración:** 1 día.

**Corrección al plan.** Faltaban criterios de inclusión y registro; sin ellos, "no se encontró" no es defendible.

**Pasos.**
1. **Criterios:** estudios de 2021 a 2026; pronóstico (no explicación) de PM2.5; horizonte de 24 h o más; ciudad de altura, a partir de unos 1 300 m (Bogotá, Medellín, Quito, La Paz y El Alto, Cusco, Huancayo, Ciudad de México, Addis Abeba, Katmandú, Lhasa, Ulán Bator).
2. **Cadenas** (inglés y español), por ejemplo: `("PM2.5" OR "particulate matter") AND (forecast* OR predict*) AND ("24 h" OR "48 h" OR "day-ahead" OR "next-day") AND ("high altitude" OR highland OR Andean OR "Bogotá" OR "La Paz" OR "Mexico City")` y `("PM2.5") AND (pronóstico OR predicción) AND ("24 horas" OR "48 horas") AND (altura OR Andes)`.
3. **Bases:** Scopus, Web of Science y Google Scholar; si no hay acceso, anotarlo.
4. **Registro:** tabla con fecha, base, cadena, número de resultados, revisados por título y resumen, incluidos, excluidos con motivo.
5. Si aparece algún trabajo que cumpla, incluirlo en el estado del arte y ajustar D4b.

**Aceptación.** Anexo breve con la tabla; se puede reproducir la búsqueda.

---

### D4. Matizar los vacíos (dividida en D4a y D4b)
**Corrección al plan.** Mezclaba un cambio independiente (limpieza del "72") con otro que depende de V2.

**D4a (sin dependencias).** Estado real (3ra versión): la Definición y la Justificación ya hablan de variables observadas hasta la emisión, y Open-Meteo está retirado y explicado en 1.3. Queda en el Vacío 4 (2.2) la frase "veinticuatro, cuarenta y ocho horas", con coma y sin conjunción (se quitó el "setenta y dos" y quedó mal): escribir "veinticuatro y cuarenta y ocho horas".

**D4b (depende de V2).**
1. Vacío 1 y 1.2: añadir "en los estudios revisados" y reconocer a Parra (2025), con el texto de la sección 6 del plan.
2. Vacío 4: "En los estudios revisados no se encontró evidencia publicada…"; remitir al anexo de V2.
3. 1.2 y Vacío 1 (2.2): cambiar "y hoy se desconoce" por "y en la literatura revisada no se halló una cuantificación de esa magnitud". La frase no está en el párrafo de cierre ("En conjunto…").
4. Revisar también los absolutos del mismo estilo en la 3ra: el Vacío 2 ("Ninguno de los trabajos locales acompaña sus predicciones…" y "donde no registra antecedentes") y "El sesgo compartido" ("En todos los casos revisados…", "ninguno discute de forma crítica"). Matizar o respaldar con la lista de estudios.
5. El conteo del Estado del Arte ya está corregido en la 3ra (diez trabajos: siete de Quito, dos latinoamericanos y uno de India). Comprobar que coincide con la lista final: 10 entradas más Valencia (2020) como antecedente fuera del conteo.

**Aceptación.** Búsqueda en el documento de "ningún", "no existe", "hoy se desconoce", "setenta y dos" y "72": cada ocurrencia restante tiene matiz o respaldo.

---

### D5. Referencias
**Estado real (3ra versión).** La lista tiene 10 entradas (Chau, Chaves, Chintalapudi, Galárraga, Mora, Olarte, Parra, Rybarczyk 2025a y 2025b, Zalakeviciute). Se citan en el texto y no figuran: Valencia (2.2), OMS (2.3), Gibbs y Candès (2.3) y el Acuerdo 097-A (2.3 y 2.5).

**Corrección al plan.** Faltaban el cotejo de cifras de artículos (que el plan dejaba abierto) y la entrada de Brier (1950), que D2 pasa a citar.

| Ítem | Qué hacer |
|---|---|
| Valencia et al. (2020) | La cita ya está bien escrita en 2.2 ("Valencia et al. (2020) aplicaron…"); **falta la entrada**. Tomarla de la 2da versión (DOI `10.1016/j.apr.2019.12.014`) y abrir el DOI. |
| OMS (2021) | Añadir entrada (World Health Organization, 2021, *WHO global air quality guidelines*); **buscar y abrir la URL** del repositorio institucional; no inventarla. |
| Gibbs y Candès (2021) | Añadir (*Advances in Neural Information Processing Systems, 34*); verificar páginas y URL. |
| Acuerdo Ministerial 097-A (2015) | Añadir como norma; **verificar que no haya reforma posterior**. |
| Rybarczyk y Zalakeviciute (2018) | Ya no está en la 3ra: no reintroducirla. |
| Mora González (2023) | La 3ra ya trae la URL (`handle/123456789/45108`): comprobar que abre. |
| Brier (1950) | D2 manda citarlo: añadir la entrada (*Monthly Weather Review*) y verificar los datos de la revista; si se cita Murphy (1973) para la descomposición del Brier, añadirlo también. |

**Pasos adicionales.**
1. Cruce automático: extraer las citas del cuerpo con una expresión regular sobre `(Apellido… año)` y `Apellido et al. (año)`, y compararlas con las entradas de la lista. Cero citas sin entrada, cero entradas sin cita.
2. **Cotejar con los artículos originales** las cifras citadas: Galárraga Salinas (MAE 5,438; R² 0,402; 52 578 observaciones), Olarte et al. (R² ajustado 0,148; 16 543 registros), Chaves et al. (exactitud superior a 99 %, horizonte de una hora), Parra (rango 13,4–217,8 µg/m³; 93 % sobre la guía), Mora González (qué modelos compara; solo se conoce portada e índice).
3. Orden alfabético, formato APA y sangría francesa uniformes.

**Aceptación.** Cruce sin faltantes y cada URL abre.

---

### D6. Frase repetida de Valencia et al.
**Estado real (3ra versión).** Confirmado: en 2.2, "La línea determinista", la frase sobre el inventario de emisiones aparece dos veces ("…concluyeron que el inventario de emisiones de la ciudad necesita revisión. El modelo reprodujo…, y los autores concluyeron que el inventario…").

**Pasos.** Reemplazar el párrafo por:

> Como antecedente previo al período revisado, Valencia et al. (2020) aplicaron el Urban Background Model danés a datos de 2008–2010. El modelo reprodujo de forma aceptable casi todos los contaminantes, con la excepción del dióxido de azufre, y los autores concluyeron que el inventario de emisiones de la ciudad necesita revisión porque no basta con escalar los valores existentes. El hallazgo muestra que la calidad de los insumos condiciona cualquier ejercicio de modelización determinista en Quito.

En la 3ra la cita ya dice "Valencia et al. (2020) aplicaron": no hay que corregir nada más en ese párrafo.

**Aceptación.** La expresión "inventario de emisiones" aparece una sola vez en el párrafo.

---

### D7. Bosquejo y numeración
**Depende de:** D1, D2, D3 y D4 (**no solo D1**, como decía el plan): esas actividades mueven y crean apartados.

**Estado real (3ra versión).** El cuerpo ya usa 1.1 a 1.6; el capítulo 2 tiene 2.1 Bosquejo, 2.2 Estado del Arte, 2.3 Marco Teórico, 2.4 Dataset o fuente de datos y 2.5 Descripción de Dataset. El bosquejo anuncia 1.4.1 y 1.4.2, 2.1 Estado del Arte, 2.2 Marco Teórico, 2.3 Terminología (que no existe en el cuerpo) y el dataset en 3.2. "CAPITULO" va sin tilde en los capítulos 1, 2, 4 y 5. Según el `.docx` de la 3ra: 1.1 a 1.6 son Heading3 con numeración automática (lista 5); el bosquejo, el Estado del Arte y el Marco Teórico usan otra lista (3); "Descripción de Dataset" una tercera (6); y solo "2.4 Dataset o fuente de datos" tiene el número tecleado.

**Corrección al plan.** No bastaba con "alinear": hay tres listas de numeración distintas y un título con número tecleado. El `.docx` de la 3ra (`Anteproyecto_Titulo_Maestria_UIDE (3ra version).docx`) está en el repositorio y es el archivo a editar.

**Pasos.**
1. Unificar las listas 5, 3 y 6 en una sola: aplicar `Título 1/2/3` a cada título (incluido "2.4 Dataset", que hoy tiene el número tecleado) y vincular una lista multinivel a esos estilos (Word: *Inicio → Lista multinivel → Definir nueva lista multinivel → Vincular nivel con estilo*). Borrar los números escritos a mano.
2. Aplicar la numeración de la sección 7 del plan: 1.4 Objetivo general, 1.5 Hipótesis, 1.6 Objetivos específicos; 2.1 Estado del arte, 2.2 Marco teórico, 2.3 Terminología; Dataset en 3.1. Esto **retira "3.1 Desarrollo del Trabajo"** del bosquejo (que hoy ocupa el 3.1 y deja la descripción del dataset en 3.2); declararlo para que no parezca una omisión.
3. Actualizar el bosquejo con esos números, en plural y con la hipótesis. Decidir sobre "2.3 Terminología", que el bosquejo anuncia y el cuerpo no tiene: escribir un glosario breve (PM2.5, MAE, RMSE, F1, Brier, BSS, persistencia, climatología) o retirarla del bosquejo (lo más rápido).
4. Cambiar las referencias internas (por ejemplo "2.5" del umbral) por referencias cruzadas de Word (*Insertar → Referencia cruzada*), para que se actualicen solas.
5. Unificar "CAPÍTULO" con tilde y mayúsculas; regenerar el índice.

**Aceptación.** El panel de navegación de Word muestra el mismo árbol que el bosquejo y no queda ningún número duplicado.

---

### D8. Oración de 1.3
**Estado real (3ra versión).** Confirmado en 1.3: "La posibilidad de generar intervalos de incertidumbre y probabilidades de excedencia del nivel guía diario de PM2.5 a partir de los pronósticos horarios y de la distribución de los errores de calibración." No tiene verbo.

**Pasos.** Reescribir conservando la redacción nueva de la 3ra, que ya describe el método:

> **Se evaluará** la posibilidad de generar intervalos de incertidumbre y probabilidades de excedencia del nivel guía diario de PM2.5 a partir de los pronósticos horarios y de la distribución de los errores de calibración.

Opcional: partir el párrafo después de "…información posterior al instante de emisión simulado." para que esta oración abra un párrafo propio.

**Aceptación.** La oración tiene sujeto, verbo y complemento; el párrafo se lee en voz alta sin perderse.

---

### V3. Verificación cruzada
**Depende de:** A5, D1 a D8, V1 y V2.

**Corrección al plan.** Faltaban dos dependencias y el método.

**Pasos.**
1. **Cifras:** extraer del `.docx` (con `zipfile` sobre `word/document.xml`) todas las cifras con unidad o porcentaje y verificarlas una por una contra la salida del notebook v4 o un CSV de `reports/auditoria`. Tabla "cifra, apartado, origen".
2. **Citas:** repetir el cruce de D5 sobre el documento final.
3. **Numeración:** panel de navegación frente al bosquejo.
4. **Coherencia:** hipótesis, objetivos 3 a 5, marco teórico y cronograma mencionan las mismas líneas base, los mismos umbrales y los mismos horizontes (24 y 48 horas, no 72).
5. **Márgenes:** 15 % y Z del texto frente a los dos JSON.
6. **Ortografía:** revisión de tildes y de "Valencia aplico".

**Aceptación.** Lista de verificación firmada por los tres integrantes y cero cifras sin origen.

---

### E1. Mensaje de entrega al tutor
**Depende de:** V3.

**Corrección al plan.** El tutor pidió justificar lo que no se acepte. El mensaje debe salir del registro de decisiones, no improvisarse.

**Pasos.** Estructura sugerida:
1. Una línea por observación con *qué se hizo* o *qué se mantiene distinto y por qué*.
2. Resultado de Z y qué hipótesis resulta de la regla fijada de antemano.
3. Método de probabilidad elegido (DEC-7) y sus limitaciones.
4. Preguntas abiertas (DEC-4 y DEC-8, las mismas que se consultaron en V1).
5. Anexo: búsqueda ampliada.

**Aceptación.** Cada una de las 6 observaciones tiene respuesta explícita.

---

## 3. Decisiones (renombradas y nuevas)

| ID | Decisión | Recomendación | Cuándo |
|---|---|---|---|
| DEC-1 | Redacción de la hipótesis según Z | Tabla de A0, **fijada antes de correr A2** | Día 1 |
| DEC-2 | Evaluación del nivel de 25 µg/m³ | Descriptiva con BSS, sin F1 | Día 1 |
| DEC-3 | Ubicación del dataset | Capítulo 3.1, retirando "3.1 Desarrollo del Trabajo" del bosquejo | Ya decidida |
| DEC-4 | Regla de 5 años para fuentes teóricas | Preguntar al tutor | V1 |
| DEC-5 | Variante de climatología | Solo mes y hora | Ya decidida |
| DEC-6 | Cotejo de cifras de artículos | Hacerlo en D5 | Día 1–2 |
| **DEC-7** | **Cómo obtener la probabilidad de excedencia** | Opción b (residuos del pliegue anterior; ver el sesgo de la opción a en A3) | **Día 1, congelada el día 2; bloquea A3** |
| **DEC-8** | HistGradientBoosting vs. LightGBM | Declarar HistGB para X y Z, LightGBM en la Etapa 2 | Se consulta en V1 |
| **DEC-9** | Regla de alerta para el F1 | Una sola regla: probabilidad ≥ 0,5 (sin optimizar el corte); escribirla en "Regla horaria a diaria" | Día 1, congelada el día 2 |
| **DEC-10** | Contaminantes auxiliares en la hipótesis (N1) | **Resuelta (6-nov, confirmada por el usuario):** quitarlos del texto de la hipótesis; el modelo con el que se fijó X no los usa. Texto exacto en D1, paso 6 | Decidida; la edición del documento sigue pendiente en D1 |
| **DEC-11** | "Tramos finales" de 2.3, y los "cuatro conjuntos" de 1.3 y 2.4, frente a la validación por años completos del notebook (N3) | Reescribir 1.3, 2.3 y 2.4 para describir lo que hace el notebook (texto en D2, paso 5) | Día 1–2; se redacta en D2 |

---

## 4. Dependencias y cronograma corregidos

**Dependencias corregidas:** A0 → A1 → A2 → V1 → D1; A0, A1 y DEC-7 → A3; A1 y A3 → A4; A2, A3 y A4 → A5; A0, DEC-11 y D5 (entrada de Brier) → D2; A3 → D1 y D3; V2 → D4b; D1 a D4 → D7; A5, D1 a D8, V1 y V2 → V3 → E1.

**Camino crítico:** A0 → A1 → A2 → V1 → D1 → D7 → V3 → E1 (D7 entra porque necesita D1 a D4).

**Cronograma:** A3 pasa de 3 a 4 días por la reconstrucción del modelo y los residuos, y se añade A0. Total: **15 días hábiles** (antes 14). D4b se adelanta porque solo depende de V2 (1 día), y así D7 empieza cuando D1 a D4 ya terminaron.

| Días | Actividades | Control |
|---|---|---|
| 1 | A0 (borrador); consulta al tutor por DEC-7, DEC-9 y DEC-11; D5, D6, D8, D4a, V2 | Preguntas enviadas |
| 2 | A0 congelado (con la respuesta o con la recomendación declarada); A1 inicia; D2 inicia (incluye DEC-11) | Protocolo escrito y fechado |
| 2–3 | A1 | Tabla de climatología |
| 3–5 | D4b | Vacíos matizados |
| 4–5 | A2 | **H1:** Z conocido (día 5, antes de la mitad del plazo) |
| 4–7 | A3 (núcleo) y A3a; D1 (esqueleto, sin cifras) | Probabilidades y BSS |
| 6 | V1 | Decisión escrita |
| 8 | A4 | Pruebas de no fuga |
| 8–10 | D1 (texto final); D3 (8–9) | Hipótesis y objetivos |
| 9–11 | A5 | **H2:** cuaderno v4 completo |
| 11–12 | D7 | Numeración coherente |
| 13–14 | V3 | Verificación firmada |
| 15 | E1 | **H3:** versión lista |

**Reparto rebalanceado.** En el plan, el integrante 1 llevaba cinco actividades del camino crítico y el 2 tenía pocas; además el integrante 3 quedaba libre los días 4–6.

| Persona | Actividades |
|---|---|
| Integrante 1 | A0, A1, A2, A3 (núcleo: modelo, residuos, BSS), A5 |
| Integrante 2 | A3a (tabla de días >15/>25, F1 y persistencia diaria, pasos 1 y 4 de A3), A4, V2, D2, D3 |
| Integrante 3 | D5, D6, D8, D4a, D4b, D1 (esqueleto los días 4–7, texto final tras V1 y A3), D7 |

Interfaz de A3a: el paso 1 (tabla de días) no depende de nadie; el paso 4 (F1) recibe del núcleo, por estación, horizonte y día, las columnas `Y_DIA`, `P_EXCEDE_15` y `P_EXCEDE_25`. D4b pasó al integrante 3 para que el 2 no acumule D2, D4b y A3a a la vez.
| Los tres | V1, V3, E1 |

**Ajustes al cronograma del plan original (sección 9):** reemplazar "D5 de decisiones" por DEC-5; sustituir su camino crítico por el de arriba; en "Si hay que acortar", mover la curva de confiabilidad a trabajo futuro sigue vigente, pero limitar V2 a dos bases no libera tiempo del camino crítico.

---

## 5. Lista de comprobación final de esta revisión

- [ ] A0 existe y se ejecuta antes que A2.
- [ ] DEC-7 y DEC-9 están congeladas el día 2, antes de correr A3, y no se vuelven a consultar.
- [ ] Ninguna celda existente de las secciones 4 a 17 se edita salvo el texto de la celda 61; todo lo nuevo va entre las celdas 72 y 73, salvo las dos celdas de cifras que van justo antes de la 79. Las celdas 1, 3, 4 y 79 solo cambian en A5.
- [ ] `umbral_x == 15.0` y el JSON de X no cambian tras el cuaderno v4.
- [x] La 3ra versión real está en el repositorio (PDF, 6-nov); las actividades D se ajustaron a ella (sección 1b).
- [ ] DEC-10 y DEC-11 resueltas: la hipótesis y el Marco Teórico describen el mismo modelo y la misma validación que el notebook.
- [ ] Toda cifra del documento tiene origen en el notebook v4.
