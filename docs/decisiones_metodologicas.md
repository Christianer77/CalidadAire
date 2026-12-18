# Decisiones metodológicas

Registro de las decisiones de diseño del proyecto, con su motivo y la fuente donde se documentan. Cada decisión tiene un identificador `DM-xx` para citarla desde otros documentos.

| ID | Decisión | Estado |
|---|---|---|
| DM-01 | No usar pronósticos meteorológicos externos | Vigente |
| DM-02 | Unidad de análisis: una estación durante una hora | Vigente |
| DM-03 | Estaciones: Belisario y Centro | Vigente |
| DM-04 | Excluir IUV y PM10 como ausencias estructurales | Vigente |
| DM-05 | Partición cronológica: 2021–2024 entrenamiento, 2025 prueba | Vigente; esquema de validación definido (2026-11-13) |
| DM-06 | Alineación temporal con tolerancia documentada | Vigente |
| DM-07 | Conservar el dato crudo y registrar el motivo de cada invalidación | Vigente |
| DM-08 | Faltantes explícitos, sin imputación | Vigente |
| DM-09 | Umbral diario de 15 µg/m³ y criterio de día válido | Vigente, con justificación pendiente en el anteproyecto |
| DM-10 | Definición del horizonte de pronóstico | Resuelto y aplicado (emisión 00:00; D+1 y D+2); confirmación con el tutor no consta |
| DM-11 | Zona horaria `America/Guayaquil` | Vigente |
| DM-12 | Notebook monolítico como implementación de la etapa 1 | Vigente, con deuda técnica |
| DM-13 | Climatología como segunda línea base y margen Z = 0 % | Vigente, congelada |
| DM-14 | Criterio confirmatorio frente a la climatología: MAE no mayor | Vigente, sellada |
| DM-15 | LightGBM como modelo principal y HGB como contraste | Vigente, congelada |
| DM-16 | Intervalos con ACI implementado directamente (sin MAPIE) | Vigente, congelada |
| DM-17 | Nivel de 25 µg/m³ solo descriptivo | Vigente, congelada |
| DM-18 | Regla de alerta: probabilidad ≥ 0,5 | Vigente, congelada |
| DM-19 | Evaluación única de 2025 y sello de congelación | Ejecutada el 2026-11-12 |

---

## DM-01. No usar pronósticos meteorológicos externos

**Decisión.** Las covariables meteorológicas son observaciones de las estaciones REMMAQ. No se usan pronósticos de Open-Meteo, GFS, ECMWF ni otros proveedores, ni reanálisis como ERA5.

**Motivo.** Un pronóstico operativo a 24 y 48 h solo es válido si cada covariable estaba disponible al emitirlo. Para 2021–2025, Open-Meteo solo conserva un registro homogéneo de temperatura a 24 y 48 h (desde el 23-mar-2021). El resto de variables empieza en 2024, lo que cubre unos 24 de los 60 meses. ERA5 no sirve porque asimila observaciones posteriores al instante, así que sería fuga de información.

**Consecuencia.** El modelo de la etapa 2 solo usará rezagos, ventanas históricas y variables de calendario. Esto se declara como limitación en el anteproyecto.

**Fuente.** [justificacion_exclusion_pronosticos_externos.md](justificacion_exclusion_pronosticos_externos.md). Pendiente: guardar el script de verificación en el repositorio (ver [pendientes_y_hallazgos.md](pendientes_y_hallazgos.md), N-7).

## DM-02. Unidad de análisis: una estación durante una hora

**Decisión.** Cada fila es una combinación `ESTACION` + `HORA`.

**Motivo.** Permite una cuadrícula completa y verificable. El total esperado es 87.648 filas: 2 estaciones × 43.824 horas. El año 2024 tiene 8.784 horas por ser bisiesto.

**Fuente.** [plan_accion_calidad_aire.md](plan_accion_calidad_aire.md), secciones 2 y 5 (fase 9).

## DM-03. Estaciones: Belisario y Centro

