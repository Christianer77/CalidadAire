# Documentación del proyecto

Índice de la documentación de `ProjectCalidadAire`. La visión general y cómo reproducir la etapa 1 están en el [README principal](../README.md).

| Documento | Contenido |
|---|---|
| [ruta_aprendizaje.md](ruta_aprendizaje.md) | Ruta de aprendizaje: 11 módulos (~22 h) con temas, conceptos, tiempos y archivos a revisar. |
| [plan_accion_calidad_aire.md](plan_accion_calidad_aire.md) | Plan de acción de la etapa 1: alcance, problemas corregidos, 14 fases y criterios de aceptación. |
| [arquitectura_pipeline.md](arquitectura_pipeline.md) | Flujo de datos de la etapa 1, estructura real del repositorio y dependencias. |
| [diccionario_datos.md](diccionario_datos.md) | Significado de cada columna del CSV consolidado. |
| [glosario_conceptos.md](glosario_conceptos.md) | Base de conocimientos: conceptos y términos del proyecto, con ejemplos. |
| [decisiones_metodologicas.md](decisiones_metodologicas.md) | Decisiones de diseño, su motivo y su fuente. |
| [pendientes_y_hallazgos.md](pendientes_y_hallazgos.md) | Pendientes priorizados para la etapa 2 y para el anteproyecto. |
| [justificacion_exclusion_pronosticos_externos.md](justificacion_exclusion_pronosticos_externos.md) | Texto para el anteproyecto sobre por qué no se usan pronósticos de Open-Meteo. |

La Etapa 2 (modelado y evaluación única de 2025, secciones 17 a 36 del notebook) está completa desde el 2026-11-12 y se coordinó con los agentes de `.claude/agents/`: el flujo por fases, las puertas de control y los artefactos nuevos (`models/`, `scripts/`, `reports/informes/validacion/`, `reports/informes/documents/borrador/`) están en [arquitectura_pipeline.md](arquitectura_pipeline.md), sección 2b. Los informes de los validadores están en `reports/informes/validacion/`; el resumen de todos es `00_informe_consolidado_validacion.md`. El notebook está congelado: no se reejecuta ni se edita sin una decisión explícita del autor.

Los informes de revisión del anteproyecto están en [reports/informes/](../reports/informes/):

- Informe 1: consistencia interna del anteproyecto.
- Informe 2: coherencia entre el anteproyecto y el notebook.
