# Validación metodológica — 2026-11-12 (segunda auditoría, posterior a la evaluación de 2025)

**Alcance:** `notebooks/Project_CalidadAire_final_v3.ipynb` en su estado final (174 celdas; secciones 29–36 = celdas 140–173), sus 17 artefactos nuevos en `reports/auditoria/` (15 CSV `*_prueba_2025`, `resultado_evaluacion_2025.json`, `bitacora_lectura_prueba_2025.json`), los 10 modelos de `models/`, el sello `reports/auditoria/sello_congelacion_pre_2025.json` (18:34:14), y las copias `respaldos/2026-11-12_sellado_pre_2025/` (18:35) y `respaldos/2026-11-12_post_evaluacion_2025/` (19:04). Informe anterior: `reports/informes/validacion/01_validacion_metodologica_pre_2025.md` (M-01 a M-13). No se ejecutó ni modificó el notebook; los recálculos se hicieron con scripts propios en el directorio temporal, leyendo la base consolidada, los CSV y los JSON. No se revisó el `.docx` del anteproyecto.

**Veredicto:** APROBADO CON OBSERVACIONES — los resultados de 2025 pueden citarse en el anteproyecto, con las salvedades de encuadre de H-01 a H-04 (ninguna cambia una cifra).

## Resumen

La evaluación es única y limpia: el congelado está intacto (7 de 7 huellas del sello coinciden; 52 de 53 archivos de auditoría idénticos a la copia sellada, el distinto es solo la fecha de reejecución en `metadatos_ejecucion.json`), no hay fuga y todas las cifras declaradas se reproducen. Reentrené LightGBM con la configuración congelada y con mi propio código de variables: las predicciones de 2025 son idénticas bit a bit (diferencia máxima 0,0) en D+1 y D+2; los intervalos ACI, las probabilidades, el F1, el Brier y el BSS también coinciden. No hay hallazgos CRÍTICOS. Las observaciones son de encuadre: el F1 solo se compara con la persistencia (frente a la alerta climatológica el modelo no gana en D+2), el efecto frente a la climatología es modesto y el HGB iguala a LightGBM, el notebook final ya no puede re-ejecutarse desde cero por la pasada de markdown, y faltan amenazas a la validez por declarar.

## Hallazgos

### CRÍTICO
Ninguno.

### ADVERTENCIA

