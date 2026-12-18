# Arquitectura y flujo de datos

Este documento describe cómo fluyen los datos desde el portal de la REMMAQ hasta la base horaria validada, qué produce cada paso y cómo está organizado el repositorio **hoy**. Donde el README describe una estructura que no existe, aquí se indica la diferencia.

## 1. Flujo de la etapa 1

```mermaid
flowchart TD
    A["Portal datosambiente.quito.gob.ec<br/>14 RAR + Marco_QAQC_REMMAQ.pdf"] -->|descarga con validación HTTP y SHA-256| B["data/raw/ambiente_quito/<br/>(sin editar)"]
    B -->|unrar / rarfile| C["data/interim/extraidos/VAR/VAR.xlsx<br/>un Excel por variable"]
    C -->|copia .pkl por hash| D["data/interim/cache/<br/>(se regenera)"]
    C --> E["Auditoría histórica<br/>reports/auditoria/"]
    C --> F["Normalización de estaciones<br/>y de hora (tolerancia)"]
    F --> G["Resolución de duplicados<br/>y tabla de conflictos"]
    G --> H["QA/QC: RAW + valor validado + motivo"]
    H --> I["Cuadrícula horaria 2021–2025<br/>2 estaciones x 43.824 horas = 87.648 filas"]
    I --> J["data/processed/consolidated/<br/>calidad_aire_centro_belisario_2021_2025_horaria_validada.csv"]
    J --> K["Etapa 2: modelado y evaluación única de 2025 (completa)"]
```

Cada paso produce un artefacto verificable:

| Paso | Entrada | Salida |
|---|---|---|
| Descarga | Enlaces del portal | 14 RAR y el PDF de QA/QC, con inventario de fuentes (URL, tamaño, fecha y SHA-256). |
| Extracción | RAR | Un Excel por variable. Debe haber exactamente uno por variable. |
| Auditoría | Excel crudos, antes de filtrar | Matriz de cobertura variable–estación–año. |
| Normalización | Nombres de estación y fechas | Catálogo nombre original → nombre normalizado y tabla de excepciones temporales. |
| Duplicados | Claves `VARIABLE–ESTACION–HORA` repetidas | Reporte de duplicados y tabla de conflictos. No se promedian conflictos en silencio. |
| QA/QC | Valores normalizados | Columnas `_RAW`, valor validado, `_VALIDO` y `_MOTIVO` por variable. |
| Consolidación | Todo lo anterior | CSV con una fila por estación y hora. |

## 2. Notebook principal

El flujo completo vive en **`notebooks/Project_CalidadAire_final_v3.ipynb`**, el notebook canónico desde el 6-nov-2026. Es un notebook monolítico: la lógica de descarga, auditoría, QA/QC y exportación está en sus celdas, no en módulos de `src/`.

Secciones principales, según sus encabezados:

| Sección | Contenido |
|---|---|
| 1 | Objetivo y alcance. |
| 2 | Unidad de análisis: una estación durante una hora. |
| 3 | Configuración: librerías, parámetros (3.1) y rutas (3.2). |
| 4 | Descarga de fuentes: búsqueda de enlaces (4.1), funciones de apoyo (4.2) e inventario con hash (4.3). |
| 5 | Extracción e inventario, con lectura de los Excel (5.1). |
| 6 | Auditoría histórica por variable y estación, antes de filtrar. |
| 7 | Normalización de nombres de estaciones y matriz de cobertura variable–estación–año (7.1). |
| 8 | Normalización temporal: formato largo (8.1) y redondeo con tolerancia (8.2). |
| 9 | Resolución de duplicados horarios. |
| 10 | QA/QC según el marco de la REMMAQ: parámetros (10.1), valores vecinos y rachas (10.2), umbrales estadísticos (10.3), aplicación (10.4), resumen (10.5) y ceros y negativos (10.6). |
| 11–15 | Selección de Centro y Belisario, exclusión de IUV y PM10, consolidación 2021–2025, partición entrenamiento/prueba y auditoría final de cobertura. |
| 16 | Proporción de días con PM2.5 sobre 15 µg/m³. |
| 17 | Umbral mínimo de mejora (X) sobre la persistencia: parámetros (17.1), muestras (17.2), prueba automática de no fuga (17.3), validación cronológica 2022–2024 (17.4), cálculo de X (17.5) y congelamiento de X antes de evaluar 2025 (17.6). |
| 18 a 28 | Etapa 2, validación 2022–2024: protocolo y adenda del criterio de 2025 (sección 18, con parámetros en 18.2 y adenda en 18.3), climatología y margen Z, modelo estadístico, gradient boosting operativo y diagnóstico, intervalos conformes (ACI), probabilidad de excedencia (F1, Brier, BSS), nivel de 25 µg/m³, pruebas de no fuga ampliadas y amenazas a la validez (28.5). |
| 29 a 34 | Evaluación única de 2025 con la configuración congelada (29.1 verifica el sello y las versiones antes de leer 2025). |
| 35 | Exportación (artefactos de 2025 y modelos a `models/`). |
| 36 | Conclusiones (22 ítems, generados con variables). |

