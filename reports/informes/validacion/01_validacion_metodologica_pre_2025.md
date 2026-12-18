# Validación metodológica — 2026-11-12

**Alcance:** auditoría independiente previa a la evaluación única en 2025 de `notebooks/Project_CalidadAire_final_v3.ipynb` (134 celdas; secciones 18–28 = celdas 75–128, añadidas hoy), de los artefactos de `reports/auditoria/` (`umbral_mejora_persistencia.json`, `umbral_mejora_climatologia.json`, `configuracion_etapa2_congelada.json`, 20 CSV de validación 2022–2024, 5 archivos regenerados) y del diseño `reports/informes/plans/Correcciones_por_actividad_plan_3ra_version.md` (A0–A5, DEC-7/9/10/11). Comparado con `respaldos/2026-11-12/`. No existía informe de validación previo en `reports/informes/validacion/` (la carpeta no existía; se creó al escribir este archivo con la herramienta de escritura). No se ejecutó ni modificó el notebook.

**Veredicto:** APROBADO CON OBSERVACIONES — se puede proceder a evaluar 2025 una vez cerradas las acciones marcadas "Bloquea = Sí" (todas son de minutos, ninguna cambia un resultado).

## Resumen

No hay ningún camino por el que filas de 2025 entren en ajuste, calibración, selección, QA/QC, climatología, residuos o métricas en las secciones 17–28; no encontré fuga de información; X no cambió (SHA-256 idéntico al respaldo, mismo valor y mismo código de las celdas 0–74); Z = 0 % con "rama C" está bien aplicada y el signo del resultado se reproduce desde los datos con código propio (peor P10 entre −0,60 y −0,82 en 200 semillas, nunca > 0). Las cifras declaradas se reproducen (persistencia y climatología exactas; LightGBM dentro del ruido propio del algoritmo). Quedan observaciones de congelación incompleta (falta definir el criterio de 2025 bajo la rama C y sellar el CSV de residuos y el código), reproducibilidad (`requirements.txt` con rangos) y procedencia (efectos laterales de la celda de exportación).

## Hallazgos

### CRÍTICO
Ninguno.

### ADVERTENCIA

