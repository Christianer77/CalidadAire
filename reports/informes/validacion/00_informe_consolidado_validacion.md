# Informe consolidado de validación

**Fecha de consolidación:** 2026-11-13.
**Naturaleza del documento:** síntesis de los cuatro informes de validación de `reports/informes/validacion/`. No incorpora cálculos nuevos. Cada afirmación remite al informe y al identificador del hallazgo. Cuando una cifra o un estado procede de una lectura directa de los archivos actuales en esta consolidación, así se indica.

Informes sintetizados:

| N.º | Archivo | Contenido |
|---|---|---|
| 01 | `01_validacion_metodologica_pre_2025.md` | Validación metodológica previa a la evaluación de 2025 (hallazgos M-01 a M-13). |
| 02 | `02_validacion_metodologica_post_2025.md` | Validación metodológica posterior a la evaluación de 2025 (hallazgos H-01 a H-07 y cierre de M-01 a M-13). |
| 03 | `03_validacion_cifras.md` | Validación de cifras de los borradores y de la sección 36 del cuaderno (C-01 a C-13), con revalidación del 2026-11-13. |
| 04 | `04_validacion_academica.md` | Validación de forma y rigor académico (A-01 a A-21, S-01 a S-08), con revalidación del 2026-11-13 (N-01 a N-11). |

---

## 1. Objeto y alcance de la validación

**Qué se validó.**

- Informe 01: el cuaderno `notebooks/Project_CalidadAire_final_v3.ipynb` en su estado previo a la evaluación de 2025 (134 celdas; secciones 18 a 28 añadidas ese día), los artefactos de `reports/auditoria/` que fijan los márgenes X y Z y la configuración, los 20 CSV de validación 2022–2024, y el diseño de `Correcciones_por_actividad_plan_3ra_version.md`. No se ejecutó ni modificó el cuaderno.
- Informe 02: el cuaderno en su estado final (174 celdas; secciones 29 a 36), los 17 artefactos nuevos de 2025, los 10 modelos de `models/`, el sello de congelación y las copias de `respaldos/`. No se revisó el `.docx`.
- Informe 03: los borradores `cap1` a `cap5`, `resumen_cambios_4ta_version.md` y la salida de la sección 36 del cuaderno; en la revalidación, además, los anexos A y B y la lista de referencias (solo cifras).
- Informe 04: la forma y el rigor académico de los mismos borradores, contra la plantilla UIDE, el bosquejo, las observaciones del tutor y `referencias_verificadas.md`. No verificó cifras ni comprobó DOI o URL.

**Cuándo.** Informes 01 y 02: 2026-11-12. Informes 03 y 04: pasada inicial el 2026-11-12 y revalidación el 2026-11-13.

**Por qué agente.** Cada informe lo produjo un agente validador distinto del que generó el artefacto: `validador-metodologico` (01 y 02), `validador-cifras` (03) y `validador-academico` (04). Según las reglas del proyecto (`orquestador-titulacion`, punto 4 de las puertas de control), quien valida y quien produce el artefacto son siempre agentes distintos. Los propios informes declaran que los recálculos se hicieron con código propio del validador, sin reutilizar el del autor: el informe 01 reconstruyó las variables y reimplementó el ajuste conforme adaptativo (ACI); el informe 02 reentrenó LightGBM con código propio y obtuvo predicciones idénticas bit a bit; el informe 03 recalculó los máximos diarios y el F1 climatológico desde la base y las probabilidades diarias.

**Límite de la independencia.** La independencia se afirma por el diseño del flujo y por lo que declaran los informes. Esta consolidación no puede comprobar de forma separada que cada agente no haya leído el razonamiento del autor.

---

## 2. Veredicto global y por dimensión

**Veredicto global: APROBADO CON OBSERVACIONES.** Los cuatro informes emiten ese veredicto. Ninguno registra hallazgos CRÍTICOS (01, 02: «Ninguno»; 03: «Ninguno estricto»; 04: «Ninguno»). El contenido de los borradores queda aprobado; la entrega final queda condicionada a tareas del autor (sección 7(b)) y al ensamblado del documento (04, revalidación, §8).

| Dimensión | Informe | Veredicto | Condición expresa |
|---|---|---|---|
| Metodología, antes de 2025 | 01 | Aprobado con observaciones | Se podía evaluar 2025 una vez cerradas M-01, M-02 y M-05 (las tres con «Bloquea = Sí»). |
| Metodología, después de 2025 | 02 | Aprobado con observaciones | Los resultados de 2025 pueden citarse con las salvedades de H-01 a H-04; H-01, H-02 y H-04 bloqueaban su uso en el anteproyecto hasta incorporarlas al texto. |
| Cifras | 03 | Aprobado con observaciones (veredicto final tras la revalidación) | Sin discrepancias numéricas nuevas. Quedan abiertas solo observaciones del cuaderno (C-02, C-03, C-04, C-13) que no afectan al texto del anteproyecto. |
| Forma académica | 04 | Aprobado con observaciones (veredicto final tras la revalidación) | Las 6 observaciones del tutor figuran como atendidas. Quedan tareas del autor que no bloquean el contenido, pero sí la entrega final. |

La primera pasada del informe 03 consideraba bloqueantes los marcadores de cifra pendiente; la primera pasada del informe 04 declaraba que el documento «no es entregable todavía». Ambos bloqueos se cierran en las revalidaciones (03: C-01 corregida y sin marcadores `[CIFRA PENDIENTE]`, `[POR VERIFICAR]` ni `[POR COMPLETAR]` en capítulos y anexos; 04: cuerpo sin marcadores, códigos de hallazgo, rutas ni hashes).

---

## 3. Línea de tiempo del 12 y 13 de noviembre de 2026

Las horas proceden de los informes (02 y 03) y de `reports/auditoria/*.json`. Donde no consta hora en los informes, se indica la marca de modificación del archivo o se declara que no consta.