**Decisión.** La base analítica solo incluye Belisario y Centro.

**Motivo.** Son las estaciones con cobertura de PM2.5 y de las variables auxiliares en el periodo de estudio. Las demás se conservan en la auditoría de fuentes, pero no en la base analítica.

**Fuente.** [plan_accion_calidad_aire.md](plan_accion_calidad_aire.md), sección 2.

## DM-04. Excluir IUV y PM10 como ausencias estructurales

**Decisión.** IUV y PM10 se excluyen de la base analítica. No se imputan con ceros ni con otros valores.

**Motivo.** La fuente no tiene datos de estas variables para las dos estaciones. IUV solo contiene la estación Jipijapa, y PM10 no contiene Centro ni Belisario. Se trata de una ausencia de cobertura de la fuente, no de un error de descarga ni de consolidación.

**Fuente.** [plan_accion_calidad_aire.md](plan_accion_calidad_aire.md), fase 10. El Informe 1 confirma que la exclusión es correcta.

## DM-05. Partición cronológica

**Decisión.** `PARTICION = ENTRENAMIENTO` para 2021–2024 y `PRUEBA` para 2025.

**Motivo.** Una división aleatoria mezclaría el futuro con el pasado en series temporales. La división por fecha evita esa fuga.

**Esquema de validación (resuelto, 2026-11-13; antes «por decidir», I-7 y N-3).** La columna `PARTICION` sigue distinguiendo solo ENTRENAMIENTO (2021–2024) y PRUEBA (2025). Dentro del entrenamiento se usa una **ventana expansiva por años completos**: los pliegues de validación son 2022, 2023 y 2024, y cada uno se entrena con los años anteriores, con un **hueco de 48 horas** (`GAP_HORAS = 48`) entre el último dato de entrenamiento y el inicio del pliegue. No hay un conjunto de calibración separado: los intervalos y las probabilidades se calibran con los residuos del pliegue de validación anterior (para 2025, el pliegue 2024). Para evaluar 2025 se entrena con todos los datos hasta 2024-12-29 23:00 (67.910 filas por horizonte). Fuente: `reports/auditoria/configuracion_etapa2_congelada.json` (`particiones`, `intervalos.calibracion`); validación metodológica 01 y 02 (`reports/informes/validacion/`).

**Fuente.** [plan_accion_calidad_aire.md](plan_accion_calidad_aire.md), fase 11. Conteos en el Informe 2, sección 3.

## DM-06. Alineación temporal con tolerancia documentada

**Decisión.** Cada fecha original se compara con la hora en punto más cercana. Solo se redondea cuando la diferencia está dentro de la tolerancia configurada en la celda 3.1. Las fechas fuera de tolerancia se reportan en la tabla de excepciones.

**Motivo.** Las fuentes traen marcas como `23:00:03.775` o `22:59:59.995`. Sin tolerancia, esos registros caen en la hora equivocada o se pierden.

**Dato a verificar.** Las notas de la etapa 1 registran una desviación máxima de 33 segundos. Esa cifra viene de una sesión anterior y debe confirmarse en la auditoría actual.

**Fuente.** [plan_accion_calidad_aire.md](plan_accion_calidad_aire.md), fase 6.

## DM-07. Dato crudo, dato validado y motivo

**Decisión.** Cada variable se guarda en cuatro columnas: `VAR_RAW`, `VAR`, `VAR_VALIDO` y `VAR_MOTIVO`. Una invalidación nunca elimina la fila completa.

**Motivo.** Permite auditar cualquier decisión de QA/QC sin volver a descargar las fuentes.

**Fuente.** [plan_accion_calidad_aire.md](plan_accion_calidad_aire.md), fase 8. Detalle en [diccionario_datos.md](diccionario_datos.md).

## DM-08. Faltantes explícitos, sin imputación

**Decisión.** Las horas sin medición quedan como nulos con `SIN_MEDICION`. No se imputan.