> **Cuaderno congelado.** Tras la evaluación de 2025 no se reejecuta ni se edita: volvería a leer 2025. Las secciones 17 a 36 se añadieron en la Etapa 2 (36 secciones en total). El detalle de qué sección hace qué se tomó de los informes de validación 01 y 02; el número exacto de cada subsección debe verificarse en el propio notebook.

La celda 3.1 concentra los parámetros. Según el README y el plan, incluyen las estaciones Belisario y Centro, el periodo 2021–2025, la frecuencia horaria, la zona horaria `America/Guayaquil` (UTC−5, sin horario de verano) y el año de prueba 2025.

> **Nota:** la lista de secciones se tomó de los encabezados de `final_v3`. Su contenido no se revisó celda por celda en esta pasada.

## 2b. Etapa 2 y agentes (completa, 2026-11-13)

La Etapa 2 añadió las secciones 18 a 36 al mismo notebook, después de la 17: climatología y margen Z, modelo estadístico, gradient boosting (operativo y diagnóstico), intervalos conformes al 90 %, probabilidad de superar 15 µg/m³ (F1, Brier, BSS), nivel de 25 µg/m³ descriptivo y una evaluación única en 2025 (secciones 29 a 36, ejecutada el 2026-11-12). Los horizontes son 24 y 48 h (D+1 y D+2).

**Artefactos nuevos de la Etapa 2.**

| Ruta | Contenido |
|---|---|
| `models/` | 10 modelos `.joblib` entrenados con 2021–2024 (climatología, OLS, HGB, LightGBM operativo y diagnóstico, para D+1 y D+2). |
| `scripts/` | `sellar_congelacion.py` (sello de congelación), `derivados_descriptivos.py` (F1 climatológico y máximos diarios) y `construir_anteproyecto_docx.py` (genera el `.docx`). |
| `reports/auditoria/` | JSON de congelación (`umbral_mejora_persistencia.json`, `umbral_mejora_climatologia.json`, `configuracion_etapa2_congelada.json`, `sello_congelacion_pre_2025.json`) y de resultado (`resultado_evaluacion_2025.json`, `bitacora_lectura_prueba_2025.json`), y los CSV de validación 2022–2024 y de 2025 (`*_prueba_2025`). |
| `reports/informes/validacion/` | Informes 01 a 04 y el consolidado `00_informe_consolidado_validacion.md`. |
| `reports/informes/documents/borrador/` | Capítulos 1 a 5, anexos A y B, referencias, `resumen_cambios_4ta_version.md` y `pendientes_autor.md`. |
| `reports/informes/documents/` | Anteproyecto 4ta versión (`.docx`). |
| `respaldos/` | Copias fechadas: previa a la regeneración, sellada, post-evaluación y variante de markdown editado. No se modifican. |

El flujo lo coordina el agente `orquestador-titulacion` (`.claude/agents/`), que delega y exige el informe de un validador antes de cada cambio de fase:

| Fase | Agente | Validador |
|---|---|---|
| Características, muestras, líneas base, X y Z | `ingenieria-caracteristicas` | `validador-metodologico` |
| Modelado y validación cronológica | `modelado-pronostico` | `validador-metodologico`, `validador-cifras` |
| Incertidumbre y excedencias | `incertidumbre-excedencias` | `validador-metodologico`, `validador-cifras` |
| Evaluación única en 2025 | `evaluacion-final-2025` | `validador-metodologico`, `validador-cifras` |
| Redacción del anteproyecto | `redactor-anteproyecto` | `validador-cifras`, `validador-academico` |