- **[H-01] El F1 se compara solo con la persistencia; frente a la alerta climatológica el modelo no mejora de forma clara.** La sección 32.2 y la conclusión 17 reportan F1 0,581 vs 0,464 (D+1) y 0,542 vs 0,409 (D+2), cifras exactas. Pero el notebook también calcula la alerta climatológica (`ALERTA_CLIM_15`) y no la cita. Recalculado, dos estaciones juntas, 15 µg/m³: F1 de la alerta climatológica = 0,555 (D+1) y 0,556 (D+2); el modelo queda +0,026 por encima en D+1 y −0,014 por debajo en D+2. En validación 2023–2024 el F1 climatológico era 0,459 y 0,457 (modelo 0,668 y 0,649), es decir, en 2025 la referencia climatológica subió ~0,10 y la ventaja del modelo desapareció. Evidencia: `probabilidades_diarias_excedencia_prueba_2025.csv` (columnas `O_15`, `ALERTA_CLIM_15`, `ALERTA_MODELO_15`) y `probabilidades_diarias_excedencia_2022_2024.csv`. Esperado: la conclusión 17 debe incluir el F1 climatológico (la persistencia es la referencia más débil). Bloquea el uso del F1 como evidencia de superioridad en el anteproyecto.
- **[H-02] El efecto frente a la climatología es modesto y el modelo "principal" no supera al HGB; el texto no lo dice.** MAE promedio (µg/m³): LightGBM 5,901 / 6,012; HGB 5,900 / 6,006; OLS 6,136 / 6,192; climatología 6,385 / 6,370. Mejora de LightGBM sobre HGB: −0,02 % y −0,10 % (es decir, el HGB es ligeramente mejor); P10 frente a la climatología LightGBM 6,09 / 4,14 % vs HGB 6,11 / 4,24 %; OLS 3,9 / 2,8 % puntual (P10 2,65 / 1,53 %). La conclusión 14 cierra con "la hipótesis se cumple … sin reinterpretarla" y la 21 solo menciona el MAE promedio del HGB (5,953) sin compararlo. Tampoco aclara que la mejora de ~25 % sobre la persistencia refleja sobre todo que la persistencia (48 y 72 h) es una referencia débil: la climatología ya la supera por ~19–21 %. La regla sellada (MAE ≤ climatología) se cumple y es válida; lo que falta es declarar el tamaño real del efecto y que el algoritmo concreto no aporta sobre un HGB.
- **[H-03] El notebook final ya no puede re-ejecutarse de arriba abajo, y los hashes citados apuntan a otra versión.** La celda 141 (29.1) exige `celdas_en_disco[:140] == celdas_selladas[:140]` comparando código **y markdown**. La pasada posterior editó 7 celdas markdown dentro de ese rango (0, 1, 48, 75, 133, 135, 138) y la 168; por tanto, hoy la aserción fallaría y el notebook se detendría en 29.1 antes de leer 2025 (comportamiento protector, pero impide reproducir). Además la salida guardada de 29.1 dice "idénticas a la copia sellada: True" (cierta al ejecutar, obsoleta ahora). El hash citado en la conclusión 22 y en `resultado_evaluacion_2025.json` (`22260a1b…613580`, 174 celdas) coincide con la copia `respaldos/2026-11-12_post_evaluacion_2025/` (verificado, mismo algoritmo `sort_keys`/compacto de la celda 141) y no con el notebook vivo (`596b6445…aebf51`). Esperado: cadena de hashes documentada (sellado `bc3a1ded…` → ejecutado `22260a1b…` → final `596b6445…`) y nota de que no se debe re-ejecutar (la regla de oro del propio notebook). El código y las salidas no cambiaron (ver "Markdown").
- **[H-04] Amenazas a la validez no declaradas (capítulo de resultados).** La sección 28.5 y la conclusión 21 declaran: X con HGB y Z con LightGBM, conocimiento previo de la frecuencia de 2025, tolerancia de calibración, ruido de LightGBM, QA/QC con 2021–2024 y el cambio de régimen. Faltan: (a) **un solo año de prueba y solo dos estaciones**, ambas en el centro urbano: no hay base para generalizar a otros años ni a otras estaciones; (b) **el MAE absoluto de 2025 es menor que en validación en todos los métodos** (LightGBM 7,03 → 5,96; persistencia 9,09 → 7,99) por menor concentración, de modo que la conclusión 19 ("27 de 32 métricas no empeoran") no mide desempeño comparable; la medida comparable es la mejora relativa; (c) la evaluación cubre solo las **horas pareadas con persistencia** (16.786 y 16.798 de 17.520 por horizonte, 95,8 %) y los días válidos exigen ≥ 18 h de dato y de persistencia (692 y 691 de 730); (d) **eventos de 25 µg/m³: 6 días** (5 en Belisario, 1 en Centro): el BSS25 (−0,024 y −0,100) no es interpretable; (e) **BSS D+2 no concluyente** (IC −0,022 a +0,104); aunque está en el texto 17, no figura entre las limitaciones; (f) la **cobertura ACI es 92,4 / 92,5 % frente a 90 % nominal** (sobrecobertura, con intervalos de ~24,5–24,9 µg/m³ de ancho, unas 4 veces el MAE; el conforme estático da 94,8 %, casi en el borde del rango aceptable 85–95 %): la conclusión 19 la cuenta como "empeora" y la 16 como "dentro de la meta", sin discutir que el ACI apenas se adapta (usar un retraso k−1 cambia la cobertura en ≤ 0,0003); (g) la frecuencia climatológica del BSS (2021–2024) sobreestima la excedencia de 2025 (régimen más limpio); (h) modelos y climatología **no se reentrenan durante 2025** (estáticos); (i) la hipótesis se evalúa con una regla puntual sin prueba estadística; el P10 del bootstrap (7 días, 1 año) es descriptivo.

