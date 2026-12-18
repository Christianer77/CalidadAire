# Pendientes y hallazgos

Lista consolidada de pendientes del proyecto, tomada de los informes de revisión del 23-24 de octubre de 2026 y de una revisión de la documentación del repositorio. Los códigos `I-xx` y `N-xx` corresponden a los hallazgos de los informes; las notas `R-xx` son hallazgos nuevos de esta revisión.

> **Actualización 2026-11-12.** Se añadió el estado de los ítems que la 3ra versión del anteproyecto ya corrigió (I-1, I-4, I-8, R-4), según `reports/informes/plans/Correcciones_por_actividad_plan_3ra_version.md`, sección 1b, y de N-2 (en corrección). No se eliminó ningún ítem. La verificación contra el documento final se hará en la validación académica.

> **Actualización 2026-11-13.** Se registra el estado tras la Etapa 2 (evaluación única de 2025 ejecutada el 2026-11-12) y las validaciones 01 a 04 (`reports/informes/validacion/00_informe_consolidado_validacion.md`). Resueltos o atendidos: N-2, I-7 / N-3, I-10, N-10, I-2, I-6, I-12, N-4 y N-5 (los de anteproyecto, según la validación académica y el resumen de cambios sobre los borradores; el `.docx` de la 4ta versión no se revisó de forma visual). Vigentes: ver la sección «Pendientes vigentes (2026-11-13)» al final. No se eliminó ningún ítem.

## Prioridad alta

Bloquean el modelado o pueden hacer que un tribunal detecte una contradicción.

| ID | Pendiente | Dónde | Acción |
|---|---|---|---|
| N-1 | El horizonte estaba desfasado un día en `final.ipynb` (`HORIZONTES` = `1` y `2`). `final_v3` ya usa `2` y `3`. | Notebook, sección 17 | Resuelto en `final_v3`. Falta confirmar con el tutor que "día siguiente" es D+1 y verificar en `final_v3` que la sección 17 se volvió a ejecutar. El umbral X sigue en 15 % según el Informe 2 (peor caso 17,64 %). |
| N-2 | Las secciones narrativas del notebook dicen que el modelado está fuera de alcance, pero la sección 17 sí calcula algo. Las conclusiones no mencionan el resultado X y repiten el número "10.". | Notebook, secciones 1, 14 y Conclusiones | Actualizar la tabla de la sección 1 y agregar una conclusión con X y su regla de cálculo. **Estado 2026-11-12: en corrección.** Se añaden las secciones de modelado de la Etapa 2 después de la 17; la actualización de las secciones 1, 14 y de las conclusiones sigue pendiente (actividad A5 del plan de la 3ra versión). **Estado 2026-11-13: resuelto en lo sustantivo.** La sección 36 (conclusiones, generada con variables) incluye X, Z y los resultados de 2025. Las secciones narrativas 1 a 28 conservan textos como «Etapa 1» y «etapa posterior» para la evaluación de 2025, porque el cuaderno quedó congelado y se restauró el de la evaluación (informe consolidado, 7(e)). |
| I-1 | El primer vacío del Estado del Arte sigue describiendo un "experimento pareado" con pronósticos disponibles con antelación. | Anteproyecto, Estado del Arte | Reescribir según la observación 1 de `Plan_respuesta_observaciones_anteproyecto.md`. **Estado 2026-11-12: resuelto en la 3ra versión** (según Correcciones, sección 1b: la Definición y la Justificación ya hablan de variables observadas hasta la emisión y Open-Meteo está retirado). Resta matizar los absolutos del Vacío 1 (actividad D4b). |
| I-2 | Valencia et al. (2020) se cita pero no está en las Referencias. | Anteproyecto, bibliografía | Agregar la referencia en APA 7. **Estado 2026-11-13: resuelto** en la 4ta versión (observación 3 del tutor; la lista tiene 21 entradas, todas citadas). |
| I-3 | Frase huérfana y párrafos duplicados en la Justificación. | Anteproyecto, Justificación | Integrar los párrafos o remitir al Estado del Arte. |
| I-4 | El horizonte de 72 h aparece en el Estado del Arte pero el proyecto solo usa 24 y 48 h. | Anteproyecto, Estado del Arte | Quitar las 72 h o justificar su mención. **Estado 2026-11-12: resuelto en la 3ra versión** (se quitó "setenta y dos"). Queda corregir la coma sin conjunción en el Vacío 4: "veinticuatro y cuarenta y ocho horas" (actividad D4a). |
| I-7 / N-3 | Dos esquemas de validación distintos: tramos finales de 2021–2024 en el Marco Teórico y pliegues anuales 2022–2024 en el notebook. No hay conjunto de calibración para el método conforme. | Anteproyecto y notebook | Decidir un solo esquema y reflejarlo en ambos documentos. Propuesta del Informe 2: pliegues anuales para fijar X y calibrar el intervalo con residuos de 2022–2024, y 2025 solo para evaluar. **Estado 2026-11-13: resuelto.** Ventana expansiva por años (2022, 2023, 2024) con hueco de 48 h; intervalos calibrados con el pliegue anterior; 2025 solo para evaluar. Ver DM-05 en [decisiones_metodologicas.md](decisiones_metodologicas.md) y la 4ta versión del anteproyecto (3.4). |
| I-10 | El método conforme estándar supone intercambiabilidad y no es válido en series temporales sin ajuste. | Anteproyecto, Objetivo 4 | Nombrar una variante apropiada (ACI, EnbPI o calibración cronológica) y fijar el nivel nominal del 90 % en el objetivo. **Estado 2026-11-13: resuelto.** ACI (Gibbs y Candès, 2021) implementado directamente, nivel nominal 90 % (DM-16). |

