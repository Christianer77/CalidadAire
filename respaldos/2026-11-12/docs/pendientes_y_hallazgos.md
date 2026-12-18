# Pendientes y hallazgos

Lista consolidada de pendientes del proyecto, tomada de los informes de revisión del 23-24 de octubre de 2026 y de una revisión de la documentación del repositorio. Los códigos `I-xx` y `N-xx` corresponden a los hallazgos de los informes; las notas `R-xx` son hallazgos nuevos de esta revisión.

## Prioridad alta

Bloquean el modelado o pueden hacer que un tribunal detecte una contradicción.

| ID | Pendiente | Dónde | Acción |
|---|---|---|---|
| N-1 | El horizonte estaba desfasado un día en `final.ipynb` (`HORIZONTES` = `1` y `2`). `final_v3` ya usa `2` y `3`. | Notebook, sección 17 | Resuelto en `final_v3`. Falta confirmar con el tutor que "día siguiente" es D+1 y verificar en `final_v3` que la sección 17 se volvió a ejecutar. El umbral X sigue en 15 % según el Informe 2 (peor caso 17,64 %). |
| N-2 | Las secciones narrativas del notebook dicen que el modelado está fuera de alcance, pero la sección 17 sí calcula algo. Las conclusiones no mencionan el resultado X y repiten el número "10.". | Notebook, secciones 1, 14 y Conclusiones | Actualizar la tabla de la sección 1 y agregar una conclusión con X y su regla de cálculo. |
| I-1 | El primer vacío del Estado del Arte sigue describiendo un "experimento pareado" con pronósticos disponibles con antelación. | Anteproyecto, Estado del Arte | Reescribir según la observación 1 de `Plan_respuesta_observaciones_anteproyecto.md`. |
| I-2 | Valencia et al. (2020) se cita pero no está en las Referencias. | Anteproyecto, bibliografía | Agregar la referencia en APA 7. |
| I-3 | Frase huérfana y párrafos duplicados en la Justificación. | Anteproyecto, Justificación | Integrar los párrafos o remitir al Estado del Arte. |
| I-4 | El horizonte de 72 h aparece en el Estado del Arte pero el proyecto solo usa 24 y 48 h. | Anteproyecto, Estado del Arte | Quitar las 72 h o justificar su mención. |
| I-7 / N-3 | Dos esquemas de validación distintos: tramos finales de 2021–2024 en el Marco Teórico y pliegues anuales 2022–2024 en el notebook. No hay conjunto de calibración para el método conforme. | Anteproyecto y notebook | Decidir un solo esquema y reflejarlo en ambos documentos. Propuesta del Informe 2: pliegues anuales para fijar X y calibrar el intervalo con residuos de 2022–2024, y 2025 solo para evaluar. |
| I-10 | El método conforme estándar supone intercambiabilidad y no es válido en series temporales sin ajuste. | Anteproyecto, Objetivo 4 | Nombrar una variante apropiada (ACI, EnbPI o calibración cronológica) y fijar el nivel nominal del 90 % en el objetivo. |

## Prioridad media

