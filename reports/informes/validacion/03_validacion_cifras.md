# Validación de cifras — 4ta versión del anteproyecto (borradores) y Conclusiones del notebook (sección 36)

**Alcance:** `reports/informes/documents/borrador/cap1_introduccion.md`, `cap2_revision_literatura.md`, `cap3_desarrollo.md`, `cap4_analisis_resultados.md`, `cap5_conclusiones_recomendaciones.md`, `resumen_cambios_4ta_version.md`; y la salida de la celda 173 (sección 36) de `notebooks/Project_CalidadAire_final_v3.ipynb`.
Fuentes: `reports/auditoria/*.csv|json` (incluidos `*_prueba_2025` y `resultado_evaluacion_2025.json`), la base consolidada `data/processed/consolidated/calidad_aire_centro_belisario_2021_2025_horaria_validada.csv`, informes 01 y 02 de validación y `referencias_verificadas.md`.

**Veredicto:** APROBADO CON OBSERVACIONES. No hay ninguna discrepancia numérica en tablas ni en texto de los cinco capítulos. Hay un marcador de cifra abierto con origen calculable (máximo diario frente a 50 µg/m³, resuelto abajo) y una cifra con redondeo erróneo en la salida del notebook (90,5 %). Antes de entregar hay que resolver los marcadores de la sección 7.

## Resumen
- Cifras comprobadas: unas 1.350, de las cuales unas 1.100 en tablas y unas 250 en texto y conclusiones. El conteo es aproximado porque se verificó por tablas completas y no una a una.
- Coinciden con su origen (con el redondeo declarado): todas salvo las listadas en Hallazgos.
- Discrepantes: 1 en la salida del notebook (90,5 % en vez de 90,4 %) y 1 de redondeo en el cap. 4 (95,8 % en vez de 95,9 %). Ninguna en las tablas 2.1, 3.2 a 3.20 ni 4.1 a 4.16.
- Sin origen en `reports/auditoria/`: el máximo diario frente a 50 µg/m³ (calculado aquí desde la base), el F1 climatológico agregado (recalculado aquí desde `probabilidades_diarias_*`; coincide) y la altitud de 2.850 m (marcador abierto).
- Cada tabla de los capítulos 3 y 4 se comparó fila a fila con su CSV. Todas coinciden. Los hashes de la Tabla 3.2 coinciden con `sello_congelacion_pre_2025.json`.

## Hallazgos

### CRÍTICO
Ninguno estricto. Se mantiene como bloqueante de entrega el marcador de C-01.

- [C-01] cap3, apartado 3.2 («La norma ecuatoriana fija 50 µg/m³…»): `[CIFRA PENDIENTE]` del máximo del promedio diario.
  - Valor calculado desde la base (día válido con al menos 18 h de PM2.5): Belisario **34,1 µg/m³** (27-sep-2024); Centro **43,1 µg/m³** (12-nov-2024). Los mismos máximos valen para 2021–2024 y 2021–2025 (ambos caen en 2024).
  - Percentil 98 anual más alto: Belisario 27,7 µg/m³ (2024); Centro 27,9 µg/m³ (2024). Es el criterio real de la norma.
  - Sin filtro de 18 h, el máximo de Belisario sube a 43,9 µg/m³, también inferior a 50.
  - La frase de la 3ra versión «ninguna estación superó 50 µg/m³ en promedio diario» **es cierta**: 0 días con promedio ≥ 50 en ambas estaciones.
  - Texto propuesto: «En ninguna de las dos estaciones se superó ese valor en promedio diario: el máximo de los días válidos fue 34,1 µg/m³ en Belisario (27 de septiembre de 2024) y 43,1 µg/m³ en Centro (12 de noviembre de 2024), y el percentil 98 anual más alto fue 27,7 y 27,9 µg/m³, respectivamente (ambos en 2024), por lo que la norma no sirve como umbral de evaluación en este período.»
  - Esta cifra no está en ningún archivo de `reports/auditoria/`. Para que tenga origen verificable, el notebook debería exportar un CSV (por ejemplo `maximo_promedio_diario_pm25_estacion_anio.csv`).

### ADVERTENCIA
- [C-02] Notebook, sección 36, punto 13: «cobertura agrupada del intervalo ACI fue 90,5 % (D+1)».
  - Esperado: 90,4 % (`cobertura_amplitud_intervalos_90_2023_2024.csv`, ACI, PROMEDIO, agrupados, COBERTURA = 0,90447). Cap. 3 (Tabla 3.17, texto) y cap. 4 usan 90,4 %.
  - Causa: doble redondeo desde `cifras_citables_validacion.cobertura_aci_agrupada_d1` = 0,9045.
  - Corrección: calcular desde el valor sin redondear, o usar «90,4 % (D+1) y 90,3 % (D+2)».