## Prioridad media

| ID | Pendiente | Acción |
|---|---|---|
| I-5 | Afirmaciones universales sobre la literatura sin tabla de respaldo. | Construir una tabla de antecedentes (estudio, variable objetivo, resolución, horizonte, momento de la meteorología). |
| I-6 | La hipótesis y el resto del documento difieren en las variables. La hipótesis dice "calendario de la REMMAQ", y el calendario no proviene de la REMMAQ. | Decidir si los contaminantes auxiliares (CO, NO2, O3, SO2) entran al modelo y corregir la hipótesis. **Estado 2026-11-13: resuelto.** El modelo usa PM2.5, meteorología observada hasta la emisión y calendario (27 predictores); los contaminantes auxiliares permanecen en la base y no entran (resumen de cambios, sección 3). |
| I-8 | La persistencia estacional no tiene rezago definido. | Definirla (por ejemplo, misma hora de la semana anterior) o eliminarla. **Estado 2026-11-12: superado en la 3ra versión**: el objetivo 3 ya no menciona la persistencia estacional y no debe reintroducirse. |
| I-9 | Compromisos distintos sobre las probabilidades: "informará", "se examinará" y ningún indicador de calibración. La regla de paso de horario a diario no está definida. | Alinear el verbo, agregar el puntaje de Brier y definir la regla horaria-a-diaria. |
| N-4 | Las herramientas del cronograma no coinciden con el notebook: LightGBM, statsmodels, MAPIE y Streamlit no se usan todavía. | Describir en el anteproyecto el modelo realmente usado o cambiarlo. **Estado 2026-11-13: resuelto en el anteproyecto.** LightGBM y statsmodels se usan; MAPIE no (ACI implementado directamente); Streamlit se usa en el prototipo de consulta, desarrollado el 2026-12-02 en modo de repetición. |
| N-5 | Las variables del modelo difieren entre el Objetivo 1 y la hipótesis. | Declarar qué entra al modelo y qué queda para análisis complementario. **Estado 2026-11-13: resuelto** (ver I-6). |
| N-6 | La prueba anti-fuga ya es la sección 17.3 de `final_v3`, pero `tests/` está vacío y `construir_muestras` sigue en el notebook. | Verificar la sección 17.3 al ejecutar. Llevar la prueba a `tests/unit/` y `construir_muestras` a `src/calidad_aire/features/`. **Estado 2026-11-13: vigente.** La prueba de no fuga se ejecutó y fue validada (70 casos, 0 fugas), pero el código sigue en el notebook, que está congelado; `src/` y `tests/` siguen sin contenido. |
| N-7 | La verificación de Open-Meteo solo existe en scripts temporales. | Guardar el script en `scripts/` y citar la fecha de consulta (24-oct-2026). |
| N-10 | En 2025, los días sobre 15 µg/m³ bajaron a 40,2 % en Belisario y 27,2 % en Centro. Es el valor más bajo de la serie en Centro. | Agregar una línea en las limitaciones. Afecta el F1 y la cobertura del intervalo en 2025. **Estado 2026-11-13: resuelto.** Declarado en 4.2 «Validación frente a prueba y frecuencia de excedencia de 2025» y en las limitaciones, sin atribuir causa. |

## Prioridad baja

| ID | Pendiente |
|---|---|
| I-11 | Base de comparación distinta para los episodios de fin de año: "un día cualquiera" frente a "el umbral". Unificar. |
| I-12 | Estructura y numeración del anteproyecto: el bosquejo no coincide con los capítulos, y "CAPITULO" y "CAPÍTULO" se alternan. **Estado 2026-11-13: resuelto** (observación 5 del tutor; validación académica). |
| I-13 | Erratas y formato: barra invertida en la hipótesis, puntos dobles, párrafos partidos y estilos con nombres rotos. |
| N-8 | El anteproyecto menciona "imputados", pero el notebook no imputa. |
| N-9 | Agregar la razón sanitaria del umbral de 15 µg/m³ al anteproyecto. |

## Hallazgos nuevos de esta revisión