### SUGERENCIA

- **[H-05] Estilo junior en 29–36.** La celda 173 tiene 262 líneas (22 ítems) y la 141 tiene 137 líneas; la 145 tiene 118 y la 165 103. Hay `import` dentro de celdas (`sys`, `joblib`, `sklearn` en 141; `sklearn.metrics` en 147; `re` en la mitad de la 173) en lugar de la celda de parámetros; comprensiones de diccionario y generadores (141: `COLUMNAS_OPERATIVAS_FINAL`; 167: `veredictos_por_horizonte`, `sum(1 for …)`, `min(… for h in HORIZONTES)`; 173: `", ".join(f"…" for …)` anidados); parámetros fuera de la celda de parámetros (`SUFIJO_PRUEBA`, `N_CELDAS_ANTERIORES = 140`, `MES_EJEMPLO_FIGURA = 10`, `BORDES_PROBABILIDAD`). La aserción de 29.1 no compara `COBERTURA_MINIMA/MAXIMA_ACEPTABLE` con `CONFIG["intervalos"]["cobertura_aceptable"]` (son iguales: 0,85 y 0,95). Positivo: banner y markdown previo en cada celda, bucles explícitos, asserts "escritos primero", `registrar_hallazgo` en lugar de asserts condicionados al resultado.
- **[H-06] Evidencia de depuración fuera del proyecto y campo de fecha inconsistente.** La depuración con 2023 (ver sección de unicidad) solo existe en el directorio temporal; si se quiere acreditar, copiar el registro (`harness.log`, `cmd/*.out`, bitácora de depuración) a `respaldos/`. Su bitácora usa la etiqueta "lectura de 2025" aunque evaluó 2023 (confunde). Además `configuracion_etapa2_congelada.json` conserva `fecha_generacion` 2026-11-12 15:20:52 aunque el archivo se modificó a las 18:34:13 (se añadió `criterio_confirmatorio_2025`); el sello (18:34:14) lo cubre, pero el campo no refleja el último cambio.
- **[H-07] Cifras de resultado no incluidas en el texto pero útiles.** Reportar en la conclusión 16 también el conforme estático (94,8 %, 26,5–26,8 µg/m³) como comparación del ACI, y la mejora P10 de HGB/OLS frente a la climatología, para que el lector vea que el resultado no depende del algoritmo.

## Cierre de los hallazgos previos (M-01 a M-13)