- **[M-01] El criterio de éxito de 2025 frente a la climatología no está definido para la rama C.** El plan original (`Plan_accion_observaciones_3ra_version.md`, línea 266) decía "Z ≤ 0: reformular a *no peor que la climatología*"; `Correcciones_...md` (A0) y el protocolo (celda 76, ítem 5) dicen "no se demuestra superioridad … se reporta la diferencia, sin tolerancia". Ninguno fija qué se hará con 2025 (¿solo reportar? ¿se exige P10 > 0? ¿"no peor"?). La configuración congelada solo guarda `z_rama_de_decision` = C. Esperado: regla de lectura de 2025 escrita y sellada antes de mirarlo. Encontrado: ausente. Bloquea = Sí.
- **[M-02] Congelación incompleta y sin sello independiente.** `configuracion_etapa2_congelada.json` → `huellas_sha256` solo trae protocolo, datos_modelado (≤2024), archivo X y archivo Z. Faltan: SHA-256 del CSV `residuos_calibracion_pliegue_2024_para_evaluacion_posterior.csv` (33.411 filas; es el insumo de intervalos y probabilidades de 2025), SHA-256 del `.ipynb` y de `requirements.txt`. Además `umbral_mejora_climatologia.json` (fecha 2026-11-12 15:11:34) se creó en la misma ejecución que calculó Z (la celda 100 imprime "Ya existía un Z guardado" porque hubo una corrida previa de ~10 min antes; la corrida final, 15:20, solo verifica Z, protocolo y 7 claves, no el resumen completo). La anticipación de la regla se apoya en `Correcciones_...md` (fechado 6-nov, con ramas A/B/C y redondeo de 1 punto), lo cual mitiga, pero el protocolo dice "fijado el 2026-11-12" sin sello externo. Bloquea = Sí.
- **[M-03] Modelo que se contrasta con X y con Z, discrepante con DEC-8.** X (15 %) se fijó con `HistGradientBoostingRegressor` (peor P10 17,64 %); Z se fijó con LightGBM tras una búsqueda de 12 configuraciones; `Correcciones_...md` DEC-8 recomendaba "HistGB para X y Z, LightGBM en la Etapa 2". El JSON congelado declara a LightGBM como principal y a HGB como "contraste … con este modelo se fijó X". Con HGB el peor P10 frente a la climatología es −1,64 % (`comparacion_mejora_p10_modelos_vs_referencias.csv`), también rama C, así que la conclusión no depende del algoritmo. Falta declarar por escrito qué modelo contrasta qué margen en 2025 (y en el anteproyecto, 1.2/1.5). Bloquea = No (documental).
- **[M-04] El equipo conocía la frecuencia de excedencia de 2025 antes de congelar.** La sección 16 (celdas ≤ 57, previas), las figuras g05/g06 y `dias_superan_15ugm3_estacion_anio.csv` (ANIO máx = 2025) exponen 2025 (Belisario 40,2 %; Centro 27,2 %), y `Correcciones_...md` T10/D3 cita eventos > 25 µg/m³ en 2025 (5 y 1) y los usa para justificar el nivel de 25 como descriptivo (DEC-2). Verificado: ninguna celda 17–28 lee esas tablas (grep de `base_horaria`, `PARTICION`, `== 2025` en las líneas 2634–5430 del volcado: 0 coincidencias; todo sale de `datos_modelado = base_horaria[ANIO < 2025]`, celda 63). Es un conocimiento descriptivo previo a la hipótesis, no un uso en el modelo; hay que declararlo en limitaciones. Bloquea = No.
- **[M-05] `requirements.txt` con rangos y cabecera desfasada.** Todos los paquetes con `>=`; la cabecera dice "pandas 3.0.6" pero la ejecución de hoy usó pandas 3.1.1 (`metadatos_ejecucion.json`, celda 5), lightgbm 4.7.0, statsmodels 0.15.0, scikit-learn 1.9.1, matplotlib 3.11.2 (sin fijar). `nbformat` se instala por `%pip` y no está en el archivo; `mapie>=1.0` está (instalado 1,6.0) pero no se usa (el ACI se implementó a mano). Mostré que el MAE de LightGBM varía ±0,016 µg/m³ solo por permutar el orden de columnas (ver M-11), así que las versiones importan. Esperado: versiones exactas (A5 paso 6, pendiente). Bloquea = Sí (antes de la corrida de 2025).
- **[M-06] `%pip install` sigue en el flujo.** Celda 4 (`%pip install pandas requests beautifulsoup4 rarfile openpyxl nbformat`, volcado línea 59) y mensaje `%pip install scikit-learn` en la celda 63. Las celdas nuevas (78) lo hacen bien (`ImportError` + `pip install -r requirements.txt`). Preexistente; A5 paso 5 pendiente. Bloquea = No.
- **[M-07] Pérdida de procedencia por la regeneración (celda 131).** Comparado con `respaldos/2026-11-12/auditoria/`: (a) `inventario_fuentes.csv`: 15 de 15 filas con `FECHA_DESCARGA` distinta (actual 2026-10-12, respaldo 2026-10-17 …); la celda 14 usa `st_mtime` y el proyecto fue copiado de `C:\Users\usuario\VSCode Projects\ProjectCalidadAire` a `C:\Users\ChristianRuiz\VSProjects\TestCalidadAire` (celda 9); los SHA-256 de los .rar y `TAMANO_BYTES` son idénticos. (b) `inventario_extraccion.csv`: `CO.xlsx` pasó de 9.359.019 B / SHA 6e48a9d6… a 7.321.918 B / SHA 064cc9e6… con el mismo .rar; el hash de `datos_modelado` es idéntico al de X (97a6e490…) y los 23 reportes de datos restantes son byte a byte iguales, por lo que no cambió ningún valor analítico. (c) `metadatos_ejecucion.json`: fecha y pandas 3.0.6 → 3.1.1. (d) `catalogo_estaciones.csv` y `diccionario_datos.csv`: contenido idéntico (109×4 y 52×3); el respaldo tenía columnas y filas vacías (199×20), no se perdió información. Lo que se perdió es la fecha real de descarga y el hash original del Excel de CO, que solo sobreviven en `respaldos/`. Además diez celdas antiguas (4, 5, 9, 14, 16, 18, 47, 65, 67, 69) cambiaron su salida por re-ejecución; ninguna cambió de código. Bloquea = No.
- **[M-08] Conclusiones con cifras escritas a mano.** Celda 133 (markdown): 87.648, 338.057, 122.212, 1.077, "17,6 % y 22,7 %", "17,64 %" … sin f-strings; el cuaderno solo tiene `assert` parcial de 17,64 (celda 122). Está marcada "Pendiente" para el modelado y las secciones 18–28 sí generan sus cifras en `CIFRAS_CITABLES` (celda 122). Bloquea = No para 2025; sí para el cierre.

