# Pronóstico probabilístico de PM2.5 en Quito — Calidad del aire

Proyecto de ciencia de datos para pronosticar PM2.5 a 24, 48 y 72 horas en las estaciones **Belisario** y **Centro** de la
Red Metropolitana de Monitoreo Atmosférico de Quito (REMMAQ).

**Integrantes:** Kevin Ambuludi, Rodrigo Soria, Christian Ruiz.

## Estado

| Etapa | Estado | Notebook |
|---|---|---|
| 1. Adquisición, consolidación y QA/QC (2021–2025) | Completa | `notebooks/Project_CalidadAire_final.ipynb` |
| 2. Modelado (24/48/72 h) | Pendiente | — |

El notebook original se conserva sin cambios en `notebooks/Project_CalidadAire.ipynb` y como respaldo en `notebooks/legacy/`.
El plan de acción que guía la etapa 1 está en `docs/plan_accion_calidad_aire.md`.

## Estructura

```text
ProjectCalidadAire/
├── .claude/agents/          # Agentes de apoyo (adquisición, auditoría QA/QC, revisión del notebook)
├── configs/                 # Configuración (reservado)
├── data/
│   ├── raw/ambiente_quito/  # 14 RAR + Marco_QAQC_REMMAQ.pdf tal como se descargan (no editar)
│   ├── interim/extraidos/   # Un Excel por variable, en su propia carpeta
│   ├── interim/cache/       # Copias rápidas de los Excel (se regeneran solas)
│   └── processed/consolidated/  # Base horaria validada
├── docs/                    # Plan de acción y documentación
├── models/                  # Modelos entrenados (etapa 2)
├── notebooks/               # Notebooks del proyecto
├── references/              # Material de referencia
├── reports/
│   ├── auditoria/           # Inventarios, cobertura, duplicados, QA/QC, disponibilidad, metadatos
│   ├── figures/
│   └── tables/
├── src/calidad_aire/        # Código reutilizable (etapa 2)
├── tests/                   # Pruebas unitarias y de integración
└── requirements.txt
```

## Cómo reproducir

1. Instalar Python 3.11 o superior y la herramienta **UnRAR** (WinRAR en Windows, `unrar` en Linux/macOS).
2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecutar el notebook completo:
   ```bash
   cd notebooks
   jupyter nbconvert --to notebook --execute --inplace Project_CalidadAire_final.ipynb
   ```
   La primera ejecución descarga ~130 MB del portal y lee los Excel (unos 5 minutos). Las siguientes reutilizan los
   archivos validados por hash.

## Productos

- `data/processed/consolidated/calidad_aire_centro_belisario_2021_2025_horaria_validada.csv`:
  87.648 filas (2 estaciones × 43.824 horas), clave única `ESTACION–HORA`, columna `PARTICION`
  (ENTRENAMIENTO 2021–2024 / PRUEBA 2025). Por cada variable: `VAR_RAW`, `VAR`, `VAR_VALIDO`, `VAR_MOTIVO`.
- `reports/figures/dias_superan_15ugm3_estacion_anio.png` y `reports/auditoria/dias_superan_15ugm3_estacion_*.csv`:
  proporción de días con PM2.5 > 15 µg/m³ (guía OMS 2021, promedio de 24 h) por estación y año, con sensibilidad al
  criterio de día válido (sección 16 del notebook; supuesto propio de ≥ 18 h válidas).
- `reports/auditoria/`: inventario de fuentes con SHA-256, matriz de cobertura variable–estación–año, catálogo de
  estaciones, excepciones temporales, duplicados y conflictos, umbrales y resumen QA/QC, disponibilidad, diccionario
  de datos y `metadatos_ejecucion.json`.

## Fuente

Secretaría de Ambiente del DMQ — <https://datosambiente.quito.gob.ec/>. Las reglas de validación siguen el documento
`Marco_QAQC_REMMAQ.pdf` publicado en el mismo portal.