| ID | Estado | Evidencia |
|---|---|---|
| M-01 (criterio de lectura de 2025, rama C) | **Cerrado** | Adenda 18.3 (sección 18.3; ítems 16–18) con huella `052e49ad…` y `criterio_confirmatorio_2025` en la configuración; sellada a las 18:34 y verificada en 29.1 antes de leer 2025. Se aplicó tal cual (celda 151: `mae_modelo <= mae_climatologia*(1−Z/100)`). Reconciliación con la línea 266 del plan no verificada. |
| M-02 (congelación incompleta) | **Cerrado** | El sello incluye X, Z, configuración, residuos 2024, `requirements.txt`, `requirements.lock.txt`, base consolidada y el notebook sin salidas (`bc3a1ded…`, 145 celdas); copia en `respaldos/…_sellado_pre_2025/`. Recalculé las 7 huellas y el hash del notebook sellado: coinciden. |
| M-03 (modelo que fija X y Z) | **Parcial** | Declarado en 28.5 (celda 137), conclusión 21 y JSON de resultado. Cerrado en el notebook; el anteproyecto no se revisó. Ver H-02 sobre el HGB. |
| M-04 (conocimiento previo de 2025) | **Cerrado en el notebook** | 28.5 y conclusión 21. Anteproyecto no revisado. |
| M-05 (versiones) | **Cerrado** | `requirements.lock.txt` (137 líneas; pandas 3.1.1, numpy 2.5.4, scikit-learn 1.9.1, lightgbm 4.7.0, statsmodels 0.15.0) sellado; `requirements.txt` mantiene rangos pero lo declara y remite al lock; la celda 141 aserta versiones y `.venv` en el kernel. |
| M-06 (`%pip install`) | **Cerrado** | Sin `%pip`/`!pip` en ninguna celda; solo mensajes `ImportError` con la instrucción de terminal. |
| M-07 (procedencia) | **Cerrado** | `inventario_fuentes.csv` e `inventario_extraccion.csv` byte a byte iguales al sellado; `metadatos_ejecucion.json` separa `fecha_consolidacion_original` de `reejecucion.fecha`. |
| M-08 (conclusiones a mano) | **Cerrado** | Celda 173: recorrí los literales por AST; las constantes con dígitos son solo numeración de ítems, etiquetas de hallazgo (M-xx) y referencias de sección; todas las cifras salen de variables. Persisten dos afirmaciones cualitativas fijas (ítem 18 "no permiten concluir", ítem 21 "impacto despreciable"), aceptables. |
| M-09 (tolerancia de calibración) | **Cerrado** | Documentado en 28.5 y conclusión 21. |
| M-10 (asserts) | **Cerrado en lo condicionado** | Las condiciones dependientes del resultado pasaron a `registrar_hallazgo` (celda 137, y 1 hallazgo real en 2025: BSS D+2). No re-audité los tautológicos de las celdas 98/100/128. |
| M-11 (ruido LightGBM) | **Cerrado** | Declarado en 28.5. En 2025 el reentrenamiento es idéntico bit a bit con el mismo orden de columnas. |
| M-12 (estilo y parámetros) | **Parcial** | `N_CASOS_FUGA_AMPLIADA`, `ANIO_EVALUADO_PRUEBA`, `DIA_T_ACI` están ahora en la celda de parámetros 18.2; `generador_fuga` sigue compartido por tres celdas y `SEMILLA_Z` reutilizada. Las celdas nuevas 29–36 repiten el problema (H-05). |
| M-13 (QA/QC 2021–2024) | **Cerrado** | Declarado en 28.5 y en la conclusión 12 (generada con variables). |

## Integridad del congelado (punto 2)

- Sello: `umbral_mejora_persistencia.json` `a624f813…bd638`, `umbral_mejora_climatologia.json` `2fa761d0…3578`, configuración `49116429…cca`, residuos 2024 `98b37a89…334b`, `requirements*.txt` y base `0faa74b9…fd1`: todos iguales hoy (hash y bytes). X = 15,0 y Z = 0,0 (candidato −0,5901) sin cambios; mtimes: X 2026-10-24 20:06, Z 2026-11-12 15:11, configuración 18:34:13, sello 18:34:14/18:35:09; ninguno posterior al sello.
- Celdas de código 0–139: idénticas a la copia sellada (comparación propia de las 99 celdas de código y sus salidas contra `post_evaluacion`: sin diferencias; contra `sellado`, solo difieren 7 celdas markdown en 0–139 y las celdas 140–144 reemplazadas por 140–173). Las 52 de 53 archivos de auditoría restantes (incluidos los 20 CSV de validación) son byte a byte iguales; el distinto es `metadatos_ejecucion.json` (solo `reejecucion.fecha`: 18:34:15 → 19:01:59).
- Código 29–34: lee `X_PCT`, `Z_PCT`, hiperparámetros LightGBM/HGB, variables operativas y diagnósticas, retraso ACI, nivel, γ, corte 0,5, umbrales, horas mínimas, remuestras, bloque, percentil y semillas desde `CONFIG` y los JSON (celda 141, líneas 4966–4996) y los compara con las variables de las secciones previas con `assert`. Verificado además: `feature_name_` de los 4 modelos LightGBM guardados = lista de la configuración (27 y 35 variables), `n_estimators` 600, y el reentrenamiento propio con esa configuración da predicciones idénticas.