- [C-03] Discrepancia 3ra versión frente a los archivos: **sí, la 3ra versión usaba 2021–2025**. Recalculado desde la base y desde `dias_superan_15ugm3_estacion_anio.csv`:

  | Estación | Periodo | Días sobre 15 / válidos | % | Días sobre 25 | % |
  |---|---|---|---|---|---|
  | Belisario | 2021–2025 | 788 / 1.744 | 45,2 | 53 | 3,0 |
  | Centro | 2021–2025 | 719 / 1.754 | 41,0 | 40 | 2,3 |
  | Belisario | 2021–2024 | 645 / 1.388 | 46,5 | 48 | 3,5 |
  | Centro | 2021–2024 | 623 / 1.401 | 44,5 | 39 | 2,8 |

  - El borrador es correcto al usar 2021–2024, porque la Tabla 3.6 excluye 2025 deliberadamente.
  - Pero el apéndice del cap. 1 afirma que 45,2/41,0 «no existen en ningún archivo». Sí constan en la salida del notebook (sección 36, punto 10). Los 3,0/2,3 se recalculan desde la base.
  - Coherencia entre documentos: la sección 36 del notebook cita 45,2 % y 41,0 % «en todo el periodo» (2021–2025), mientras el anteproyecto cita 46,5 % y 44,5 % (2021–2024). Ambos son correctos, pero el notebook debe rotular «2021–2025» y el texto del anteproyecto debe decir siempre «2021–2024».
- [C-04] Notebook, celda de la sección 36: el markdown afirma «ninguna cifra está escrita a mano». La celda tiene literales escritos a mano sin `assert`: «3–4 días por año (≈ 1 %)», «sección 16.3», «M-03/M-04/M-09/M-11/M-13». Los 4 `assert` de la celda comprueban solo la longitud, la ausencia de `{`/`nan`, la cifra de la base y el veredicto, no las cifras numéricas.
  - Corrección: añadir `assert` para las cifras clave (87.648; 70.128; 17.520; 25,36; 25,55; 7,58; 5,62), o suavizar la frase («las cifras de resultados se generan desde variables»).
- [C-05] cap4, Limitaciones, punto 14: «(16.786 y 16.798 de 17.520 por horizonte, 95,8 %)».
  - Esperado: 16.786/17.520 = 95,81 % y 16.798/17.520 = 95,88 %.
  - Corrección: «(95,8 % y 95,9 %)».
- [C-06] F1 climatológico agrupado (cap. 4 «Alerta frente a la climatología» y cap. 5 punto 5): no hay CSV agregado. Recalculado desde `probabilidades_diarias_excedencia_prueba_2025.csv` y `probabilidades_diarias_excedencia_2022_2024.csv` (VALIDO, `O_15`, `ALERTA_CLIM_15`):

  | Periodo | Horizonte | F1 climatología | Observación |
  |---|---|---|---|
  | 2025 | D+1 | 0,5552 | modelo 0,5814; diferencia +0,026 |
  | 2025 | D+2 | 0,5556 | modelo 0,5416; diferencia −0,014 |
  | 2023–2024 | D+1 | 0,4595 | el texto dice 0,459 (en el límite del redondeo) |
  | 2023–2024 | D+2 | 0,4571 | el texto dice 0,457 |

  - Coincide con lo citado (0,555; 0,556; 0,459; 0,457). Es un origen válido solo vía el informe 02 y mi recálculo.
  - Acción: exportar un CSV agregado desde el notebook.

### SUGERENCIA
- [C-07] cap1 y cap3: NO2 de Centro 2025 aparece como 68,1 % (cap. 1) y 68,06 % (cap. 3), ambos correctos. Unificar a 68,06 %.
- [C-08] cap3, 3.5, «Comparación de métodos»: «7,03 … 7,225 … 7,077 … 9,093» mezcla 2 y 3 decimales.
  - Valores a 3 decimales: 7,031; 7,225; 7,077; 9,093. El notebook usa 7,03; 7,23; 7,08; 9,09.
  - Unificar a uno de los dos.
- [C-09] cap4, «Validación frente a prueba», observación 2: «supera … en el caso de la climatología, el máximo de validación». También supera el máximo frente a la persistencia (25,36 > 23,59 en D+1; 25,55 > 24,17 en D+2).
  - Corrección: «supera el máximo de validación frente a ambas referencias».