**Motivo.** Imputar cambiaría la cobertura reportada y mezclaría datos observados con estimados. El modelo de la etapa 2 debe manejar los nulos.

**Pendiente.** El anteproyecto habla de "observados, faltantes e imputados". Como no hay imputación, la categoría "imputado" no aplica y conviene decirlo en el texto (ver N-8).

**Fuente.** [plan_accion_calidad_aire.md](plan_accion_calidad_aire.md), fase 9. Informe 2, N-8.

## DM-09. Umbral de 15 µg/m³ y criterio de día válido

**Decisión.** Un día supera el umbral si su promedio de 24 horas de PM2.5 es mayor que 15 µg/m³, la guía diaria de la OMS de 2021. Un día es válido con al menos 18 horas válidas. Ese criterio de 18 horas es un supuesto propio. La sección 16 del notebook muestra la sensibilidad a este criterio. También se muestran umbrales más exigentes, incluido 50 µg/m³ de la norma ecuatoriana.

**Resultados verificados (Informe 1, sección 4).** Días sobre 15 µg/m³: 45,2 % en Belisario y 41,0 % en Centro. Días sobre 25 µg/m³: 3,0 % y 2,3 %. Ningún promedio diario supera 50 µg/m³.

**Motivo.** La guía de la OMS se fijó cerca del percentil 99, así que se espera pocos días sobre el umbral. La frecuencia alta de días positivos permite evaluar el F1 con suficientes casos.

**Pendiente.** Agregar la razón sanitaria al anteproyecto (Informe 2, N-9).

**Fuente.** Notebook, celdas 3.1 y sección 16. [reports/auditoria/dias_superan_15ugm3_estacion_anio.csv](../reports/auditoria/dias_superan_15ugm3_estacion_anio.csv).

## DM-10. Definición del horizonte de pronóstico

**Estado: resuelto y aplicado (2026-11-13; antes «por decidir»).** El Marco Teórico del anteproyecto define el horizonte de 24 h como el día siguiente completo, de 24 a 47 h después de la emisión. La **emisión es a las 00:00 del día D**: el objetivo de 24 h es el día **D+1** (24 a 47 h) y el de 48 h es el día **D+2** (48 a 71 h). No existe el horizonte de 72 h.

`Project_CalidadAire_final_v3.ipynb` usa `HORIZONTES = {"D+1 (24 h)": 2, "D+2 (48 h)": 3}` (retraso en días del último dato diario completo disponible a la emisión) y lo congeló en `configuracion_etapa2_congelada.json`. La versión `final.ipynb` tenía `{1, 2}` y quedó superada. La persistencia usa la misma hora a 48 h (D+1) y 72 h (D+2).

**Acción.** Confirmar con el tutor que "día siguiente" es D+1: esa confirmación no consta en los archivos (ver [pendientes_y_hallazgos.md](pendientes_y_hallazgos.md), N-1).

**Fuente.** [reports/informes/Informe_2_coherencia_anteproyecto_vs_notebook.md](../reports/informes/Informe_2_coherencia_anteproyecto_vs_notebook.md), N-1.

## DM-11. Zona horaria `America/Guayaquil`

**Decisión.** Todas las horas están en hora local de Quito, UTC−5, sin horario de verano.

**Motivo.** La fuente publica en hora local y Ecuador no aplica cambio de horario. Documentar la zona evita errores al cruzar con otras fuentes.

**Fuente.** Notebook, celda 3.1 ("--- Tiempo ---").

## DM-12. Notebook monolítico como implementación de la etapa 1

**Decisión.** Toda la lógica de la etapa 1 vive en el notebook. `src/calidad_aire/` y `tests/` están vacíos.

**Motivo.** Es la forma más rápida de tener un flujo reproducible de punta a punta para la etapa 1.

**Deuda.** La prueba anti-fuga está ahora como sección 17.3 del notebook `final_v3`, pero el código reutilizable sigue sin estar en `src/` y `tests/` está vacío (ver N-6 en [pendientes_y_hallazgos.md](pendientes_y_hallazgos.md)).