### SUGERENCIA

- **[M-09] Calibración con 1–2 días de objetivo no conocidos a la emisión.** El corte de la prueba 27.3 es el 1 de enero del año evaluado. Para el D+1 del 1-ene (emisión 31-dic 00:00) el residuo del objetivo 31-dic aún no existe; para el D+2 del 1-ene (emisión 30-dic) tampoco los de 30 y 31-dic. Son ≤ 2 de 365 residuos diarios (≤ 0,55 %) en 2–3 días de emisión. Impacto numérico despreciable; documentar la tolerancia o aplicar corte estricto. En 2025 aplica igual al archivo de residuos 2024.
- **[M-10] Asserts: reales los de la sección 27 (con control positivo), 28.1 (scikit-learn) y 28.4 (relee CSV); varios tautológicos o que fijan el resultado esperado.** Tautológicos: celda 98 (`assert resumen_z[COL].min() == mejora_minima_clim`, `margen_z == max(0, floor(candidato))` es la misma fórmula), celda 100 (relee el JSON que acaba de escribir), celda 128 (1) (`REGISTRO_ANIO_MAXIMO` lo llena la función que ya asserta). Condicionados al resultado: `estadístico < persistencia` (86), cobertura en 85–95 % (122), `P_MEDIA_DIAS_EVENTO > SIN_EVENTO` (114), `pérdida diagnóstico > 0` (122); si 2025 sale desfavorable detendrían el cuaderno en vez de reportar. El recuento de "200 asserts" es correcto (202 en las celdas 75–128; 268 vs 66 antes). La garantía de no-2025 es estructural (celda 63), los `comprobar_sin_2025` son reales pero redundantes.
- **[M-11] Ruido del LightGBM y selección de hiperparámetros: cuantificado, no material.** Con los mismos parámetros, reordenar columnas da MAE D+1 2024 = 7,006–7,038 (5 órdenes); la cuadrícula de 12 configuraciones difiere ≤ 0,015 µg/m³ en el promedio de 6 casos y 0,024–0,057 por caso, es decir, del orden del ruido. Selección anidada (dejar fuera un caso, elegir con los otros 5): optimismo medio 0,0046 µg/m³ = 0,064 % de la climatología. En D+2 2022 la mejora puntual vale 0,17 % (peor configuración) a 0,63 % (mejor); incluso la mejor configuración deja un P10 ≈ 1 punto por debajo del puntual, es decir, negativo. No puede cambiar la rama C. Declararlo en el texto (la celda 87 ya dice "optimista").
- **[M-12] Estilo (nivel junior) y parámetros dispersos.** Celdas con trucos o tamaño excesivo: 110 (reusa `mejora_porcentual` para obtener el BSS "con errores al cuadrado", función de 75 líneas con diccionario armado), 120 (≈ 110 líneas, 7 pruebas distintas en una celda), 96 / 90 / 128 (comprensiones de diccionario y conjunto), 126 (diccionario de ~60 claves). Parámetros fuera de la celda 78: `N_CASOS_FUGA_AMPLIADA` (116), `ANIO_EVALUADO_PRUEBA` (120), `dia_t = 200` y rango 100–110 (120), `casos_modelos`/`casos_lgbm` (118), corte 0,2 (114). `generador_fuga` (SEMILLA+3) se comparte entre 116, 118 y 120 (no independiente por bloque); `SEMILLA_Z` se reutiliza en cuatro bootstraps y `SEMILLA_COMPARACIONES` en dos. Todas las celdas de código nuevas sí tienen banner, markdown previo y bucles explícitos.
- **[M-13] Limpieza QA/QC con umbrales de 2021–2024 aplicados a todos los pliegues.** Los umbrales estadísticos (celda 10.3, "solo datos hasta 2024") se calculan con el periodo completo, así que el pliegue 2022 se limpia con información de 2023–2024. Es común a toda la tubería, no usa 2025 y no cambia el resultado; mencionarlo como limitación.

