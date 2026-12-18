# Decisiones metodológicas

Registro de las decisiones de diseño del proyecto, con su motivo y la fuente donde se documentan. Cada decisión tiene un identificador `DM-xx` para citarla desde otros documentos.

| ID | Decisión | Estado |
|---|---|---|
| DM-01 | No usar pronósticos meteorológicos externos | Vigente |
| DM-02 | Unidad de análisis: una estación durante una hora | Vigente |
| DM-03 | Estaciones: Belisario y Centro | Vigente |
| DM-04 | Excluir IUV y PM10 como ausencias estructurales | Vigente |
| DM-05 | Partición cronológica: 2021–2024 entrenamiento, 2025 prueba | Vigente, con esquema de validación pendiente |
| DM-06 | Alineación temporal con tolerancia documentada | Vigente |
| DM-07 | Conservar el dato crudo y registrar el motivo de cada invalidación | Vigente |
| DM-08 | Faltantes explícitos, sin imputación | Vigente |
| DM-09 | Umbral diario de 15 µg/m³ y criterio de día válido | Vigente, con justificación pendiente en el anteproyecto |
| DM-10 | Definición del horizonte de pronóstico | Resuelto en `final_v3`; lectura pendiente de confirmar con el tutor |
| DM-11 | Zona horaria `America/Guayaquil` | Vigente |
| DM-12 | Notebook monolítico como implementación de la etapa 1 | Vigente, con deuda técnica |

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

**Pendiente.** El anteproyecto menciona entrenamiento, validación, calibración y prueba, pero la columna solo distingue dos conjuntos. Hay que decidir el esquema de validación (ver [pendientes_y_hallazgos.md](pendientes_y_hallazgos.md), I-7 y N-3).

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

**Estado: resuelto en código, pendiente de confirmar.** El Marco Teórico del anteproyecto define el horizonte de 24 h como el día siguiente completo, de 24 a 47 h después de la emisión. Si la emisión es a las 00:00 del día D, el objetivo de 24 h es el día D+1 y el de 48 h es el día D+2.

`Project_CalidadAire_final_v3.ipynb` (sección 17) ya usa `HORIZONTES = {"D+1 (24 h)": 2, "D+2 (48 h)": 3}`, lo que coincide con esa lectura. La versión `final.ipynb` tenía `{1, 2}` y quedó superada.

**Acción.** Confirmar con el tutor que "día siguiente" es D+1. Ver [pendientes_y_hallazgos.md](pendientes_y_hallazgos.md), N-1.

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