**Fuente.** [reports/informes/Informe_2_coherencia_anteproyecto_vs_notebook.md](../reports/informes/Informe_2_coherencia_anteproyecto_vs_notebook.md), N-6.

---

Las decisiones DM-13 a DM-19 se registraron el 2026-11-13 a partir de los informes de validación (`reports/informes/validacion/`) y de `reports/auditoria/configuracion_etapa2_congelada.json`, `umbral_mejora_climatologia.json` y `resultado_evaluacion_2025.json`.

## DM-13. Climatología como segunda línea base y margen Z = 0 %

**Decisión.** Además de la persistencia, se usa la climatología como línea base: promedio de PM2.5 por estación, mes y hora del día del objetivo, calculado solo con el entrenamiento de cada pliegue (respaldo: estación por hora si la celda está vacía). El margen Z frente a la climatología se fijó con la misma regla que X: mínimo, entre los seis pares año–horizonte, del percentil 10 (bootstrap por bloques de 7 días, 1.000 remuestras, semilla 43) de la mejora del MAE, redondeado hacia abajo, y si es ≤ 0 se fija en 0. El candidato fue −0,5901 % (peor caso D+2, 2022), así que **Z = 0 %** (rama C: no se demuestra superioridad; se reporta la diferencia, sin tolerancia).

**Motivo.** Observación 1 del tutor a la 3ra versión. X = 15 % sobre la persistencia se fijó con el peor caso de HGB (17,64 %). Con LightGBM, el peor P10 frente a la persistencia es 17,86 %; frente a la climatología, la conclusión (rama C) no depende del algoritmo: con HGB el peor P10 es −1,63 %.

**Fuente.** `reports/auditoria/umbral_mejora_climatologia.json` (huella `2fa761d0…3578`); validación 01, M-01 y M-03.

## DM-14. Criterio confirmatorio frente a la climatología: MAE no mayor

**Decisión.** Con Z = 0 %, la condición (b) de la hipótesis exige que el MAE del modelo, promedio de Belisario y Centro y por horizonte, **no sea mayor** que el de la climatología (`mae_modelo <= mae_climatologia*(1−Z/100)`), sin tolerancia. La condición (a) exige una mejora de al menos 15 % frente a la persistencia. El P10 de la mejora frente a la climatología se reporta como dato descriptivo, sin umbral.

**Motivo.** El informe 01 (M-01) detectó que la regla de lectura de 2025 bajo la rama C no estaba definida. Se fijó el 2026-11-12, antes de sellar y de leer 2025 (adenda 18.3, huella `052e49ad…`).

**Fuente.** `configuracion_etapa2_congelada.json`, `criterio_confirmatorio_2025`; validación 02, cierre de M-01. Resultado: se cumple en D+1 y D+2, con un efecto modesto (mejora de 7,58 % y 5,62 % frente a la climatología).

## DM-15. LightGBM como modelo principal y HGB como contraste

**Decisión.** El modelo principal es `lightgbm.LGBMRegressor` (versión 4.7.0; `objective` l1, 31 hojas, tasa 0,03, 600 árboles, `min_child_samples` 200, semilla 42, determinista), con 27 predictores operativos por horizonte. `HistGradientBoostingRegressor` queda como contraste congelado y es el modelo con el que se fijó X. La configuración se eligió entre 12 candidatas por menor MAE promedio de los seis casos año–horizonte (diferencia entre la mejor y la peor: 0,015 µg/m³). El escenario diagnóstico usa el mismo algoritmo con ocho meteorológicas de la hora objetivo y no es operativo.

**Motivo.** Cerrar M-03 (modelo que fija cada margen). En 2025 el HGB resultó igual o ligeramente mejor que LightGBM (MAE 5,900 y 6,006 frente a 5,901 y 6,012); esa diferencia está dentro del ruido del algoritmo y no se interpreta.

**Fuente.** `configuracion_etapa2_congelada.json` (`modelo_principal`, `contraste_hgb`); validación 01 (M-03, M-11) y 02 (H-02).