| Momento | Hecho | Fuente |
|---|---|---|
| 12-nov, ~15:00 a 15:20 | Implementación de las secciones 17 a 28 «en validación» (2022–2024), sin leer 2025. Primera ejecución del cálculo de Z (~10 minutos antes de la final). | Informe 01, M-02 |
| 12-nov, 15:11:34 | Se escribe `umbral_mejora_climatologia.json`: Z = 0 % (rama C, candidato −0,5901 %, peor caso D+2 2022). | Informe 01, M-02; JSON |
| 12-nov, 15:20:52 | Se genera `configuracion_etapa2_congelada.json` (Z, protocolo, datos de modelado, hiperparámetros). Congelación de Z. | Configuración; informe 01, M-02 |
| 12-nov, informe a las 15:32 (marca del archivo) | Validación metodológica 01: aprobado con observaciones; cinco acciones, tres con bloqueo (M-01, M-02, M-05). | Informe 01 |
| 12-nov, hasta las 18:34 | Cierre de bloqueos: adenda 18.3 con el criterio confirmatorio de 2025 (huella `052e49ad…`), `requirements.lock.txt` y ampliación de las huellas. La configuración se modificó a las 18:34:13 (se añadió `criterio_confirmatorio_2025`). | Informe 02, M-01, M-02, M-05, H-06 |
| 12-nov, 18:34:14 y 18:35:09 | Sello de congelación (`sello_congelacion_pre_2025.json`): 7 huellas y notebook sin salidas `bc3a1ded…` (145 celdas); copia en `respaldos/2026-11-12_sellado_pre_2025/`. | Informe 02, puntos 2 y 5 |
| 12-nov, 18:54 a 18:56 | Depuración del código de las secciones 29 a 34 con 2023 como año evaluado, en un directorio temporal y con calibración 2022. Sin leer 2025. | Informe 02, «Unicidad» y H-06 |
| 12-nov, 19:01:42 a 19:01:57 | Evaluación única de 2025: una sola lectura (`lecturas_de_2025 = 1`, `ejecuciones_anteriores = 0`); notebook ejecutado `22260a1b…` (174 celdas). | Informe 02; `resultado_evaluacion_2025.json` |
| 12-nov, 19:04 | Copia `respaldos/2026-11-12_post_evaluacion_2025/`. | Informe 02 |
| 12-nov, hasta las 19:16 | Pasada posterior de edición de 8 celdas markdown (0, 1, 48, 75, 133, 135, 138, 168). Validación 02 (informe guardado a las 19:16): aprobado con observaciones; detecta H-03. Ese mismo minuto se conserva la variante editada en `respaldos/2026-11-12_variante_markdown_editado/` y el cuaderno de `notebooks/` tiene marca de las 19:16. | Informe 02, H-03; marcas de archivo |
| 12-nov y 13-nov | Redacción de los capítulos 1 a 5 y del resumen de cambios (`borrador/`). | Informes 03 y 04 |
| 12-nov (primeras pasadas), 13-nov 08:21 y 08:23 (marca de los informes) | Validaciones 03 (cifras) y 04 (académica): aprobadas con observaciones; marcadores abiertos. | Informes 03 y 04 |
| 13-nov, ~08:01 a 08:25 | Correcciones: CSV derivados `f1_alerta_climatologica_15ugm3_derivado.csv` y `pm25_promedio_diario_maximo_y_percentil98_derivado.csv` (08:01, script `derivados_descriptivos.py`), anexos A y B, lista de referencias y capítulos corregidos. | Informes 03 y 04 (revalidaciones); marcas de archivo |
| 13-nov | Revalidaciones 03 y 04. | Informes 03 y 04 |
| 13-nov, 08:25 | Documento Word «Anteproyecto … (4ta version).docx», generado con `scripts/construir_anteproyecto_docx.py`. | Marca de archivo; script |

**Observación sobre el orden de las marcas de tiempo.** Los archivos `cap1` a `cap5` tienen marca de las 08:24 y `anexo_b` y `pendientes_autor` de las 08:25, es decir, posteriores a las marcas de los informes 03 (08:23) y 04 (08:21). Los informes no registran la hora de lectura, de modo que no puede afirmarse si hubo ediciones posteriores a la última revalidación. Se declara como limitación en la sección 8.

---

## 4. Resultado del contraste de la hipótesis

Los validadores confirmaron que la regla sellada se cumple en los dos horizontes (informe 02, «Recálculo independiente»: todas las cifras declaradas coinciden con el recálculo, y LightGBM reentrenado es idéntico bit a bit; informe 03: tablas de resultados copiadas sin errores).

**Regla sellada.** MAE promedio de Belisario y Centro: (a) mejora de al menos 15 % frente a la persistencia (X = 15 %); (b) MAE no mayor que el de la climatología (Z = 0 %, sin tolerancia). Fuente: `configuracion_etapa2_congelada.json`, `criterio_confirmatorio_2025`; informe 02, M-01.

| Magnitud (2025) | D+1 (24 h) | D+2 (48 h) | Fuente |
|---|---|---|---|
| MAE persistencia (µg/m³) | 7,906 | 8,074 | 02 |
| MAE climatología | 6,385 | 6,370 | 02 |
| MAE LightGBM operativo (principal) | 5,901 | 6,012 | 02 |
| MAE HGB (contraste) | 5,900 | 6,006 | 02 |
| MAE modelo estadístico (OLS) | 6,136 | 6,192 | 02 |
| Mejora de LightGBM sobre la persistencia | 25,36 % | 25,55 % | 02 |
| Mejora de LightGBM sobre la climatología | 7,58 % | 5,62 % | 02 |
| P10 (bootstrap por bloques) de la mejora frente a la climatología | 6,09 % | 4,14 % | 02 |
| Mejora de LightGBM sobre HGB | −0,02 % | −0,10 % (el HGB es ligeramente mejor) | 02, H-02 |
| F1 del modelo frente a la persistencia (15 µg/m³) | 0,581 frente a 0,464 | 0,542 frente a 0,409 | 02, 03 |
| F1 de la alerta climatológica (2025) | 0,555 | 0,556 | 02 H-01; 03 C-06 |
| F1 de la alerta climatológica (validación 2023–2024) | 0,459 | 0,457 | 02 H-01; 03 C-06 |
| BSS frente a la climatología (15 µg/m³) | +0,086 (+0,023 a +0,161) | +0,038 (−0,022 a +0,104) | 02 |
| Cobertura del ACI (nominal 90 %) | 92,4 % | 92,5 % | 02 |
| Veredicto de la regla | Se cumple | Se cumple | 02 |

**Encuadres obligatorios confirmados por los validadores.**

1. **Efecto modesto frente a la climatología** (02, H-02; 04, §1 A-13 y 4.2). La mejora de ~25 % sobre la persistencia refleja sobre todo que la persistencia a 48 y 72 h es una referencia débil: la climatología ya la supera por ~19 % a 21 % (02, H-02). La mejora frente a la climatología es de 7,58 % y 5,62 %. La regla sellada se cumple y es válida; no se afirma más que eso.
2. **HGB ≈ LightGBM** (02, H-02). El modelo designado como principal no supera al contraste: en 2025 el HGB es ligeramente mejor. La diferencia está dentro del ruido del algoritmo declarado (01, M-11). El informe 04 (N-04, N-05) pidió precisar la redacción de esa comparación.
3. **F1 sin ventaja clara frente a la alerta climatológica** (02, H-01; 03, C-06). Frente a la alerta climatológica el modelo queda +0,026 en D+1 y −0,014 en D+2. En validación 2023–2024 el modelo tenía 0,668 y 0,649 frente a 0,459 y 0,457 de la climatología; en 2025 la referencia climatológica subió ~0,10 y la ventaja del modelo desapareció (02, H-01). El F1 solo puede presentarse frente a la persistencia, no como evidencia de superioridad.
4. **Un solo año de prueba y dos estaciones** (02, H-04 a). Las dos estaciones están en el centro urbano; no hay base para generalizar a otros años o estaciones. Otras amenazas del mismo hallazgo: el MAE absoluto de 2025 es menor que en validación en todos los métodos (régimen más limpio); el BSS de D+2 no es concluyente (IC −0,022 a +0,104); los eventos de 25 µg/m³ son solo 6 días (BSS25 de −0,024 y −0,100, no interpretable); la cobertura del ACI está por encima del nominal; los modelos no se reentrenan durante 2025; la hipótesis se evalúa con una regla puntual, sin prueba estadística.