## Verificaciones superadas

1. **Uso de 2025.** Celdas 75–128 sin referencias a `base_horaria`; la única tabla de trabajo es `datos_modelado` (70.128 filas, año máx. 2024). `assert ANIO_PRUEBA not in ANIOS_VALIDACION` en celdas 74 y 78. 18 tablas registradas con año máx. 2024 (confirmado). Los 20 CSV de la etapa leídos por mí: fecha/ANIO_VALIDACION máx. 2024 (los únicos con 2025 son los de las secciones 15–16, preexistentes y descriptivos). Evaluación de 2025: ausente, como corresponde (la celda 133 dice "Pendiente").
2. **Fuga de información.** Revisé `construir_muestras` (celda 65): rezagos `shift(24k)`, resúmenes diarios con `fecha_ultimo_dia = día − k`, calendario de la hora objetivo; los 27 predictores existen a las 00:00 de D (D+1: k = 2, D+2: k = 3). Los reconstruí con código propio (otro método, por arreglos) y obtuve las mismas filas de entrenamiento (17.160 / 34.080 / 51.265). Hueco de 48 h en cada pliegue (entrenamiento `HORA < inicio − 48 h`; último objetivo de entrenamiento ya conocido a la emisión más temprana). Climatología, OLS y LightGBM entrenan solo con ese recorte (pruebas 27.2 con control positivo). Residuos de calibración = pliegue anterior (DEC-7), ACI con retraso k = 2 / 3 y suma acumulada correcta (reimplementé el ACI: coincide). Frecuencia climatológica del BSS usa días con `DIA + 1 ≤ inicio − 48 h`. Prueba de no fuga: 70 casos, 0 fugas, 0 controles sin cambio; controles positivos reales.
3. **Congelados.** `umbral_mejora_persistencia.json`: SHA-256 `a624f813…bd4` idéntico al del respaldo; `fecha_generacion` 2026-10-24 20:06:08; X = 15,0; los CSV `mejora_validacion_2022_2024*.csv` idénticos; el código de las celdas 0–74 es idéntico al respaldo (solo cambió markdown de 1, 48, 61 y la renumeración 18→29, 19→30). Z: `Z = floor(candidato/1)·1` y luego `Z ≤ 0 → 0`; mismo `resumen_bootstrap_mejora` que reproduce la sección 17 (peor caso 17,64 % con semilla 42, assert de la celda 92). El hash del protocolo recalculado desde la celda 76 (`c0d2308b…01db`) coincide con el del JSON de Z y el de la configuración; el hash del archivo Z (`2fa761d0…3578`) coincide con el guardado en la configuración. La rama C existe tal cual en `Correcciones_...md` A0 y en el protocolo ítem 5, y está bien aplicada: candidato −0,5901 → Z = 0.
4. **Comparaciones justas.** Mismas horas pareadas (`Y` y persistencia no nulos) para persistencia, climatología, HGB, OLS y LightGBM (16.378 / 16.893 / 16.100 / 16.379 / 16.877 / 16.031 horas); promedio de Belisario y Centro como promedio de MAE por estación; persistencia = misma hora a 48 h (D+1) y 72 h (D+2) con aserto de alineación; día válido ≥ 18 h con ≥ 18 h de persistencia para todos los métodos diarios; mismo conjunto de días para Brier/F1/BSS.
5. **Particiones y base.** 87.648 filas, 0 duplicados ESTACION–HORA, 70.128 ENTRENAMIENTO / 17.520 PRUEBA, 52 columnas; las secciones de modelado no tocan `base_horaria`. `HORIZONTES = {"D+1 (24 h)": 2, "D+2 (48 h)": 3}`, sin 72 h, `GAP_HORAS = 48`.
6. **Recálculo independiente** (tabla abajo), cifras citadas por el autor: 200 asserts (202), 70 casos de no fuga, 18 tablas con año máx. 2024, cobertura ACI 0,895–0,913 (por estación el mínimo es 0,892 en D+1 2024 Centro), LightGBM peor P10 17,86 %.
7. **Reproducibilidad parcial.** Semillas fijas (SEMILLA 42, +1…+5 distintas), `default_rng` por bloque salvo lo indicado en M-12, LightGBM `deterministic=True`; reproducibilidad bit a bit demostrada en la celda 90; sin celdas sin ejecutar ni con error (76 celdas de código, `execution_count` 1…76 creciente); rutas derivadas de `RAIZ_PROYECTO`.