Los informes de los validadores se guardan en `reports/informes/validacion/`. Regla de oro: 2025 se evalúa una sola vez y solo después de congelar X y Z.

**Flujo real seguido el 12 y 13 de noviembre de 2026:** implementación de las secciones 17 a 28 con validación 2022–2024 → congelación de Z → validación metodológica 01 → cierre de bloqueos → sello de congelación → evaluación única de 2025 → validación metodológica 02 → redacción de los capítulos → validaciones de cifras (03) y académica (04) → correcciones → revalidaciones → documento Word. Detalle en `reports/informes/validacion/00_informe_consolidado_validacion.md`.

## 3. Estructura del repositorio: README frente a realidad

El README (actualizado el 2026-11-12) ya marca como inexistentes varias rutas previstas. Estas son las diferencias con el repositorio actual:

| El README indica | Estado actual |
|---|---|
| `notebooks/Project_CalidadAire.ipynb` como original sin cambios | **No existe.** Hay `Project_CalidadAire_v2.0.ipynb` y `legacy/Project_CalidadAire_v1.0.ipynb`. |
| `src/calidad_aire/` con código reutilizable | **No hay archivos Python** en esa ruta. Solo existen `src/__init__.py` y `src/project_calidad_aire.egg-info/`. El Informe 2 describe módulos vacíos que no aparecen en el repositorio. |
| `tests/` con pruebas | Solo `.gitkeep`, según el Informe 2. |
| `configs/`, `models/`, `references/`, `reports/tables/` | `models/` existe desde la Etapa 2 (10 modelos `.joblib`). Los demás no contienen archivos de trabajo, salvo lo que se indique en el README. También existen `scripts/` (3 scripts) y `reports/informes/validacion/`. |
| Solo menciona `Project_CalidadAire_final.ipynb` | El canónico es `Project_CalidadAire_final_v3.ipynb`. Los demás (`final.ipynb`, `final_v2`, `final_graficos`, `v2.0`) están sin documentar. Ver [pendientes_y_hallazgos.md](pendientes_y_hallazgos.md). |
| `.claude/agents/` | Existe, con doce agentes: los tres originales (adquisición, auditoría QA/QC, revisión del notebook) y nueve de la Etapa 2 (orquestador, ingeniería de características, modelado, incertidumbre, evaluación 2025, redactor y tres validadores). |
| `data/`, `reports/figures/`, `reports/auditoria/` | Existen con el contenido descrito. |

## 4. Versionado

El `.gitignore` excluye `data/raw/**`, `data/interim/**` y `data/processed/**`, salvo los `.gitkeep`. Esto significa:

- El CSV consolidado **no está en git**. Se regenera ejecutando el notebook desde el inicio.
- Los informes y tablas de `reports/` **sí están en git**.
- Los `.pkl` de `data/interim/cache/` dependen de la versión de pandas. El `requirements.txt` indica borrar esa carpeta si se cambia pandas.

## 5. Dependencias

`requirements.txt` agrupa las dependencias en tres bloques:

- **Etapa 1 (en uso):** pandas, numpy, requests, beautifulsoup4, rarfile, openpyxl, matplotlib.
- **Modelado (en uso desde la Etapa 2):** scikit-learn (`HistGradientBoostingRegressor`), lightgbm 4.7.0 y statsmodels 0.15.0. `mapie` figura en el archivo pero no se usa (el ACI se implementó directamente). `streamlit` no se usa: el prototipo no se desarrolló.
- **Entorno de notebooks:** jupyter, ipykernel, nbconvert.

Versiones exactas: `requirements.lock.txt` (sellado el 2026-11-12). Con ellas se ejecutó la evaluación: Python 3.14.3, pandas 3.1.1, numpy 2.5.4, scikit-learn 1.9.1, lightgbm 4.7.0 y statsmodels 0.15.0, en el kernel `calidad-aire-venv` (`.venv`). `requirements.txt` solo conserva rangos.

Requisito externo: **UnRAR** (WinRAR en Windows, paquete `unrar` en Linux o macOS), necesario para `rarfile`.