| ID | Hallazgo | Evidencia | Acción sugerida |
|---|---|---|---|
| R-1 | El README menciona rutas que no existen: `notebooks/Project_CalidadAire.ipynb`, `src/calidad_aire/`, `configs/`, `models/`, `references/` y `reports/tables/`. | Búsqueda de archivos en el repositorio. | Actualizar la sección "Estructura" del README con el estado real, o crear las carpetas con un `.gitkeep`. Ver [arquitectura_pipeline.md](arquitectura_pipeline.md), sección 3. **Estado 2026-11-12: README actualizado** (rutas inexistentes marcadas como tales, canónico `final_v3`, horizontes 24 y 48 h). |
| R-2 | Hay seis notebooks en el repositorio. El canónico es `Project_CalidadAire_final_v3.ipynb` (decidido el 6-nov-2026). | `final`, `final_v2`, `final_v3` (9.392 líneas), `final_graficos`, `v2.0` y `legacy/v1.0`. | Actualizar el README para que apunte a `final_v3`. Documentar `final` y `final_v2` como históricos o moverlos a `notebooks/legacy/`. |
| R-3 | El Informe 2 describe módulos vacíos en `src/calidad_aire/`, pero esa ruta no aparece en el repositorio. | Búsqueda de archivos en `src/`. | Confirmar el estado real y corregir el informe o crear los módulos. |
| R-4 | La corrección del título pedida en la observación 1 del plan de respuesta ya está aplicada. | El título de `final.ipynb` y de `final_v3` dice "24 Y 48 HORAS". | Marcar la observación como resuelta en el plan de respuesta. **Estado 2026-11-12: resuelto.** Pendiente solo el marcado formal en el plan de respuesta. |
| R-5 | El Marco QA/QC de REMMAQ (`data/raw/ambiente_quito/Marco_QAQC_REMMAQ.pdf`) no se revisó en esta pasada. | No hay referencia en la documentación a los códigos de invalidación que aplica el notebook. | Cruzar los códigos de `_MOTIVO` con el marco oficial y documentarlos en el diccionario de datos. |

## Pendientes de la etapa 2

Estado al 2026-11-13: la Etapa 2 está completa (ver abajo). Se conserva la lista original:

- Confirmar el horizonte (N-1) antes de construir el modelo. **Aplicado D+1/D+2; confirmación con el tutor no consta (vigente).**
- Decidir el esquema de validación y la variante del método conforme (I-7, I-10). **Resuelto.**
- Construir `src/calidad_aire/` y `tests/` con la lógica reutilizable (N-6, R-3). **Vigente.**
- Usar solo rezagos, ventanas históricas y calendario, sin pronósticos meteorológicos (DM-01). **Cumplido** (27 predictores; observaciones hasta la emisión).

## Pendientes vigentes (2026-11-13)

Fuente: `reports/informes/validacion/00_informe_consolidado_validacion.md` y `reports/informes/documents/borrador/pendientes_autor.md`.

| Pendiente | Detalle | Responsable |
|---|---|---|
| Prototipo (objetivo específico 6) | Desarrollado el 2026-12-02 en modo de repetición (sin pronóstico en vivo). Se declara «cumplido» en 1.2, 1.3, 3.1, 3.6, 5.1 y 5.2. | Autores |
| Erratas de la sección 36 del cuaderno | Punto 13: «90,5 %» (correcto: 90,4 %); punto 10 sin rotular 2021–2025; «1 hallazgos»; signo «-0,59». No se corrigen para no reejecutar la evaluación de 2025 (C-02, C-03, C-04, C-13). | Autores (decisión) |
| N-1: confirmar el horizonte con el tutor | Aplicado en el código y en el anteproyecto (D+1: 24 a 47 h; D+2: 48 a 71 h). La confirmación del tutor no consta en los archivos. | Autores y tutor |
| N-6: `src/` y `tests/` | Siguen vacíos; el código está en el cuaderno congelado. | Autores |
| `CO.xlsx` regrabado | `data/interim/extraidos/CO/CO.xlsx` se regrabó con Excel (mismo contenido; no se reemplazó). El hash original solo está en `respaldos/2026-11-12/`. No sobrescribir ese respaldo (M-07). | Autores |
| Lectura de textos completos | Mora González (2023), Galárraga Salinas (2026), Parra (2025), Casallas et al. (2022), Franceschi et al. (2018), Buestán Andrade et al. (2025) y otros ítems de `pendientes_autor.md` (1 a 14). | Autores |
| Decisiones con el tutor y formato del `.docx` | Numeración 1.4 a 1.6, separador de miles, rótulos automáticos de Word, páginas horizontales, ventana de cinco años (`pendientes_autor.md`, 20 a 23). El aspecto visual del `.docx` no se verificó. | Autores y tutor |
| Reproducibilidad del cuaderno | Registrar la huella del cuaderno final (Anexo B.4) y confirmar que el cuaderno restaurado es idéntico al ejecutado (`22260a1b…`). Archivar la evidencia de la depuración con 2023 en `respaldos/` (H-06). | Autores |
| Ensamblado final | Eliminar los comentarios HTML y los apéndices de trazabilidad de los borradores. | Autores |