**Hallazgo registrado en 2025 por el propio cuaderno:** BSS de D+2 con intervalo que incluye 0 («no se afirma mejora») (02, M-10 y H-04 e).

**Otros resultados desfavorables que constan en los informes.** El F1 cae de 0,668 a 0,581 (D+1) y de 0,649 a 0,542 (D+2) entre validación y prueba (02, §«Conclusiones del notebook»). Las probabilidades de 2025 resultaron sobrestimadas (03 y `resumen_cambios_4ta_version.md`). La pérdida de MAE entre el escenario diagnóstico y el operativo fue de 0,700 y 0,760 µg/m³ (`resumen_cambios_4ta_version.md`, sección 3).

---

## 5. Estado de las 6 observaciones del tutor

Fuente: informe 04, revalidación, §3, y revalidación del informe 03.

| N.º | Observación | Estado final | Dónde quedó atendida | Evidencia |
|---|---|---|---|---|
| 1 | Añadir la climatología como línea base y exigir en la hipótesis una mejora frente a ella con un margen fijado como el 15 % | ATENDIDA | 1.3, 1.5, 2.2, 3.4, 3.6 y 4.2; Tablas 3.11 y 4.6 | 1.5 (b) «MAE no mayor que el de la climatología»; Z fijado con la misma regla de X; se adoptó Z = 0 % y se justifica porque «no se demuestra superioridad» (04, 1.5 y 3.4). El tutor permitía resolverlo de otra forma si se justificaba. El resumen de cambios incluye la «Nota sobre Z = 0 %». |
| 2 | Indicar cómo se evaluará el nivel de 25 µg/m³ (descriptivo o Brier) y si se usan años de validación | ATENDIDA | 1.6 (objetivo 5), 3.5 «Decisión sobre el nivel de 25 µg/m³» y 4.2 | Brier y BSS sobre 2023–2024, sin F1; se informa el número de eventos (5 y 1 en 2025). Los «≈10 días por estación» del tutor resultaron 5 y 1 en 2025; conviene aclararlo al tutor (04, §6, observación 2). |
| 3 | Añadir cuatro fuentes (Valencia et al., 2020; OMS, 2021; Gibbs y Candès, 2021; Acuerdo 097-A) y eliminar la frase repetida sobre el inventario | ATENDIDA | `referencias_bibliograficas.md` y 2.1 | Las cuatro entradas están presentes y citadas; la lista tiene 21 entradas, todas citadas, sin citas huérfanas (04, §5). Vigencia del Acuerdo 097-A declarada «no verificada». |
| 4 | Matizar «ningún estudio sobre Quito…» y «no existe evidencia… a 24 y 48 h» | ATENDIDA | 1.2, 2.1, 4.2 y Anexo A | «En los estudios revisados…», «La revisión no es sistemática»; se reconocen Bogotá, el Valle de Aburrá y Cuenca. Cuatro matices se apoyan en resúmenes y no en textos completos (ver 7(b), ítems 1, 2, 4 a 7 de `pendientes_autor.md`). En la primera pasada del informe 04 esta observación figuraba como PARCIAL; la revalidación la cierra. |
| 5 | Bosquejo y numeración coherentes con el documento | ATENDIDA | Bosquejo y encabezados | Bosquejo 1.1 a 1.6, 2.1 a 2.3, 3.1 a 3.6, 4.1 y 4.2, 5.1 y 5.2, referencias, anexos A y B; «CAPÍTULO» con tilde. La numeración 1.4 a 1.6 frente a la plantilla queda como decisión del autor con el tutor (`pendientes_autor` 20). |
| 6 | Completar la oración de 1.3 sin verbo | ATENDIDA | 1.3 | «Se evalúa la generación de intervalos de incertidumbre y de probabilidades de excedencia del nivel de 15 µg/m³…». |

---

## 6. Tabla completa de hallazgos

**Criterios de estado.**

- **cerrado**: el informe posterior, o la revalidación, lo da por resuelto, o el texto actual lo resuelve.
- **parcial**: resuelto en parte; el residuo se indica en «Evidencia».
- **abierto**: sin resolver; en la mayoría de los casos no se corrige porque implica modificar el cuaderno congelado.
- **decisión del autor**: queda a criterio del autor o del tutor.
- Donde el estado procede de mi lectura de los archivos actuales (y no de un informe), se marca «[lectura 13-nov]». Esos casos no fueron revalidados por un validador.

La gravedad sigue la clasificación de cada informe (CRÍTICO / ADVERTENCIA / SUGERENCIA).

### 6.1 Informe 01 (M-01 a M-13) y su cierre en el informe 02

