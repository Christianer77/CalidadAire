# CLAUDE.md — Pronóstico probabilístico de PM2.5 en Quito (tesis de maestría)

Idioma de trabajo: **español** (código, comentarios, documentos y respuestas). Nombres de variables y columnas, tal como están en el notebook.

## Qué es este proyecto
Tesis de maestría en Data Science (UIDE): modelo de pronóstico **probabilístico** de PM2.5 a **24 y 48 h (D+1 y D+2)** en las estaciones **Belisario** y **Centro** de la REMMAQ (Quito), con aprendizaje automático supervisado, **solo datos históricos de la REMMAQ** y cuantificación de incertidumbre para evaluar excedencias.
- Equipo (miembros): Kevin Ambuludi, Rodrigo Soria, Christian Ruiz.
- **Fecha de entrega: 08-12-2026.**
- **Documento final del plan de titulación: el anteproyecto, 4ta versión** (`reports/informes/documents/Anteproyecto_Titulo_Maestria_UIDE (4ta version).docx`). Sus fuentes de trabajo son los borradores en `reports/informes/documents/borrador/` (cap1 a cap5, anexos A y B, referencias).
- Plantilla UIDE: 1 Introducción, 2 Revisión de literatura, 3 Desarrollo, 4 Análisis de resultados, 5 Conclusiones y recomendaciones.

## Estado (según los archivos, 2026-11-13)
- Etapa 1 (adquisición, consolidación, QA/QC 2021–2025): completa.
- Etapa 2 (modelado, intervalos, excedencias): completa. **La evaluación única de 2025 se ejecutó el 2026-11-12.**
- Validación (4 informes + consolidado en `reports/informes/validacion/`): **aprobado con observaciones**, sin hallazgos críticos.
- Lo vigente está en `docs/pendientes_y_hallazgos.md` (sección «Pendientes vigentes») y `reports/informes/documents/borrador/pendientes_autor.md`. Consúltalos antes de proponer trabajo; no dupliques su contenido aquí.

## Reglas inviolables (NO hacer sin decisión explícita del autor)
1. **No reejecutar ni editar** `notebooks/Project_CalidadAire_final_v3.ipynb`. Está congelado: reejecutarlo vuelve a leer 2025.
2. **2025 se evaluó una sola vez.** No reajustar modelos, variables, hiperparámetros, X, Z, intervalos ni regla de alerta después de ver 2025; el resultado quedaría contaminado.
3. **No modificar** `respaldos/`, `models/`, `reports/auditoria/sello_congelacion_pre_2025.json`, `configuracion_etapa2_congelada.json` ni los JSON de umbrales (X y Z).
4. **No sobrescribir** el respaldo `respaldos/2026-11-12/` (guarda el hash original de `CO.xlsx`). No editar `data/raw/`.
5. **Sin fuga de datos:** solo observaciones hasta la emisión; nada de pronósticos meteorológicos externos (DM-01); sin imputación (DM-08).
6. **Toda cifra del texto debe rastrearse** a un CSV/JSON de `reports/auditoria/`. No inventar cifras ni referencias; lo no verificado se marca como pendiente.
7. Quien valida y quien produce un artefacto son **agentes distintos**.

## Decisiones metodológicas clave (detalle en `docs/decisiones_metodologicas.md`, DM-01 a DM-19)
- Unidad: una estación-hora. Zona horaria `America/Guayaquil`. Estaciones: Belisario y Centro. IUV y PM10 excluidos (ausencias estructurales).
- Partición cronológica: 2021–2024 entrenamiento; 2025 prueba. Validación expansiva por años (2022, 2023, 2024) con hueco de 48 h; intervalos calibrados con el pliegue anterior.
- Horizonte: emisión 00:00; D+1 = 24 a 47 h, D+2 = 48 a 71 h. No existe horizonte de 72 h. (Confirmación del tutor: no consta.)
- 27 predictores: PM2.5 rezagada, meteorología observada hasta la emisión y calendario. Los contaminantes auxiliares no entran al modelo.
- Líneas base: persistencia (margen X = 15 %) y climatología (margen Z = 0 %). Modelos: estadístico (OLS), LightGBM operativo (principal), LightGBM diagnóstico, HGB (contraste).
- Intervalos: ACI (Gibbs y Candès, 2021) implementado directamente, nivel nominal 90 % (no se usa MAPIE).
- Excedencia: umbral diario 15 µg/m³ (OMS 2021); regla de alerta probabilidad ≥ 0,5; 25 µg/m³ solo descriptivo. Métricas: F1, Brier, BSS.