| ID | Pendiente | Acción |
|---|---|---|
| I-5 | Afirmaciones universales sobre la literatura sin tabla de respaldo. | Construir una tabla de antecedentes (estudio, variable objetivo, resolución, horizonte, momento de la meteorología). |
| I-6 | La hipótesis y el resto del documento difieren en las variables. La hipótesis dice "calendario de la REMMAQ", y el calendario no proviene de la REMMAQ. | Decidir si los contaminantes auxiliares (CO, NO2, O3, SO2) entran al modelo y corregir la hipótesis. |
| I-8 | La persistencia estacional no tiene rezago definido. | Definirla (por ejemplo, misma hora de la semana anterior) o eliminarla. |
| I-9 | Compromisos distintos sobre las probabilidades: "informará", "se examinará" y ningún indicador de calibración. La regla de paso de horario a diario no está definida. | Alinear el verbo, agregar el puntaje de Brier y definir la regla horaria-a-diaria. |
| N-4 | Las herramientas del cronograma no coinciden con el notebook: LightGBM, statsmodels, MAPIE y Streamlit no se usan todavía. | Describir en el anteproyecto el modelo realmente usado o cambiarlo. |
| N-5 | Las variables del modelo difieren entre el Objetivo 1 y la hipótesis. | Declarar qué entra al modelo y qué queda para análisis complementario. |
| N-6 | La prueba anti-fuga ya es la sección 17.3 de `final_v3`, pero `tests/` está vacío y `construir_muestras` sigue en el notebook. | Verificar la sección 17.3 al ejecutar. Llevar la prueba a `tests/unit/` y `construir_muestras` a `src/calidad_aire/features/`. |
| N-7 | La verificación de Open-Meteo solo existe en scripts temporales. | Guardar el script en `scripts/` y citar la fecha de consulta (24-oct-2026). |
| N-10 | En 2025, los días sobre 15 µg/m³ bajaron a 40,2 % en Belisario y 27,2 % en Centro. Es el valor más bajo de la serie en Centro. | Agregar una línea en las limitaciones. Afecta el F1 y la cobertura del intervalo en 2025. |

## Prioridad baja

| ID | Pendiente |
|---|---|
| I-11 | Base de comparación distinta para los episodios de fin de año: "un día cualquiera" frente a "el umbral". Unificar. |
| I-12 | Estructura y numeración del anteproyecto: el bosquejo no coincide con los capítulos, y "CAPITULO" y "CAPÍTULO" se alternan. |
| I-13 | Erratas y formato: barra invertida en la hipótesis, puntos dobles, párrafos partidos y estilos con nombres rotos. |
| N-8 | El anteproyecto menciona "imputados", pero el notebook no imputa. |
| N-9 | Agregar la razón sanitaria del umbral de 15 µg/m³ al anteproyecto. |

## Hallazgos nuevos de esta revisión

| ID | Hallazgo | Evidencia | Acción sugerida |
|---|---|---|---|
| R-1 | El README menciona rutas que no existen: `notebooks/Project_CalidadAire.ipynb`, `src/calidad_aire/`, `configs/`, `models/`, `references/` y `reports/tables/`. | Búsqueda de archivos en el repositorio. | Actualizar la sección "Estructura" del README con el estado real, o crear las carpetas con un `.gitkeep`. Ver [arquitectura_pipeline.md](arquitectura_pipeline.md), sección 3. |
| R-2 | Hay seis notebooks en el repositorio. El canónico es `Project_CalidadAire_final_v3.ipynb` (decidido el 6-nov-2026). | `final`, `final_v2`, `final_v3` (9.392 líneas), `final_graficos`, `v2.0` y `legacy/v1.0`. | Actualizar el README para que apunte a `final_v3`. Documentar `final` y `final_v2` como históricos o moverlos a `notebooks/legacy/`. |
| R-3 | El Informe 2 describe módulos vacíos en `src/calidad_aire/`, pero esa ruta no aparece en el repositorio. | Búsqueda de archivos en `src/`. | Confirmar el estado real y corregir el informe o crear los módulos. |
| R-4 | La corrección del título pedida en la observación 1 del plan de respuesta ya está aplicada. | El título de `final.ipynb` y de `final_v3` dice "24 Y 48 HORAS". | Marcar la observación como resuelta en el plan de respuesta. |
| R-5 | El Marco QA/QC de REMMAQ (`data/raw/ambiente_quito/Marco_QAQC_REMMAQ.pdf`) no se revisó en esta pasada. | No hay referencia en la documentación a los códigos de invalidación que aplica el notebook. | Cruzar los códigos de `_MOTIVO` con el marco oficial y documentarlos en el diccionario de datos. |

## Pendientes de la etapa 2

- Confirmar el horizonte (N-1) antes de construir el modelo.
- Decidir el esquema de validación y la variante del método conforme (I-7, I-10).
- Construir `src/calidad_aire/` y `tests/` con la lógica reutilizable (N-6, R-3).
- Usar solo rezagos, ventanas históricas y calendario, sin pronósticos meteorológicos (DM-01).