| ID | Inf. | Sev. | Descripción | Estado final | Evidencia |
|---|---|---|---|---|---|
| M-01 | 01 | ADVERTENCIA | Criterio de 2025 frente a la climatología no definido para la rama C | cerrado | 02: adenda 18.3, `criterio_confirmatorio_2025`, huella `052e49ad…`, sellada a las 18:34 y verificada en 29.1. Reconciliación con la línea 266 del plan «no verificada». |
| M-02 | 01 | ADVERTENCIA | Congelación incompleta y sin sello independiente | cerrado | 02: sello con 7 huellas y notebook `bc3a1ded…`; las 7 recalculadas coinciden. |
| M-03 | 01 | ADVERTENCIA | Modelo que contrasta X (HGB) y Z (LightGBM) sin declarar | cerrado | 02: declarado en 28.5 y en el JSON; 04: reflejado en 4.2 (limitación 3). |
| M-04 | 01 | ADVERTENCIA | Conocimiento previo de la frecuencia de excedencia de 2025 | cerrado | 02: 28.5 y conclusión 21; 04: 4.2 (limitación 4) y 1.3. |
| M-05 | 01 | ADVERTENCIA | `requirements.txt` con rangos y cabecera desfasada | cerrado | 02: `requirements.lock.txt` (137 líneas), sellado; `requirements.txt` remite al lock. |
| M-06 | 01 | ADVERTENCIA | `%pip install` en el flujo | cerrado | 02: ninguna celda con `%pip` o `!pip`. |
| M-07 | 01 | ADVERTENCIA | Pérdida de procedencia por la regeneración (fechas de descarga, hash de CO.xlsx) | cerrado | 02: inventarios idénticos al sellado; `metadatos_ejecucion.json` separa la fecha original de la reejecución. El hash original de CO.xlsx solo sobrevive en `respaldos/2026-11-12/` (ver 7(f)). |
| M-08 | 01 | ADVERTENCIA | Conclusiones con cifras escritas a mano | cerrado | 02: la celda 173 genera las cifras desde variables (recorrido por AST). Persisten dos afirmaciones cualitativas fijas, aceptadas. Ver C-04 para la afirmación «ninguna cifra a mano». |
| M-09 | 01 | SUGERENCIA | Calibración con 1 a 2 días de objetivo no conocidos | cerrado | 02: documentado en 28.5 y conclusión 21. |
| M-10 | 01 | SUGERENCIA | Asserts tautológicos o condicionados al resultado | parcial | 02: las condiciones dependientes del resultado pasaron a `registrar_hallazgo`; «no re-audité los tautológicos de las celdas 98/100/128». |
| M-11 | 01 | SUGERENCIA | Ruido de LightGBM y selección de hiperparámetros | cerrado | 02: declarado en 28.5; en 2025 el reentrenamiento es idéntico bit a bit. |
| M-12 | 01 | SUGERENCIA | Estilo junior y parámetros dispersos | parcial | 02: parámetros movidos a 18.2; `generador_fuga` sigue compartido por tres celdas y `SEMILLA_Z` reutilizada; las celdas 29 a 36 repiten el problema (H-05). |
| M-13 | 01 | SUGERENCIA | QA/QC con umbrales de 2021 a 2024 aplicados a todos los pliegues | cerrado | 02: declarado en 28.5 y conclusión 12. |

### 6.2 Informe 02 (H-01 a H-07)

| ID | Inf. | Sev. | Descripción | Estado final | Evidencia |
|---|---|---|---|---|---|
| H-01 | 02 | ADVERTENCIA | F1 comparado solo con la persistencia; frente a la alerta climatológica no hay mejora clara | cerrado en el anteproyecto | 04: reflejado en 4.2 «Alerta frente a la climatología», conclusión 5 y 8. 03: CSV derivado de F1 climatológico (C-06). La conclusión 17 del cuaderno no se modificó (ver 7(a)). |
| H-02 | 02 | ADVERTENCIA | Efecto modesto frente a la climatología y HGB sin ventaja inferior a LightGBM | cerrado en el anteproyecto | 04: 4.2 «Lectura del tamaño del efecto»; resumen: «efecto modesto» y «HGB iguala a LightGBM». Las conclusiones 14 y 21 del cuaderno no se modificaron. |
| H-03 | 02 | ADVERTENCIA | El cuaderno final no podía reejecutarse; los hashes citados apuntaban a otra versión | parcial | El autor restauró el cuaderno exacto de la evaluación (marca de archivo de las 19:16; variante editada conservada en `respaldos/2026-11-12_variante_markdown_editado/`). Ningún validador comprobó el hash del cuaderno restaurado. 04: Anexo B.4 documenta la cadena de versiones y la instrucción de no reejecutar. Ver 7(e). |
| H-04 | 02 | ADVERTENCIA | Amenazas a la validez no declaradas (a)–(i) | cerrado | 04: cubiertas por las limitaciones 1, 2, 7, 8, 9 y 13 a 17 (primera pasada) y agrupadas en 15 ítems en la revalidación (S-02). |
| H-05 | 02 | SUGERENCIA | Estilo junior en las secciones 29 a 36 (celdas de 100 a 262 líneas, imports dentro de celdas) | abierto | «Solo en versiones futuras; no tocar lo ejecutado» (02). No se corrige: cuaderno congelado. |
| H-06 | 02 | SUGERENCIA | Evidencia de la depuración con 2023 fuera del proyecto; campo `fecha_generacion` de la configuración sin reflejar su última modificación | abierto | No consta en los informes ni en `respaldos/` que se haya archivado la evidencia [lectura 13-nov: `respaldos/` contiene cuatro carpetas, ninguna de depuración]. El JSON sellado no se edita. |
| H-07 | 02 | SUGERENCIA | Añadir al texto el conforme estático y los contrastes HGB y OLS | cerrado en el anteproyecto [lectura 13-nov] | `cap4` incluye el conforme estático en la Tabla 4.15 y compara HGB y OLS. No añadido a la conclusión 16 del cuaderno. |

### 6.3 Informe 03 (C-01 a C-13 y N-01 a N-03 de la revalidación)

| ID | Inf. | Sev. | Descripción | Estado final | Evidencia |
|---|---|---|---|---|---|
| C-01 | 03 | CRÍTICO (bloqueante de entrega) | `[CIFRA PENDIENTE]` del máximo diario frente a 50 µg/m³ | cerrado | Corregida: 34,1 µg/m³ (Belisario, 27-sep-2024) y 43,1 µg/m³ (Centro, 12-nov-2024); P98 anual 27,7 y 27,9. Origen: `pm25_promedio_diario_maximo_y_percentil98_derivado.csv`. |
| C-02 | 03 | ADVERTENCIA | Sección 36, punto 13: «90,5 %» en lugar de 90,4 % | abierto | La salida de la celda 173 sigue diciendo 90,5 % (D+1). El anteproyecto usa 90,4 %. |
| C-03 | 03 | ADVERTENCIA | Periodo 2021–2025 frente a 2021–2024 en las frecuencias de días sobre 15 y 25 µg/m³ | parcial | Corregida en el borrador; abierta en el cuaderno (punto 10 sin rotular «2021–2025»). |
| C-04 | 03 | ADVERTENCIA | Afirmación «ninguna cifra a mano» con literales sin `assert` | abierto | La celda 173 sigue con 4 `assert` y el literal «3–4 días por año (≈ 1 %)». |
| C-05 | 03 | ADVERTENCIA | Redondeo «95,8 %» para 16.798/17.520 | cerrado | cap4: «95,8 % y 95,9 %». |
| C-06 | 03 | ADVERTENCIA | F1 climatológico sin CSV agregado | cerrado | `f1_alerta_climatologica_15ugm3_derivado.csv` existe, citado en cap4 y cap5; coincide con el recálculo. |
| C-07 | 03 | SUGERENCIA | NO2 de Centro 2025: 68,1 % y 68,06 % | cerrado | cap1 y cap3 usan 68,06. |
| C-08 | 03 | SUGERENCIA | Decimales mezclados en los promedios de MAE | cerrado | cap4: «7,031 (7,0305 con cuatro decimales)…». |
| C-09 | 03 | SUGERENCIA | «Supera el máximo de validación» solo frente a la climatología | cerrado | cap4: «frente a ambas referencias». |
| C-10 | 03 | SUGERENCIA | Primera muestra de entrenamiento: 07:00 y 10:00 | cerrado | cap3 3.6, paso 3 y apéndice. |
| C-11 | 03 | SUGERENCIA | «Centésimas» frente a una diferencia máxima de 0,079 | cerrado | cap4: «menores que 0,08» (máximo 0,0787). Ver contradicción con N-04 (04) en la sección 10. |
| C-12 | 03 | SUGERENCIA | 92,45 y 92,55 frente a 92,4 y 92,5 | cerrado | Nota de la Tabla 4.15. Ver N-08 (04). |
| C-13 | 03 | SUGERENCIA | Sección 36, punto 21: «1 hallazgos» y signo «-0,59» | abierto | Sigue igual en la salida del cuaderno; sin efecto en el texto. |
| N-01 (03) | 03 | SUGERENCIA | `pendientes_autor.md` citaba un hash abreviado `596b6445…` ausente de los JSON | cerrado [lectura 13-nov] | La cita ya no figura en `pendientes_autor.md` ni en el Anexo B. |
| N-02 (03) | 03 | SUGERENCIA | Anexo B.4: «se modificó únicamente texto explicativo» sin archivo de auditoría | abierto | «Declaración del autor, sin archivo de auditoría que la respalde.» El informe 02 sí lo verificó para las 8 celdas editadas y las 99 celdas de código (02, «Markdown»). |
| N-03 (03) | 03 | SUGERENCIA | Anexo A sin cadenas de búsqueda ni conteos | informativo | Limitación declarada, no una discrepancia. Ver `pendientes_autor` 14. |