## Fuga en la evaluación final (punto 3)

- Entrenamiento: `HORA < 2024-12-30 00:00` con objetivo observado (67.910 filas por horizonte, último objetivo 2024-12-29 23:00, años 2021–2024; hueco 48 h). Reentrené con mi propio constructor de variables: 0 diferencias.
- Climatología 2021–2024 con el mismo recorte; frecuencia climatológica diaria con `DIA + 1 día ≤ 2024-12-30` (reproducida exactamente, último día 2024-12-29).
- ACI: calibrado con 8.047/8.053 (D+1) y 8.017/8.014 (D+2) residuos horarios absolutos del pliegue 2024 y actualizado con `dia − k` (k = 2 y 3), que es el último día completo observable a las 00:00 de emisión. Mi implementación independiente reproduce todos los límites (diferencia máxima 0,0).
- Prueba de envenenamiento propia: para 6 cortes de 2025 (1-ene, 2-ene, 15-mar, 30-jun, 10-sep, 29-dic) y ambos horizontes, sustituí por ruido todos los datos desde la hora de emisión y recalculé las 27 variables: 463.008 y 463.296 filas probadas, 0 con cambio. Predictores de 2025 disponibles a las 00:00.

## Recálculo independiente (punto 4)

Todas las métricas desde `predicciones_horarias_con_intervalos_prueba_2025.csv` y la base; mismas horas pareadas para los seis métodos (16.786 D+1; 16.798 D+2), sin NaN en predicciones sobre esas horas, `PAREADA` coherente.

| Magnitud (D+1 / D+2) | Declarado | Recalculado | Diferencia |
|---|---|---|---|
| MAE persistencia | 7,906 / 8,074 | 7,9057 / 8,0744 | 0 |
| MAE climatología | 6,385 / 6,370 | 6,3850 / 6,3698 | 0 |
| MAE OLS | 6,136 / 6,192 | 6,1355 / 6,1915 | 0 |
| MAE HGB | 5,900 / 6,006 | 5,8997 / 6,0057 | 0 |
| MAE LightGBM operativo | 5,901 / 6,012 | 5,9008 / 6,0115 | 0 |
| MAE diagnóstico | 5,201 / 5,252 | 5,2011 / 5,2517 | 0 |
| RMSE de todos | (CSV) | máx. dif. 4,8e−6 | 0 |
| Mejora sobre persistencia | 25,36 / 25,55 % | 25,36 / 25,55 % | 0 |
| Mejora sobre climatología | 7,58 / 5,62 % | 7,58 / 5,62 % | 0 |
| P10 vs climatología (semilla 43) | 6,09 / 4,14 % | 6,091 / 4,135 % | 0 (otras 5 semillas: 5,90–6,16 y 3,93–4,17 %, siempre > 0) |
| P10 vs persistencia (semilla 42) | 24,01 / 24,06 % | 24,006 / 24,056 % | 0 |
| Cobertura ACI / amplitud | 92,4 / 92,5 %; 24,5 / 24,9 | 92,45 / 92,55 %; 24,54 / 24,91 | ≤ 0,05 pt |
| F1 modelo vs persistencia (15) | 0,581 vs 0,464; 0,542 vs 0,409 | 0,581 vs 0,464; 0,542 vs 0,409 | 0 |
| BSS vs climatología (15) | +0,086 (+0,023 a +0,161); +0,038 (−0,022 a +0,104) | +0,0865 (+0,023 a +0,161); +0,0376 (−0,022 a +0,104) | 0 |
| Eventos 25 µg/m³ | 5 y 1 | Belisario 5, Centro 1 (D+1 y D+2) | 0 |
| Brier 15 modelo / clim. / pers. | (CSV) | 0,1984 / 0,2172 / 0,3609; 0,2084 / 0,2166 / 0,3977 | 0 |
| LightGBM reentrenado vs guardado | — | diferencia máxima 0,0 (bit a bit) | 0 |