### Valor declarado vs valor recalculado (código propio, base con 2025 descartado al cargar)

| Magnitud | Declarado | Recalculado | Diferencia |
|---|---|---|---|
| MAE persistencia D+1 2024 | 8,7853 | 8,7853 | 0 |
| MAE persistencia D+2 2022 | 9,4174 | 9,4175 | 0,0001 |
| MAE climatología D+1 2024 | 7,2951 | 7,2951 | 0 |
| MAE climatología D+2 2022 | 7,1733 | 7,1733 | 0 |
| MAE LightGBM D+1 2024 | 7,0203 | 7,0261 (rango por orden de columnas 7,006–7,038) | +0,0058 |
| MAE LightGBM D+2 2022 | 7,1416 | 7,1477 | +0,0061 |
| Peor P10 vs climatología (D+2 2022), semilla 43 | −0,59 % | −0,77 % (200 semillas: media −0,69; rango −0,82 a −0,60; 0 % con P10 > 0) | misma rama C |
| Peor de los 6 P10 (100 semillas) | −0,59 % | media −0,69; −0,80 a −0,59; 100/100 ≤ 0 | misma rama C |
| Peor P10 LightGBM vs persistencia | 17,86 % | 17,83 % (D+1 2024) | 0,03 pt |
| Cobertura ACI D+1 2023 / 2024 | 0,9131 / 0,8954 | 0,9132 / 0,8944 | ≤ 0,001 |
| Cobertura ACI D+2 2023 / 2024 | 0,9115 / 0,8950 | 0,9117 / 0,8950 | ≤ 0,0002 |
| Días válidos / eventos 15 µg/m³ (D+1; D+2) | 1332 / 638; 1327 / 638 | iguales | 0 |
| Brier 15 µg/m³ modelo D+1; D+2 | 0,2344; 0,2452 | 0,2323; 0,2436 | −0,002; −0,002 |
| Brier 15 clim. D+1; D+2 / persistencia | 0,2541; 0,2546 / 0,3735; 0,4149 | iguales | 0 |
| BSS 15 vs clim. D+1; D+2 | 0,078; 0,037 | 0,086; 0,043 | +0,008; +0,006 (D+2 con IC que incluye 0 en ambos) |
| F1 15 modelo D+1; D+2 / persistencia | 0,668; 0,649 / 0,610; 0,567 | 0,662; 0,643 / 0,610; 0,567 | persistencia exacta |
| BSS 25 vs clim. D+1; D+2 | −0,025; −0,058 | −0,018; −0,061 | mismo signo (negativo) |