### 6.4 Informe 04 (A-01 a A-21, S-01 a S-08, N-01 a N-11)

| ID | Inf. | Sev. | Descripción | Estado final | Evidencia |
|---|---|---|---|---|---|
| A-01 | 04 | ADVERTENCIA (bloqueaba) | Anexo A inexistente, citado como respaldo | cerrado | `anexo_a_busqueda_bibliografica.md` existe; sin cadenas literales ni conteos. |
| A-02 | 04 | ADVERTENCIA (bloqueaba) | Primer vacío apoyado en textos no leídos (Mora González, Galárraga) | cerrado en el texto | Redacción condicional «según los resúmenes consultados»; la lectura de los textos completos sigue pendiente (`pendientes_autor` 1 y 2). |
| A-03 | 04 | ADVERTENCIA (bloqueaba) | Afirmación sin cifra sobre 50 µg/m³ | cerrado | Ver C-01. |
| A-04 | 04 | ADVERTENCIA (bloqueaba) | Altitud sin fuente y afirmaciones sanitarias sin cita | cerrado | 1.1: «ciudad andina de altura» sin cifra; frases sin cita retiradas. |
| A-05 | 04 | ADVERTENCIA (bloqueaba) | Lenguaje de proceso interno y rutas en el texto | cerrado [lectura 13-nov] | El residuo N-02 (04) «primera versión del cuaderno» ya no aparece en `cap3`. |
| A-06 | 04 | ADVERTENCIA (bloqueaba) | F1 climatológico sin artefacto; cadena de hashes sin H-03 | parcial | CSV derivado y Anexo B.4 existen; falta registrar la huella del cuaderno final (04, §1 y §8). |
| A-07 | 04 | ADVERTENCIA | Tablas y figuras sin cita o citadas tarde | cerrado | Todas se citan antes de aparecer (excepción: Tabla A.1). |
| A-08 | 04 | ADVERTENCIA | Rutas, hashes y bitácora en el cuerpo | cerrado | Movidos al Anexo B. Residuo: rutas de figuras en comentarios HTML (cap3 ×6, cap4 ×11), que deben eliminarse al ensamblar. |
| A-09 | 04 | ADVERTENCIA (bloqueaba) | Citas y lista APA 7 (OMS/WHO, Acuerdo, Taquet, marcadores) | cerrado [lectura 13-nov] | Entradas sin marcadores; Taquet retirada; el residuo N-01 (04) (sigla WHO definida dos veces) ya no aparece. |
| A-10 | 04 | ADVERTENCIA | Contradicción sobre los trabajos locales «explicativos o contrafactuales» | cerrado | 2.1, cuarto vacío, reescrito. |
| A-11 | 04 | ADVERTENCIA | «Episodios críticos, poco frecuentes» frente a 44–47 % de días | cerrado | 1.2 define «día con excedencia»; 2.1 distingue 15 y 25 µg/m³. |
| A-12 | 04 | ADVERTENCIA | «Cambio de régimen de 2025» sobreafirmado | cerrado | 4.2: «frecuencia de excedencia de 2025»; no se atribuye a una causa. |
| A-13 | 04 | ADVERTENCIA | Conclusiones más fuertes que los resultados | cerrado | Seis reescrituras aplicadas. |
| A-14 | 04 | ADVERTENCIA | Vacío «específico de Quito» aún absoluto | cerrado | «Según los resúmenes consultados»; Cuenca incorporada. |
| A-15 | 04 | ADVERTENCIA | Capítulo 5: falta el objetivo general; recomendación contradictoria | cerrado | 5.1 punto 8: «Objetivo general: cumplido parcialmente»; recomendación 2: «solo después de recalibrarlos». |
| A-16 | 04 | ADVERTENCIA | Tiempos verbales y plazos | cerrado [lectura 13-nov] | El residuo N-09 (04) ya está en pretérito en `cap1` 1.2. |
| A-17 | 04 | ADVERTENCIA | Párrafos casi duplicados; método dentro de la hipótesis | cerrado | Definiciones únicas en 2.2/3.4 con remisiones. |
| A-18 | 04 | ADVERTENCIA | Pasajes de redacción concretos | cerrado | Reescrituras aplicadas. |
| A-19 | 04 | ADVERTENCIA | Siglas usadas antes de definirse | cerrado | Definidas en su primer uso. |
| A-20 | 04 | ADVERTENCIA | Estructura y formato (cap. 5, plantilla 1.4, rótulos, APA 7) | cerrado | Bosquejo 5.1/5.2; rótulos en dos líneas. La numeración 1.4 a 1.6 y el formato Word quedan como decisiones del autor (`pendientes_autor` 20 a 22). |
| A-21 | 04 | ADVERTENCIA | Contenido fuera de lugar (resultados en el cap. 3) | cerrado | Resultados de validación movidos al cap. 4; Tabla 3.11 se conserva en el cap. 3 (declarado en el resumen). |
| S-01 | 04 | SUGERENCIA | Citas de apoyo que faltan | cerrado | Frases retiradas o atenuadas. |
| S-02 | 04 | SUGERENCIA | Limitaciones largas y duplicadas | cerrado | 15 ítems agrupados en Datos, Diseño, Modelo y Evaluación. |
| S-03 | 04 | SUGERENCIA | Voz impersonal («el equipo») | cerrado | — |
| S-04 | 04 | SUGERENCIA | Terminología | cerrado | — |
| S-05 | 04 | SUGERENCIA | Ventana de cinco años (DEC-4) | cerrado | 2.1 declara los tres estudios anteriores a 2021 «incluidos por su relevancia regional»; confirmación con el tutor pedida en el resumen (4.2) y en `pendientes_autor` 23. |
| S-06 | 04 | SUGERENCIA | Valencia et al.: atenuar con «según el resumen» | cerrado | — |
| S-07 | 04 | SUGERENCIA | Punto como separador de miles | decisión del autor | `pendientes_autor` 21. |
| S-08 | 04 | SUGERENCIA | Longitud de frases | cerrado | Párrafos de 1.2 y 4.2 partidos. |
| N-01 (04) | 04 | ADVERTENCIA | Sigla [WHO] definida dos veces | cerrado [lectura 13-nov] | Una sola definición en `cap1` 1.1. |
| N-02 (04) | 04 | ADVERTENCIA | «Primera versión del cuaderno» en el cuerpo | cerrado [lectura 13-nov] | Cláusula ausente en `cap3`. |
| N-03 (04) | 04 | ADVERTENCIA | Resumen de cambios: «10 a 20 entradas» | cerrado [lectura 13-nov] | El resumen dice «Pasa de 10 a 21 entradas» y no menciona Taquet. |
| N-04 (04) | 04 | ADVERTENCIA | «Menores que 0,08» frente a 0,08 en la Tabla 4.4 | cerrado [lectura 13-nov] | La frase ya no consta en `cap4`. Ver sección 10 (contradicción con C-11). |
| N-05 (04) | 04 | ADVERTENCIA | Ruido de LightGBM sin respaldo | cerrado [lectura 13-nov] | `cap4`, limitación 10: «del mismo orden que la diferencia entre la mejor y la peor configuración». |
| N-06 (04) | 04 | SUGERENCIA | Incoherencia sutil en 2.1 | cerrado [lectura 13-nov] | «sus formulaciones pueden ser adecuadas para objetivos explicativos». |
| N-07 (04) | 04 | SUGERENCIA | Antecedente ambiguo en el cierre de 2.1 | cerrado [lectura 13-nov] | `cap2` ahora dice que no ofrece, en lo revisado, evidencia sobre si la base sostiene un pronóstico utilizable. |
| N-08 (04) | 04 | SUGERENCIA | Redondeo 92,4 y 92,5 en la Tabla 4.21 | cerrado [lectura 13-nov] | `cap4` imprime 92,45 y 92,55. |
| N-09 (04) | 04 | SUGERENCIA | Tiempos mezclados en 1.2 | cerrado [lectura 13-nov] | «Se aplicaron… se mitigaron». |
| N-10 (04) | 04 | SUGERENCIA | «Siempre» normativo | cerrado [lectura 13-nov] | cap5: «Reportar la climatología como referencia… además de la persistencia». |
| N-11 (04) | 04 | SUGERENCIA | Compromiso futuro en el resumen §4.3 | cerrado [lectura 13-nov] | Reformulado como «la lectura de los textos completos queda pendiente». |