## DM-16. ACI implementado directamente (sin MAPIE)

**Decisión.** Los intervalos del 90 % usan conformal dividido con ajuste adaptativo (ACI, Gibbs y Candès, 2021), implementado en el notebook (γ = 0,005; retraso de 2 y 3 días para D+1 y D+2; límite inferior 0; calibración con los residuos absolutos horarios del pliegue anterior por estación y horizonte). No se usa la biblioteca MAPIE, aunque sigue en `requirements.txt`. La cobertura aceptable es 85 % a 95 %.

**Motivo.** El método conforme estándar supone intercambiabilidad y no es válido en series temporales sin ajuste (I-10). El validador metodológico reimplementó el ACI de forma independiente y coincide.

**Fuente.** `configuracion_etapa2_congelada.json` (`intervalos`); validación 01 y 02. Resultado de 2025: cobertura de 92,4 % y 92,5 % frente a 90 % nominal (sobrecobertura moderada).

## DM-17. Nivel de 25 µg/m³ solo descriptivo

**Decisión.** El nivel de 25 µg/m³ se evalúa solo de forma descriptiva con el puntaje de Brier y su puntaje de habilidad (BSS) sobre los años de validación con probabilidad (2023 y 2024). No se usa F1 ni criterio de aprobación.

**Motivo.** Observación 2 del tutor; hay muy pocos eventos. En 2025 hubo 5 días en Belisario y 1 en Centro (6 por horizonte), con BSS de −0,024 y −0,100, que no son interpretables.

**Fuente.** `configuracion_etapa2_congelada.json` (`excedencia.criterio_25`); validación 02 (H-04 d).

## DM-18. Regla de alerta: probabilidad ≥ 0,5

**Decisión.** Se emite alerta de superación de 15 µg/m³ si la probabilidad estimada es **≥ 0,5** (`corte_alerta`). La probabilidad es la proporción de (promedio diario pronosticado + error diario con signo del pliegue anterior) que supera el nivel. Un día es válido con al menos 18 horas válidas, también para la persistencia. El criterio para el BSS frente a la climatología: BSS > 0 con años agrupados y, si el intervalo bootstrap incluye 0, no se afirma mejora.

**Motivo.** Regla fijada antes de 2025 y congelada. Cualquier referencia adicional (la alerta climatológica) se calcula con la misma regla.

**Fuente.** `configuracion_etapa2_congelada.json` (`excedencia`). Hallazgo asociado: el F1 del modelo supera al de la persistencia, pero no de forma clara al de la alerta climatológica (0,555 y 0,556 en 2025; validación 02, H-01).

## DM-19. Evaluación única de 2025 y sello de congelación

**Decisión.** El año 2025 se evaluó una sola vez, el 2026-11-12 (19:01:42 a 19:01:57), con la configuración congelada. Antes se selló (18:34:14) el conjunto de archivos que la fija: X, Z, configuración, residuos del pliegue 2024, `requirements.lock.txt`, `requirements.txt`, base consolidada y notebook sin salidas (145 celdas, `bc3a1ded…`), con copia en `respaldos/2026-11-12_sellado_pre_2025/`. La bitácora registra una sola lectura y ninguna ejecución anterior. Todo cambio de código de modelado después del sello invalida la evaluación. El notebook queda congelado: no se reejecuta.

**Motivo.** Regla de oro del proyecto (`.claude/agents/orquestador-titulacion.md`) y cierre de M-02 (informe 01).

**Fuente.** `reports/auditoria/sello_congelacion_pre_2025.json`, `bitacora_lectura_prueba_2025.json` y `resultado_evaluacion_2025.json`; validación 02 (comprobó las 7 huellas y la unicidad). Incidente de proceso: la edición posterior de 8 celdas markdown y la restauración del cuaderno están en el informe consolidado (`reports/informes/validacion/00_informe_consolidado_validacion.md`, sección 7(e)).