- [C-10] cap3, 3.6 paso 3: «entre el 1 de enero de 2021» frente a `resultado_evaluacion_2025.json` `entrenamiento_final.desde` = 2021-01-01 07:00 (Belisario) y 10:00 (Centro), la primera muestra con rezagos. Añadir «(primera muestra disponible: 1 de enero de 2021 a las 07:00 en Belisario y a las 10:00 en Centro)».
- [C-11] cap3, 3.5: «Frente al contraste HGB las diferencias son de centésimas». La mayor es 0,079 µg/m³ (D+2 2022: 7,1416 frente a 7,2203). Decir «de menos de 0,08 µg/m³».
- [C-12] cap4, Tabla 4.10 muestra 92,45 y 92,55, y el texto 92,4 y 92,5 (0,92449 y 0,92548). Es consistente, pero conviene un único número de decimales.
- [C-13] Notebook, sección 36, punto 21: «1 hallazgos registrados». Es la clave `hallazgos_registrados_en_2025` (1 elemento: BSS D+2), no contradice las «cuatro limitaciones» del borrador (clave `limitaciones`). Corregir la concordancia («1 hallazgo») y el signo «-0,59» (guion) a «−0,59».

## 3ra versión frente a archivos: resumen
Las diferencias de % de días sobre 15 y 25 µg/m³ se explican por el periodo, 2021–2025 en la 3ra versión. Los archivos de auditoría (`dias_sobre_15_y_25_por_estacion_anio_2021_2024.csv`) llevan 2021–2024. Se verificó que la serie de `dias_superan_15ugm3_estacion_anio.csv` (que sí incluye 2025) reproduce 45,2 % y 41,0 % al sumarla.

## Tabla de cifras revisadas (muestra por bloques; todo el bloque coincide salvo lo indicado)
| ID | Cifra / tabla | Ubicación | Origen (archivo, columna) | Estado |
|---|---|---|---|---|
| F-01 | 87.648 filas; 43.824 por estación; 52 columnas; 70.128 / 17.520 | cap. 1, 3, 5; notebook 36.1 y 36.9 | base; `disponibilidad_total.csv` | OK |
| F-02 | 97,13 %; 97,11 % y 97,15 % PM2.5; Tablas 3.4 y 3.5 | cap. 1, 3, 5 | `disponibilidad_total/estacion/estacion_anio.csv` | OK |
| F-03 | Tabla 3.6; 46,5 / 44,5 / 3,5 / 2,8 %; 48 y 39 días; 40,2 y 27,2 %; 356/353; 143/96 | cap. 1–4 | `dias_sobre_15_y_25_*_2021_2024.csv`, `dias_superan_15ugm3_estacion_anio.csv`, `regimen_*_prueba_2025.csv` | OK |
| F-04 | Rachas (84, 80, 726 h), 338.057 marcas, 32,9 s, 122.212/110.640/11.572 duplicados | cap. 3 | `rachas_faltantes_resumen.csv`, `resumen_normalizacion_temporal.csv`, `duplicados_y_conflictos.csv` | OK |
| F-05 | Tabla 3.8 y 1.077 invalidaciones; 738 de RS entre las 8 y las 16 h | cap. 3 y 4 | `resumen_qaqc_alcance.csv`; base (RS_MOTIVO = SALTO) | OK |
| F-06 | Tablas 3.9 y 3.10 (27 predictores; 70 casos, 0 fugas) | cap. 3 | `configuracion_etapa2_congelada.json`; `prueba_no_fuga_ampliada_resumen.csv` | OK |
| F-07 | Tablas 3.11 a 3.14; 17,64 y 17,86 %; −0,59 %; −1,63 %; X = 15; Z = 0 | cap. 1–3 | `mejora_validacion_2022_2024.csv`, `umbral_mejora_*.json`, `resumen_validacion_por_horizonte_anio.csv`, `busqueda_hiperparametros_*` | OK |
| F-08 | Tablas 3.15 y 3.16; 7,03 / 7,225 / 7,077 / 9,093; 0,738; 0,631–0,836 | cap. 3 | `resumen_validacion_...csv`, `perdida_diagnostico_a_operativo_2022_2024.csv` | OK |
| F-09 | Tablas 3.17 y 3.18 (validación 2023–2024) | cap. 3 | `cobertura_amplitud_intervalos_90_2023_2024.csv`, `bss_f1_*_2023_2024*.csv` | OK |
| F-10 | Tabla 3.20; 33.920 / 33.990; huellas Tabla 3.2; 18:34:14, 19:01:42, 19:01:57; 174 y 145 celdas | cap. 3 | `entrenamiento_final_...csv`, `sello_congelacion_pre_2025.json`, `bitacora_*.json`, `resultado_evaluacion_2025.json` | OK |
| F-11 | Tablas 4.1 a 4.16 y valores de texto de 2025 | cap. 4 y 5 | `importancia_permutacion_*`, `errores_mae_rmse_*_prueba_2025`, `contraste_hipotesis_*`, `mejora_*_prueba_2025`, `perdida_*_2025`, `cobertura_*_2025`, `bss_f1_*_2025`, `metricas_excedencia_*`, `curva_fiabilidad_*`, `comparacion_validacion_vs_prueba_*` | OK (salvo C-05) |
| F-12 | Cifras bibliográficas: 13,4 y 217,8; 52.578; 5,438; 0,402; 16.543; 0,1483; 99,37 / 99,71 / 99,70 %; 35 evaluaciones; 3–4 días; 50 y 15 µg/m³ | cap. 1, 2, 4 | `referencias_verificadas.md` | OK |
| F-13 | Conclusiones notebook, puntos 1 a 22 (≈ 190 cifras) | notebook 36 | CSV, JSON y base | OK salvo C-02; punto 10 usa 2021–2025 |
| F-14 | Máximo diario frente a 50 µg/m³ | cap. 3, 3.2 | base (cálculo propio) | resuelto en C-01 |
| F-15 | 2.850 m de altitud; plan de doce semanas | cap. 1 | no consta | marcador abierto / diseño, no medición |