### 6.5 Recuento por estado

| Estado | Cantidad |
|---|---|
| cerrado | 63 |
| parcial | 5 (M-10, M-12, H-03, C-03, A-06) |
| abierto | 6 (H-05, H-06, C-02, C-04, C-13, N-02 de 03) |
| decisión del autor | 1 (S-07) |
| informativo | 1 (N-03 de 03) |
| **Total** | **76** |

De los 63 cerrados, 16 se cerraron según la lectura del texto actual en esta consolidación y no por una revalidación posterior: los 11 N-xx del informe 04, A-05, A-09, A-16, N-01 del informe 03 y H-07 (marcados «[lectura 13-nov]»).

---

## 7. Hallazgos abiertos y riesgos residuales

### (a) Erratas conocidas de la sección 36 del cuaderno

No se corrigieron para no reejecutar la evaluación de 2025 (`pendientes_autor` 17).

- C-02: el punto 13 dice 90,5 % y el valor correcto es 90,4 %.
- C-03: el punto 10 no rotula el periodo 2021–2025.
- C-13: «1 hallazgos» y el signo «-0,59» con guion corto.
- C-04: la frase «ninguna cifra está escrita a mano» no es del todo exacta (literales «3–4 días por año (≈ 1 %)», «sección 16.3»).
- Los informes 02 y 03 piden además que las conclusiones 14, 17 y 21 incluyan el F1 de la alerta climatológica y la comparación con HGB (H-01, H-02, H-07). No consta que se hayan incorporado al cuaderno; el anteproyecto sí las contiene.
- H-05: celdas de las secciones 29 a 36 demasiado largas, con imports y parámetros fuera de la celda de parámetros.

Ninguna de estas erratas afecta a las cifras del anteproyecto (03, revalidación).

### (b) Pendientes que solo el autor puede cerrar

El archivo de trabajo es `reports/informes/documents/borrador/pendientes_autor.md`, con 23 ítems en tres grupos.

- **Literatura (ítems 1 a 14).** Leer los textos completos de Mora González (2023), Galárraga Salinas (2026), Parra (2025), Casallas et al. (2022), Franceschi et al. (2018), Buestán Andrade et al. (2025) y, opcionalmente, Valencia et al. (2020). Verificar el título en español de Galárraga, las autoras 4 a 6 de Chintalapudi et al. (2026), las páginas de Ke et al. (2017), las páginas y editores de Gibbs y Candès (2021), la vigencia y las páginas del Acuerdo 097-A, la tabla de recomendaciones de la OMS en el PDF del editor y las cadenas de búsqueda y conteos del Anexo A.
- **Datos y reproducibilidad (ítems 15 a 19).** Confirmar el archivo de origen de la Figura 3.1; confirmar el contenido de las celdas 140 a 144 de la copia sellada (Anexo B.3); las erratas de la sección 36 (ver 7(a)); ruido de LightGBM al reordenar columnas (resuelto en el texto); altitud de Quito (restituir solo con fuente citable).
- **Decisiones con el tutor y formato (ítems 20 a 23).** Numeración 1.4 a 1.6 frente a la plantilla; separador de miles; formato del `.docx` (rótulos automáticos, títulos de tabla en dos líneas, páginas horizontales para las Tablas 4.7, 4.16 y 4.17, referencias después del capítulo 5); ventana de cinco años (estudios anteriores a 2021).