Observación sobre el P10 de la climatología: depende de la semilla en ±0,2 pt; ningún valor se acerca a 0 (mínimo 3,93 %).

## Unicidad de la evaluación (punto 5)

- Una sola lectura: bitácora con 3 eventos (19:01:42 verificación, 19:01:42 lectura, 19:01:57 fin), `lecturas_de_2025 = 1`, `ejecuciones_anteriores = 0`. Todos los artefactos de 2025 tienen mtime 19:01:42–19:01:59; los modelos 19:01:44–19:01:55; la copia sellada de las 18:35 no contiene ningún archivo `*_prueba_2025`. Los 99 `execution_count` son 1…99 consecutivos, sin celdas con error: fue una única ejecución completa de arriba abajo (los CSV sellados se regeneraron a las 19:01 con idéntico hash).
- Decisiones posteriores a ver 2025: ninguna detectada. Código y salidas idénticos entre `post_evaluacion` y el notebook final; la pasada solo cambió 8 celdas markdown.
- Depuración con 2023: **limpia**. El arnés `harness.py` ejecutó las celdas 0–139 del notebook sellado y el código de 29–36 con `ANIO_EVALUADO_FINAL = 2023`, calibrando con el pliegue 2022 en memoria y escribiendo en una carpeta temporal (`dep/`, sin tocar `reports/` ni `models/`). Sus salidas contienen solo 2023 (`ANIO_PRUEBA` = 2023, fechas 2023-01-01 a 2023-12-31); verificó el sello real (18:54, hash `bc3a1ded…`). Las mismas celdas de código (141–167) están literalmente en las partes depuradas; las últimas ediciones de las partes fueron a las 18:55:27 (parte2) y 18:56:21 (parte4: conclusiones), antes de la ejecución de las 19:01. Reserva: lo único visto de 2025 antes era la tabla descriptiva de la sección 16 (ya declarada), y la construcción de variables de 2025 en la depuración no produjo salidas. La evidencia reside fuera del proyecto (H-06).

## Conclusiones del notebook, sección 36 (punto 6)

- Cada cifra de los ítems 13–22 sale de variables calculadas (`veredicto_hipotesis`, `exc15`, `exc25`, `cobertura_promedio`, `perdida_promedio`, `comparacion…`); el texto de 14, 16, 17, 18 y 20 coincide con mis recálculos. Los resultados desfavorables están: BSS D+2 con "no se afirma mejora" (17), BSS25 negativo y "no permiten concluir" (18), caída del F1 de 0,668 → 0,581 y 0,649 → 0,542 (19), cambio de régimen con 40,2 % y 27,2 % vs 46,7 % y 44,6 % (20; verificado con la base: Belisario 28,0/58,0/47,9/52,7/40,2 %, Centro 30,0/55,8/46,8/45,7/27,2 % para 2021–2025).
- Afirmaciones más fuertes que los datos: "la hipótesis se cumple" sin contexto de tamaño de efecto y sin el empate con HGB (H-02); F1 solo frente a la persistencia (H-01); la conclusión 19 usa MAE absolutos entre regímenes distintos y la cobertura por encima del nominal como "empeora" (H-04b/f). Fuera de eso, el texto es fiel.
- Detalle menor: el ítem 13 muestra "-0,59" con guion corto mientras el resto usa "−" (la función `decimal` no normaliza el signo).

## Markdown (punto 7)