## Marcadores abiertos en los cinco capítulos
- `[CIFRA PENDIENTE]`: cap1 §1.1 (altitud de 2.850 m, falta fuente citable); cap3 §3.2 (máximo diario frente a 50 µg/m³, resuelto en C-01).
- `[POR COMPLETAR]`: cap1, Anexo A (registro de búsqueda).
- `[POR VERIFICAR]`, cap1: §1.2 contrastar Mora González (2023) y Galárraga Salinas (2026); §1.2 horizonte de Casallas y Franceschi.
- `[POR VERIFICAR]`, cap2: §2.1 Mora y Galárraga; §2.1 Franceschi (horizonte); §2.1 Casallas (horizonte y uso); §2.1 vacío 1 Parra (texto completo); Referencias: Casallas (año del volumen), Chintalapudi (nombre de autores, 3 marcadores), Galárraga (título), Gibbs y Candès (páginas), Ke et al. (páginas), Ministerio del Ambiente (vigencia y páginas).
- `[POR VERIFICAR]`, cap3: Figura 3.1 (archivo de origen); §3.6 paso 1 (celdas 140 a 144 de la copia sellada).
- `[POR VERIFICAR]`, cap4: §Discusión, Galárraga (tres marcadores: partición, texto completo y referencias simples).
- Cap5: ninguno.
- Los marcadores de las cabeceras y de los apéndices no van al documento final.

## Acciones requeridas
| ID | Acción | Responsable (agente) | Bloquea avance |
|---|---|---|---|
| C-01 | Sustituir `[CIFRA PENDIENTE]` del cap. 3, 3.2 por el texto propuesto y exportar un CSV de máximos diarios desde el notebook | redactor / autor del notebook | Sí |
| C-02 | Corregir 90,5 a 90,4 % (calcular desde el valor sin redondear) | autor del notebook | No |
| C-03 | Rotular 2021–2025 en el punto 10 del notebook; corregir el apéndice del cap. 1 (45,2 / 41,0 constan en la salida del notebook) | redactor / autor del notebook | No |
| C-04 | Añadir `assert` o suavizar «ninguna cifra está escrita a mano» | autor del notebook | No |
| C-05 | Cap. 4, limitación 14: «95,8 % y 95,9 %» | redactor | No |
| C-06 | Exportar CSV agregado del F1 climatológico (2025 y validación) | autor del notebook | No |
| C-07 a C-13 | Ajustes de redondeo y redacción de las sugerencias | redactor | No |
| Marcadores | Resolver altitud, Anexo A, literatura, Figura 3.1 y celdas 140–144 antes de entregar | redactor / tutor | Sí, para la entrega final |


---

# Revalidación (2026-11-13)