## Estructura
```text
configs/ data/{raw,interim,processed,external}/ docs/ entregables/ models/ notebooks/ references/
reports/{auditoria,figures,informes,tables}/ respaldos/ scripts/ src/calidad_aire/ tests/
.claude/agents/
```
- `notebooks/Project_CalidadAire_final_v3.ipynb`: notebook canónico (36 secciones; 1–16 etapa 1, 17–36 etapa 2). Los demás en `notebooks/legacy/` son históricos.
- `data/` está ignorado por git (`.gitignore`); se regenera ejecutando el notebook (descarga ~130 MB de https://datosambiente.quito.gob.ec/). Base validada: `data/processed/consolidated/calidad_aire_centro_belisario_2021_2025_horaria_validada.csv` (87.648 filas).
- `scripts/`: `sellar_congelacion.py`, `derivados_descriptivos.py`, `construir_anteproyecto_docx.py`. `entregables/`: `construir_docx.py`, `generar_charts.py`.
- `src/calidad_aire/` y `tests/` existen pero **están vacíos**: el código vive en el notebook (deuda técnica DM-12).
- `docs/README.md` indexa la documentación; `docs/arquitectura_pipeline.md`, `diccionario_datos.md`, `glosario_conceptos.md`.

## Entorno y comandos
- Windows, entorno `.venv` en la raíz; Python 3.14.3 (validado), kernel de Jupyter `calidad-aire-venv`. Requiere UnRAR.
- Instalar: `pip install -r requirements.lock.txt` (versiones exactas selladas; `requirements.txt` solo tiene rangos). Si cambia la versión de pandas, borrar `data/interim/cache/`.
- Verificar el sello de congelación (desde la raíz): `.venv\Scripts\python.exe scripts\sellar_congelacion.py` (se detiene si algún archivo sellado cambió). Úsalo solo si es necesario; escribe en el sello.
- Reconstruir el `.docx`: `scripts/construir_anteproyecto_docx.py` (solo si el autor lo pide).
- **Tests: aún no hay comando oficial** (ver «Tests recomendados»).

## Tests recomendados (propuesta, aún no implementada; requiere aprobación)
Para un proyecto de pronóstico de series temporales con evaluación congelada, en este orden de valor:
1. **No fuga temporal:** que ningún predictor use información posterior a la emisión y que la muestra D+1/D+2 respete los horizontes (la prueba existe como sección 17.3 del notebook: 70 casos, 0 fugas; llevarla a `tests/unit/`).
2. **Integridad de la congelación:** comparar SHA-256 de configuración, umbrales, modelos y notebook sin salidas contra `sello_congelacion_pre_2025.json`.
3. **Esquema y calidad de datos:** columnas esperadas, clave única `ESTACION–HORA`, 87.648 filas, zona horaria, rangos físicos y partición ENTRENAMIENTO/PRUEBA.
4. **Propiedades de métricas:** MAE/RMSE, Brier, BSS y F1 con casos sintéticos conocidos; cobertura del intervalo ACI cercana a 90 % en datos sintéticos.
5. **Consistencia cifras–texto:** que las cifras clave de los borradores coincidan con los CSV de `reports/auditoria/`.
6. **Regresión de modelos:** que los `.joblib` de `models/` carguen y reproduzcan predicciones guardadas (tolerancia numérica).
Herramienta sugerida: `pytest` (no está en `requirements.txt`; agregarlo exigiría decidirlo). Antes de moverlo a `src/`, el código del notebook congelado no debe modificarse: se copia, no se mueve.

## Convenciones de código
- Código del notebook: estilo «desarrollador junior» (español, banners por celda, bucles explícitos, `assert`, una celda markdown que justifica cada bloque).
- Código nuevo fuera del notebook (`src/`, `scripts/`): español en comentarios, rutas con `pathlib` desde la raíz del proyecto, sin leer 2025 salvo que el autor lo autorice.

## Agentes de apoyo (`.claude/agents/`)
El `orquestador-titulacion` coordina (no ejecuta) y exige el informe de un validador antes de pasar de fase; los informes van a `reports/informes/validacion/`.

| Agente | Función |
|---|---|
| `orquestador-titulacion` | Coordina fases y puertas de control; hace cumplir que 2025 se evalúe una sola vez. |
| `adquisicion-datos` | Descarga, hash SHA-256 y extracción de los RAR. |
| `auditor-calidad-datos` | Cobertura, normalización y QA/QC de la base horaria. |
| `ingenieria-caracteristicas` | Rezagos, calendario, muestras por horizonte, prueba de no fuga, líneas base, X y Z. |
| `modelado-pronostico` | Modelo estadístico y gradient boosting (operativo y diagnóstico), validación cronológica. |
| `incertidumbre-excedencias` | Intervalos conformes, probabilidad de excedencia, F1, Brier y BSS. |
| `evaluacion-final-2025` | Evaluación única en 2025 con la configuración congelada (ya ejecutada). |
| `redactor-anteproyecto` | Redacción con cifras trazables a su archivo de origen. |
| `revisor-notebook` | Revisión del notebook contra el plan y el estilo junior. |
| `validador-metodologico` | Auditoría de fuga, uso de 2025, umbrales congelados y reproducibilidad. |
| `validador-cifras` | Cruce de cada cifra del texto con los CSV/JSON de `reports/auditoria`. |
| `validador-academico` | Plantilla UIDE, citas y referencias APA 7, observaciones del tutor. |

## Documentos de redacción
- Cifras con coma decimal; el anteproyecto usa punto como separador de miles (87.648); la guía UIDE no está verificada (pendiente).
- Citas y referencias en APA 7. Verificar en fuente antes de afirmar sobre literatura; ver `referencias_verificadas.md`.
- Antes del ensamblado final se deben eliminar los comentarios HTML y los apéndices de trazabilidad de los borradores.

## Pendientes de información (no constan en los archivos)
- Nombre del tutor: **no se incluye por indicación del autor**.
- Confirmación del tutor sobre el horizonte D+1/D+2, la numeración 1.4–1.6, el separador de miles y la ventana de cinco años de literatura.
- Roles específicos de cada integrante del equipo.
- Fecha de defensa (solo consta la fecha de entrega, 08-12-2026).
- Estado de `.git` y de la rama de trabajo (no verificado).