La pasada de 8 celdas (0, 1, 48, 75, 133, 135, 138, 168) cambió solo texto markdown: contrasté cada celda contra la copia previa (diff); las 99 celdas de código y sus salidas y `execution_count` son idénticos. Las referencias nuevas son correctas: "secciones 29 a 34" para la evaluación, "sección 35" para la exportación (cierto: celdas 169–171), "secciones 18 a 34" en 35. No quedó texto falso en el cuaderno. Los únicos "evaluación posterior" restantes (protocolo de la sección 18 y descripción de la sección 28) están dentro del protocolo hasheado y de la descripción de la etapa de validación, y son históricos. Tras la pasada, la comprobación 29.1 y la salida guardada de la celda 141 quedan obsoletas (H-03).

## Estilo y reproducibilidad (punto 8)

Ver H-05. Reproducibilidad: kernel `.venv (3.14.3)` y versiones iguales a las congeladas (asertadas en 29.1); `requirements.lock.txt` sellado; semillas 42–47 leídas de la configuración y `default_rng` local en cada bootstrap (`generador_bss_prueba` propio); LightGBM `deterministic=True` y `random_state=42`; los 10 modelos de `models/` cargan con `joblib` en el `.venv` (4 LightGBM con 27/35 variables = configuración; OLS, HGB y climatología con `entrenamiento_hasta` 2024-12-29 23:00 y 67.910 filas). Rutas derivadas de `RAIZ_PROYECTO`. La re-ejecución exacta queda bloqueada por H-03.

## Verificaciones superadas

1. Congelado intacto (X, Z, configuración, residuos, lock, base, notebook sellado) y ninguna modificación posterior al sello.
2. Entrenamiento ≤ 2024-12-29 23:00 con hueco de 48 h; climatología y frecuencia climatológica solo 2021–2024; ACI con retraso k y calibración 2024; 0 fugas en la prueba propia.
3. Todas las cifras declaradas reproducidas; LightGBM idéntico bit a bit; mismas horas pareadas para todos los métodos.
4. Una sola lectura de 2025, con bitácora, mtimes y copia sellada coherentes; depuración con 2023 sin 2025.
5. Conclusiones generadas con f-strings, con las partes desfavorables incluidas.
6. Markdown de la última pasada sin tocar código ni salidas.
7. Hiperparámetros, variables, parámetros ACI, corte 0,5 y semillas de 2025 = congelados.
8. `HORIZONTES`, ausencia de 72 h como horizonte (persistencia a 48 y 72 h) y particiones (67.910 de entrenamiento por horizonte, 17.520 filas de 2025 por horizonte, 87.648 filas de base sin duplicados ESTACION–HORA; la base no cambió de hash).

## Acciones requeridas

| ID | Acción | Responsable (agente) | Bloquea avance |
|---|---|---|---|
| H-01 | Añadir a la conclusión 17 y al capítulo de resultados el F1 de la alerta climatológica (0,555 / 0,556 en 2025; 0,459 / 0,457 en validación) y no presentar el F1 como evidencia de superioridad | Autor del notebook / redactor del anteproyecto | Sí, para citar el F1 |
| H-02 | Redactar el resultado como "cumple la regla sellada; mejora modesta sobre la climatología (7,6 % y 5,6 %) y sin ventaja sobre un HGB"; añadir la comparación LightGBM–HGB–OLS a la conclusión 14/21 | Redactor del anteproyecto | Sí, para citar la hipótesis |
| H-03 | Documentar la cadena de hashes del notebook (sellado → ejecutado → final) y la instrucción de no re-ejecutar (o de usar la copia `post_evaluacion`); no editar código | Autor del notebook | No |
| H-04 | Incluir las amenazas (a)–(i) en el capítulo de resultados/limitaciones | Redactor del anteproyecto | Sí, para el capítulo |
| H-05 | Simplificar celdas 141/173/145/165 y mover imports y parámetros (solo en versiones futuras; no tocar lo ejecutado) | Autor del notebook | No |
| H-06 | Archivar la evidencia de depuración 2023 en `respaldos/`; corregir el campo `fecha_generacion` mediante una nota, no editando el JSON sellado | Autor del notebook | No |
| H-07 | Añadir el conforme estático y los contrastes HGB/OLS al texto | Autor del notebook | No |