**Alcance:** `cap1_introduccion.md`, `cap2_revision_literatura.md`, `cap3_desarrollo.md` (Tablas 3.1–3.14, Figuras 3.1–3.6), `cap4_analisis_resultados.md` (Tablas 4.1–4.21, Figuras 4.1–4.12), `cap5_conclusiones_recomendaciones.md`, `anexo_a_busqueda_bibliografica.md`, `anexo_b_reproducibilidad.md`, `resumen_cambios_4ta_version.md`, `referencias_bibliograficas.md` (solo cifras) y la salida de la sección 36 del notebook. Nuevos orígenes: `f1_alerta_climatologica_15ugm3_derivado.csv` y `pm25_promedio_diario_maximo_y_percentil98_derivado.csv`.

**Veredicto final: APROBADO CON OBSERVACIONES.** No hay discrepancias numéricas nuevas. Las tablas trasladadas y la fusión MAE+RMSE (Tabla 4.4) se copiaron sin errores. Las referencias cruzadas apuntan a la tabla correcta. No quedan marcadores `[CIFRA PENDIENTE]`, `[POR VERIFICAR]` ni `[POR COMPLETAR]` en los capítulos ni en los anexos. Siguen abiertas solo las observaciones del notebook (C-02, C-03, C-04 y C-13), que no afectan al texto del anteproyecto.

## Método
1. Cada número del cuerpo y de las tablas de los capítulos, los anexos y el resumen se comparó con el conjunto de valores de todos los CSV y JSON de `reports/auditoria/`, redondeados al número de decimales escrito en el texto. Los números sin coincidencia se revisaron a mano.
2. Cada fila de tabla con 3 o más cifras se contrastó con una única fila de su CSV o JSON de origen. Las filas que combinan filas distintas (pivotes, fusiones, tablas por año) se revisaron a mano contra los valores ya validados en la primera pasada.
3. Se verificaron los 64 caracteres de cada hash de los anexos frente al sello, la configuración y `resultado_evaluacion_2025.json`.
4. Se extrajo cada referencia «Tabla X.Y» y «Figura X.Y» y se comprobó que la tabla citada contiene la cifra.

## Resultado
- Solo salieron sin coincidencia automática 338.057; 122.212; 110.640; 11.572; 17.160; 34.080; 51.265; 52.578; 16.543 y 88.000 (cita de la 3ra versión). Todos están validados por otra vía:
  - Los conteos de marcas y duplicados salen de `resumen_normalizacion_temporal.csv` y `duplicados_y_conflictos.csv` (sumas verificadas en la primera pasada).
  - Las filas de entrenamiento 17.160, 34.080 y 51.265 salen de la salida de la celda 69 del notebook.
  - 52.578 y 16.543 provienen de `referencias_verificadas.md`.
- Tabla 4.4 (MAE y RMSE fusionados): las celdas de RMSE se compararon una a una con `errores_mae_rmse_todos_los_metodos_2022_2024.csv` y las de MAE con las de la primera pasada. Coinciden y el orden de columnas es el del encabezado.
- Tablas 3.4, 3.14, 4.2, 4.6, 4.13, 4.20 y 4.21: valores idénticos a los validados antes y a su CSV.
- Hashes del Anexo B: las 10 huellas completas y las dos abreviadas (`bc3a1dde…`, `22260a1b…`) coinciden con `sello_congelacion_pre_2025.json` y `resultado_evaluacion_2025.json`.
- Anexo A: las cifras (19 estaciones, hasta 4 días, 3 estaciones, 13 estaciones, 2010–2015, R² 0,701, 7 años) coinciden con `referencias_verificadas.md`. El conteo «cuatro estudios más uno en Cuenca» es coherente con la Tabla A.2.
- Redondeos comprobados: F1 climatológico 0,45946 → 0,459 (validación D+1); 0,45709 → 0,457; 0,55518 → 0,555; 0,55556 → 0,556; diferencias 0,02622 → +0,026 y −0,01398 → −0,014.