El resumen de cambios también pide al tutor confirmar tres puntos (numeración, estudios anteriores a 2021 y atribuciones basadas en resúmenes) y aclarar que Z = 0 % surge de la regla.

### (c) Aspecto visual del .docx no verificado

El `.docx` (4ta versión) se generó con `scripts/construir_anteproyecto_docx.py`. No se pudo convertir a PDF, por lo que su aspecto visual (paginación, tablas anchas, figuras, rótulos) no se verificó. Los validadores revisaron los borradores markdown, no el `.docx`: el informe 02 declara que no lo revisó, y los informes 03 y 04 enumeran solo los archivos markdown y el cuaderno. Esta consolidación tampoco lo revisó.

### (d) Objetivo específico 6 (prototipo) no cumplido

El prototipo no se desarrolló. `resumen_cambios_4ta_version.md` (sección 2) lo declara «No cumplido» y el informe 04 confirma que no aparece como hecho en ningún capítulo (1.3, 3.1, 3.6, 4.2 y 5). Sigue habiendo en 1.2 una mención del plan de doce semanas que incluye «una para el prototipo», redactada en pretérito. Consecuencia: el objetivo general se declara «cumplido parcialmente» (resumen, sección 2).

### (e) Incidente de proceso: edición posterior a la evaluación y restauración

- Tras la evaluación de 2025 (19:01) se editaron 8 celdas markdown del cuaderno (0, 1, 48, 75, 133, 135, 138 y 168). La pasada solo cambió texto markdown; las 99 celdas de código, sus salidas y los `execution_count` quedaron idénticos (02, «Markdown»).
- El validador 02 detectó que esa edición impedía reejecutar el cuaderno de arriba abajo: la aserción de la celda 141 (29.1) compara código y markdown de las celdas 0 a 139 con la copia sellada y habría detenido la ejecución antes de leer 2025 (02, H-03). Además, el hash citado en la conclusión 22 y en `resultado_evaluacion_2025.json` (`22260a1b…`) correspondía a `respaldos/2026-11-12_post_evaluacion_2025/` y no al cuaderno vivo (`596b6445…`).
- El autor restauró el cuaderno exacto de la evaluación. La variante editada se conserva en `respaldos/2026-11-12_variante_markdown_editado/`.
- **Consecuencia.** Algunas celdas selladas de las secciones 1 a 28 hablan de la evaluación de 2025 como «etapa posterior» y la portada dice «Etapa 1». Es el texto de la evaluación y no se corrige. Los textos corregidos solo existen en la variante.
- **Lo que ningún validador comprobó.** El informe 02 describe el cuaderno antes de la restauración. Ningún informe verifica que el cuaderno restaurado sea idéntico (hash `22260a1b…`) al ejecutado. La marca de archivo (19:16) coincide con la creación de la variante, pero eso no es una verificación de contenido.
- **Instrucción vigente.** No reejecutar el cuaderno: volvería a leer 2025, y cualquier cambio del código de modelado invalida los resultados (regla de oro de `orquestador-titulacion`).

### (f) `data/interim/extraidos/CO/CO.xlsx` regrabado con Excel

El archivo fue regrabado con Excel: el hash cambió de `6e48a9d6…` (9.359.019 bytes) a `064cc9e6…` (7.321.918 bytes) con el mismo `.rar` (01, M-07). El contenido es el mismo: el hash de `datos_modelado` coincide con el de X y los 23 reportes de datos restantes son byte a byte iguales. No se reemplazó. El hash original solo sobrevive en `respaldos/2026-11-12/`. Los SHA-256 de los `.rar` y `TAMANO_BYTES` son idénticos; las fechas de descarga originales (`FECHA_DESCARGA`) se perdieron en la regeneración y solo sobreviven en `respaldos/2026-11-12/` (01, M-07). El informe 02 da M-07 por cerrado porque el inventario sellado coincide byte a byte.

### Otros riesgos residuales

- **Pendientes de la documentación del proyecto.** N-1 (confirmación del horizonte con el tutor), N-6 (`src/` y `tests/` vacíos) y la lectura de textos completos. Ver `docs/pendientes_y_hallazgos.md`.
- **Reconciliación de M-01 con la línea 266 del plan original**: no verificada (02, M-01).
- **Ruido del algoritmo.** Con los mismos parámetros, reordenar columnas cambia el MAE de LightGBM entre 7,006 y 7,038 µg/m³ (01, M-11). Los 12 candidatos de la cuadrícula difieren en ≤ 0,015 µg/m³ en el promedio de seis casos.
- **Cobertura del ACI de 2025** (92,4 y 92,5 % frente al 90 % nominal): el informe 02 señala que apenas se adapta; el conforme estático da 94,8 % (02, H-04 f).
- **Frecuencia climatológica del BSS** (2021–2024) sobreestima la excedencia de 2025 (02, H-04 g).

---

## 8. Limitaciones de la propia validación

1. **Los validadores son agentes automáticos.** Sus recálculos son independientes del código del autor, pero no reemplazan la revisión del tutor ni la de un revisor humano.
2. **Textos completos no accesibles.** Varias fuentes se leyeron solo por resumen (Mora González, Galárraga Salinas, Parra, Casallas, Franceschi, Buestán Andrade). Los informes 03 y 04 lo declaran y el texto del anteproyecto lo recoge como «según el resumen consultado».
3. **DOI y URL no reverificados.** El informe 04 declara que no comprobó ninguno; valen los registrados en `referencias_verificadas.md`. La vigencia del Acuerdo 097-A es «no verificada».
4. **Sin revisión visual.** Ningún validador abrió ni renderizó el `.docx` (ver 7(c)).
5. **Cifras por muestreo en el informe 03.** La primera pasada aproxima ~1.350 cifras («por tablas completas y no una a una»); la revalidación contrasta cada número con el conjunto de valores de los CSV y JSON y revisa a mano los restantes.
6. **Revalidaciones parciales.** Solo los informes 03 y 04 incluyen revalidación. Los informes 01 y 02 no se repitieron tras los cambios posteriores. En particular, nadie volvió a validar metodológicamente el cuaderno restaurado (ver 7(e)).
7. **Orden de marcas de tiempo** (sección 3): `cap1` a `cap5` y los anexos tienen marca posterior a las de los informes 03 y 04; no consta si hubo ediciones tras la última lectura.
8. **Elementos no revisados por el informe 02:** el `.docx`, los tautológicos de las celdas 98, 100 y 128 (M-10) y la reconciliación de M-01 con el plan original.
9. **Depuración con 2023 sin evidencia archivada.** Se aceptó con base en los hallazgos del informe 02, pero la evidencia reside fuera del proyecto (H-06).
10. **Esta consolidación** sintetiza lo que constan los informes y verificó por lectura el estado actual de los residuos de 04 (marcados «[lectura 13-nov]»); no recalculó cifras.

