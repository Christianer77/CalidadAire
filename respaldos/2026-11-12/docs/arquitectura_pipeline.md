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
    J --> K["Etapa 2: modelado (pendiente)"]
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
| 18 | Exportación. |
| 19 | Conclusiones. |

La celda 3.1 concentra los parámetros. Según el README y el plan, incluyen las estaciones Belisario y Centro, el periodo 2021–2025, la frecuencia horaria, la zona horaria `America/Guayaquil` (UTC−5, sin horario de verano) y el año de prueba 2025.

> **Nota:** la lista de secciones se tomó de los encabezados de `final_v3`. Su contenido no se revisó celda por celda en esta pasada.

## 3. Estructura del repositorio: README frente a realidad

El README describe una estructura objetivo. Estas son las diferencias con el repositorio actual:

| El README indica | Estado actual |
|---|---|
| `notebooks/Project_CalidadAire.ipynb` como original sin cambios | **No existe.** Hay `Project_CalidadAire_v2.0.ipynb` y `legacy/Project_CalidadAire_v1.0.ipynb`. |
| `src/calidad_aire/` con código reutilizable | **No hay archivos Python** en esa ruta. Solo existen `src/__init__.py` y `src/project_calidad_aire.egg-info/`. El Informe 2 describe módulos vacíos que no aparecen en el repositorio. |
| `tests/` con pruebas | Solo `.gitkeep`, según el Informe 2. |
| `configs/`, `models/`, `references/`, `reports/tables/` | No se encontraron archivos. |
| Solo menciona `Project_CalidadAire_final.ipynb` | El canónico es `Project_CalidadAire_final_v3.ipynb`. Los demás (`final.ipynb`, `final_v2`, `final_graficos`, `v2.0`) están sin documentar. Ver [pendientes_y_hallazgos.md](pendientes_y_hallazgos.md). |
| `.claude/agents/` | Existe, con tres agentes: adquisición, auditoría QA/QC y revisión del notebook. |
| `data/`, `reports/figures/`, `reports/auditoria/` | Existen con el contenido descrito. |

## 4. Versionado

El `.gitignore` excluye `data/raw/**`, `data/interim/**` y `data/processed/**`, salvo los `.gitkeep`. Esto significa:

- El CSV consolidado **no está en git**. Se regenera ejecutando el notebook desde el inicio.
- Los informes y tablas de `reports/` **sí están en git**.
- Los `.pkl` de `data/interim/cache/` dependen de la versión de pandas. El `requirements.txt` indica borrar esa carpeta si se cambia pandas.

## 5. Dependencias

`requirements.txt` agrupa las dependencias en tres bloques:

- **Etapa 1 (en uso):** pandas, numpy, requests, beautifulsoup4, rarfile, openpyxl, matplotlib.
- **Modelado (aún no usado en el notebook):** scikit-learn (en uso, con `HistGradientBoostingRegressor`), lightgbm, statsmodels, mapie y streamlit. El Informe 2 indica que lightgbm, statsmodels, mapie y streamlit no aparecen en el notebook.
- **Entorno de notebooks:** jupyter, ipykernel, nbconvert.

Versiones con las que se validó el notebook: Python 3.14.3, pandas 3.0.6, numpy 2.5.4.

Requisito externo: **UnRAR** (WinRAR en Windows, paquete `unrar` en Linux o macOS), necesario para `rarfile`.