## Estado de cada discrepancia previa
| ID | Estado | Evidencia |
|---|---|---|
| C-01 máximo diario frente a 50 µg/m³ | **Corregida** | cap3 §3.2 dice 34,1 (Belisario, 27-sep-2024) y 43,1 µg/m³ (Centro, 12-nov-2024), P98 27,7 y 27,9. El origen es `pm25_promedio_diario_maximo_y_percentil98_derivado.csv` (34,14; 43,10; 27,66; 27,88; 0 días ≥ 50). Coincide con mi cálculo. |
| C-02 notebook, «90,5 %» | **Abierta** | La salida de la celda 173 sigue diciendo 90,5 % (D+1). El anteproyecto usa 90,4 % (correcto), así que no hay incoherencia en el texto. Requiere cambiar el código de la celda 173 (sección 36). |
| C-03 2021–2025 frente a 2021–2024 | **Corregida en el borrador; abierta en el notebook** | cap1 y cap3 usan 2021–2024 y el apéndice de cap3 explica que 45,2 / 41,0 / 3,0 / 2,3 son de 2021–2025 (origen en el CSV derivado: 788/1.744; 719/1.754; 53; 40). El punto 10 del notebook dice «en todo el periodo» sin rotular «2021–2025». |
| C-04 «ninguna cifra a mano» sin `assert` | **Abierta** | La celda sigue con 4 `assert` y el literal «3–4 días por año (≈ 1 %)». |
| C-05 «95,8 %» | **Corregida** | cap4, Limitaciones, punto 2: «95,8 % y 95,9 %». |
| C-06 CSV agregado del F1 climatológico | **Corregida** | `f1_alerta_climatologica_15ugm3_derivado.csv` existe, está citado en cap4 y cap5, y sus valores coinciden con mi recálculo. |
| C-07 NO2 68,06 | **Corregida** | cap1 y cap3 usan 68,06. |
| C-08 decimales de los promedios | **Corregida** | cap4: «7,031 (7,0305 con cuatro decimales, Tabla 3.12), 7,225, 7,077 y 9,093». |
| C-09 máximo de validación frente a ambas referencias | **Corregida** | cap4, «Validación frente a prueba», observación 2. |
| C-10 07:00 y 10:00 | **Corregida** | cap3 §3.6, paso 3, y su apéndice. |
| C-11 «centésimas» | **Corregida** | cap4: «menores que 0,08 µg/m³» (máximo 0,0787). |
| C-12 92,45 / 92,55 | **Corregida** | La nota de la Tabla 4.15 explica la correspondencia con 92,4 y 92,5. |
| C-13 notebook «1 hallazgos» y «-0,59» | **Abierta** | Sigue igual en la salida del notebook. Sin efecto en el texto. |

## Discrepancias nuevas
Ninguna numérica. Observaciones menores, solo SUGERENCIA:
- [N-01] `pendientes_autor.md` cita un hash abreviado `596b6445…` que no figura en ningún JSON de `reports/auditoria/`. Está fuera del alcance de los cinco capítulos. Verificarlo contra la huella del cuaderno final antes de usarlo en el anteproyecto.
- [N-02] Anexo B, §B.4: «se modificó únicamente texto explicativo de celdas de texto». El cuaderno conserva 174 celdas, igual que `celdas_al_empezar`, pero no puedo confirmar el contenido sin la copia de ese momento. Queda como declaración del autor, sin archivo de auditoría que la respalde.
- [N-03] Anexo A, Tabla A.1: no se conservan cadenas de búsqueda ni conteos de resultados (declarado en la nota). Es una limitación declarada, no una discrepancia.

## Referencias cruzadas
Se revisaron todas las referencias a tablas y figuras de los cinco capítulos, los anexos y el resumen. Todas apuntan a la tabla o figura que contiene la cifra citada. Comprobaciones representativas: cap3 «Tabla 4.20» (frecuencias de 2025); cap3 «Tablas 4.2 y 4.3» y «Tabla 3.11» (márgenes); cap4 «Tabla 3.14» (horas evaluadas); cap4 «Tabla 4.7» (BSS −0,025 y −0,058); cap4 «Tabla 4.5» (13,65 %); cap4 «Tabla 3.5» (días válidos); cap4 «Tabla 4.21» (5,46 y 3,32); cap5 «Tablas 3.3 y 3.4» y «Tabla 3.9»; Anexo B «Tabla 3.13»; resumen «Tabla 3.11». No quedan referencias a la numeración antigua.

## Acciones pendientes
| ID | Acción | Responsable | Bloquea avance |
|---|---|---|---|
| C-02, C-13 | En la celda 173 del notebook, calcular la cobertura desde el valor sin redondear (90,4 %), corregir «1 hallazgos» y usar «−0,59» | autor del notebook | No (el anteproyecto ya es correcto) |
| C-03, C-04 | Rotular «2021–2025» en el punto 10 y añadir `assert` para las cifras clave, o suavizar «ninguna cifra está escrita a mano» | autor del notebook | No |
| N-01, N-02 | Verificar `596b6445…` y la afirmación de B.4 | autor | No |