---

## 9. Índice de artefactos entregados

Rutas relativas a la raíz del proyecto (`C:\Users\ChristianRuiz\VSProjects\TestCalidadAire`).

| Categoría | Ruta | Contenido |
|---|---|---|
| Cuaderno (congelado) | `notebooks/Project_CalidadAire_final_v3.ipynb` | Etapa 1 (secciones 1 a 16) y Etapa 2 (17 a 36); evaluación única de 2025. Solo lectura. |
| Documento Word | `reports/informes/documents/Anteproyecto_Titulo_Maestria_UIDE (4ta version).docx` | 4ta versión del anteproyecto, generada por script. |
| Borradores | `reports/informes/documents/borrador/cap1_introduccion.md` a `cap5_conclusiones_recomendaciones.md`, `anexo_a_busqueda_bibliografica.md`, `anexo_b_reproducibilidad.md`, `referencias_bibliograficas.md`, `referencias_verificadas.md` | Capítulos, anexos y referencias. No se modifican. |
| Resumen para el tutor | `reports/informes/documents/borrador/resumen_cambios_4ta_version.md` | Cambios de la 4ta versión y puntos que requieren su confirmación. |
| Pendientes del autor | `reports/informes/documents/borrador/pendientes_autor.md` | 23 ítems de verificación. |
| Validación | `reports/informes/validacion/01_…md` a `04_…md` y este `00_informe_consolidado_validacion.md` | Informes de validación. |
| Scripts | `scripts/sellar_congelacion.py`, `scripts/derivados_descriptivos.py`, `scripts/construir_anteproyecto_docx.py` | Sello de congelación; CSV derivados (F1 climatológico, máximos y P98); construcción del `.docx`. |
| Congelación y resultados | `reports/auditoria/umbral_mejora_persistencia.json` (X), `umbral_mejora_climatologia.json` (Z), `configuracion_etapa2_congelada.json`, `sello_congelacion_pre_2025.json`, `residuos_calibracion_pliegue_2024_para_evaluacion_posterior.csv`, `resultado_evaluacion_2025.json`, `bitacora_lectura_prueba_2025.json` | Parámetros fijados antes de 2025, sello y resultado de la evaluación. |
| CSV derivados | `reports/auditoria/f1_alerta_climatologica_15ugm3_derivado.csv`, `reports/auditoria/pm25_promedio_diario_maximo_y_percentil98_derivado.csv` | Orígenes de las cifras añadidas a raíz de C-01 y C-06. |
| CSV de 2025 | `reports/auditoria/*_prueba_2025.csv` (15 archivos) | Tablas de la evaluación única. |
| CSV de validación | `reports/auditoria/*2022_2024*.csv` (20 CSV de validación) | Validación cronológica 2022–2024. |
| Figuras | `reports/figures/g07_…png` a `g14_…png` (Etapa 2) y `g01` a `g06` (Etapa 1) | Importancia, diagnóstico frente a operativo, mejora P10, cobertura, ejemplo de ACI, BSS, MAE y gráficos de 2025. |
| Modelos | `models/*.joblib` (10 archivos) | Climatología, OLS, HGB, LightGBM operativo y diagnóstico, D+1 y D+2, entrenados hasta 2024-12-29 23:00. |
| Entorno | `requirements.txt`, `requirements.lock.txt` (137 líneas, sellado), `.venv`, kernel `calidad-aire-venv` | Dependencias exactas y entorno. |
| Respaldos | `respaldos/2026-11-12/` (copia anterior a la regeneración), `respaldos/2026-11-12_sellado_pre_2025/` (copia sellada), `respaldos/2026-11-12_post_evaluacion_2025/` (cuaderno ejecutado, auditoría y modelos), `respaldos/2026-11-12_variante_markdown_editado/` (variante con markdown editado) | No se modifican. |
| Agentes | `.claude/agents/`: `orquestador-titulacion`, `adquisicion-datos`, `auditor-calidad-datos`, `ingenieria-caracteristicas`, `modelado-pronostico`, `incertidumbre-excedencias`, `evaluacion-final-2025`, `redactor-anteproyecto`, `revisor-notebook`, `validador-metodologico`, `validador-cifras`, `validador-academico` | Los doce agentes del flujo. |
| Documentación | `README.md`, `docs/` (en particular `decisiones_metodologicas.md`, `pendientes_y_hallazgos.md`, `arquitectura_pipeline.md`) | Estado actualizado el 2026-11-13. |

---

## 10. Contradicciones entre informes detectadas al consolidar

1. **Estado del cuaderno final.** El informe 02 (guardado a las 19:16) describe el cuaderno vivo con hash `596b6445…` (con markdown editado) e imposible de reejecutar. El cuaderno de `notebooks/` tiene marca de las 19:16 y el autor declara haberlo restaurado. El informe 02 no puede reflejar esa restauración y ningún informe la verifica (ver 7(e)).
2. **«Menores que 0,08 µg/m³».** El informe 03 (C-11) valida esa redacción para las diferencias entre HGB y LightGBM («máximo 0,0787»). El informe 04 (N-04) la considera contradicha por la Tabla 4.4 (7,22 frente a 7,14 = 0,08 con dos decimales) y pide «no superan 0,08». Ambos tienen razón según los decimales usados. El texto actual de `cap4` ya no contiene la frase.
3. **Número de entradas de la lista de referencias.** La primera pasada del informe 04 cuenta 20; la revalidación corrige a 21 («conté 20 por error»). El informe 03 no se pronuncia. El resumen de cambios dice 21.
4. **Grado de bloqueo.** La primera pasada del 03 y la del 04 declaran bloqueos de entrega por marcadores; las revalidaciones los dan por resueltos. Es una evolución, no una discrepancia.
5. **Observación 4 del tutor.** PARCIAL en la primera pasada del 04; ATENDIDA en la revalidación.
6. **Estado de M-03, M-04 y M-10 entre informes.** El 02 las cierra «en el cuaderno» y no revisó el anteproyecto; el 04 confirma después su reflejo en el texto. Es complementario.
7. **Periodos de las frecuencias de excedencia.** 45,2 % y 41,0 % (2021–2025, sección 36 del cuaderno) frente a 46,5 % y 44,5 % (2021–2024, anteproyecto). El informe 03 (C-03) los declara compatibles, pero obliga a rotular el periodo en cada uso.
8. **Alcance del F1 climatológico.** El informe 02 (H-01) y el 03 (C-06) coinciden en los valores (0,555, 0,556, 0,459, 0,457); el 03 señala que el origen válido era solo el informe 02 más su recálculo, hasta que se generó el CSV derivado.

Ninguna de estas contradicciones modifica una cifra del anteproyecto.