Las diferencias solo aparecen donde interviene la predicción de LightGBM y están dentro del ruido del algoritmo (M-11); las referencias (persistencia, climatología, frecuencia climatológica) coinciden exactamente.

## Lista de comprobación para la evaluación de 2025

| Elemento | Estado | Dónde / observación |
|---|---|---|
| Hiperparámetros LightGBM (cfg. 8: 31 hojas, lr 0,03, 600 árboles, `min_child_samples` 200, `l1`, semilla 42) | Congelado | Z.json y configuración |
| Hiperparámetros HGB (contraste, con el que se fijó X) | Congelado | X.json y configuración |
| Lista de 27 variables por horizonte | Congelado | `modelo_principal.variables_operativas` |
| Ventana de entrenamiento para 2025 | Congelado (texto) | "hasta 2024-12-29 23:00"; hueco 48 h |
| X = 15 % | Congelado y verificado | SHA-256 idéntico al respaldo |
| Z = 0 % (rama C, candidato −0,5901) | Congelado | Z.json; ver M-01 sobre qué hacer con 2025 |
| Regla de lectura de 2025 frente a la climatología (rama C) | No congelado | M-01 |
| Modelo que contrasta X y Z en 2025 | Parcial | M-03 |
| Parámetros ACI (nivel 0,90, γ 0,005, k = 2 / 3, mínimo 0, rango 85–95 %) | Congelado | configuración |
| Regla de alerta (≥ 0,5), día válido ≥ 18 h, niveles 15 / 25, criterio BSS | Congelado | configuración `excedencia` |
| Residuos de calibración del pliegue 2024 | Guardado pero sin huella | M-02 (`residuos_calibracion_pliegue_2024_...csv`) |
| Semillas (42–47) y N de remuestras | Congelado | configuración `bootstrap` |
| Código del cuaderno / versiones exactas de paquetes | No congelado | M-02, M-05 |
| Criterio de aprobación del nivel 25 µg/m³ | Congelado (ninguno, descriptivo) | protocolo ítem 14 |

## Acciones requeridas

| ID | Acción | Responsable (agente) | Bloquea avance |
|---|---|---|---|
| M-01 | Escribir y sellar (en protocolo o anexo con hash) la regla de lectura de 2025 frente a la climatología bajo la rama C; reconciliar con la línea 266 del plan | Autor del notebook / usuario (consulta al tutor) | Sí |
| M-02 | Añadir a la configuración congelada los SHA-256 del `.ipynb`, de `requirements.txt` y del CSV de residuos 2024; guardar copia de ambos en `respaldos/` antes de 2025 | Autor del notebook | Sí |
| M-05 | Fijar versiones exactas en `requirements.txt` (pip freeze del entorno usado hoy) y corregir la cabecera (pandas 3.1.1) | Autor del notebook | Sí |
| M-03 | Declarar en notebook y anteproyecto qué modelo (HGB / LightGBM) contrasta X y Z; cerrar DEC-8 | Autor del notebook / redactor del anteproyecto | No |
| M-04 | Declarar en limitaciones el conocimiento descriptivo previo de 2025 (sección 16, g05/g06, T10/D3) | Redactor del anteproyecto | No |
| M-06 | Quitar `%pip install` de las celdas 4 y 63 (A5 paso 5) | Autor del notebook | No |
| M-07 | Documentar en `docs/` que las fechas de descarga y el hash de CO.xlsx originales están en `respaldos/2026-11-12/`; no sobrescribir ese respaldo | Autor del notebook | No |
| M-08 | Generar conclusiones desde f-strings y completar `CIFRAS_ESCRITAS` (A5 paso 4) tras evaluar 2025 | Autor del notebook | No (sí para el cierre) |
| M-09 a M-13 | Documentar tolerancia de calibración, ruido del LightGBM y limpieza QA/QC; simplificar celdas 110 y 120; mover parámetros a la celda 78 | Autor del notebook | No |
