# Cambios del objetivo 6 en el anteproyecto (4ta versión)

Fecha: 2026-12-02. Alcance: solo los puntos del anteproyecto que mencionan el objetivo 6 (prototipo de consulta). Respaldo previo del .docx: `Anteproyecto_Titulo_Maestria_UIDE (4ta version) - respaldo antes de objetivo 6.docx`.

Trazabilidad de cifras:
- 1.383 días válidos y 1.460 filas (2 estaciones × 2 horizontes × 365 días): `reports/auditoria/probabilidades_diarias_excedencia_prueba_2025.csv`, columna `VALIDO`; 77 = 1.460 − 1.383.
- 96 predicciones del 15-01-2025, diferencia máxima 0 y tolerancia 1×10⁻⁶: `prototipo/demo_reproduccion_dia.py` frente a `reports/auditoria/predicciones_horarias_con_intervalos_prueba_2025.csv`; comprobación en `notebooks/Prototipo_Objetivo6_comprobaciones.ipynb`.
- 27 predictores y regla de alerta con probabilidad ≥ 0,5: configuración congelada, sin cambios.
- Autorización de uso de los resultados ya guardados de 2025: `docs/autorizacion_prototipo_resultados_2025.md`.

## 1. Apartado 1.2 (viabilidad técnica), final del párrafo de herramientas
Antes: «Para el prototipo de consulta se contempló Streamlit; el prototipo no se desarrolló (apartado 3.6).»

Ahora: «Para el prototipo de consulta se empleó Streamlit, que lee los resultados ya guardados sin reentrenar ningún modelo (apartado 3.6).»

## 2. Apartado 1.3 (alcance), párrafo de intervalos y excedencias, última oración
Antes: «El objetivo 6 prevé un prototipo de consulta, sin pretensión de operación permanente; este prototipo no se desarrolló (apartado 3.6).»

Ahora: «El objetivo 6 prevé un prototipo de consulta, sin pretensión de operación permanente; el prototipo se construyó en modo de repetición, es decir, muestra resultados de 2025 ya calculados y no emite pronósticos en tiempo real (apartado 3.6).»

## 3. Apartado 3.1, última oración del párrafo que presenta la Tabla 3.1
Ahora: «Las fases 1 a 7 están completas, incluida la evaluación única de 2025, y la fase 8 (prototipo) se completó en modo de repetición, sin pronóstico en tiempo real.»

## 4. Tabla 3.1, fila de la fase 8
| Fase | Contenido | Estado |
|---|---|---|
| 8. Prototipo de consulta | Aplicación de consulta en modo de repetición de los resultados de 2025 ya guardados y demostración de reproducción de un día con los modelos guardados | Completa, en modo de repetición |

## 5. Apartado 3.6, «Prototipo de consulta» (reemplaza el párrafo anterior y añade tres)

El objetivo específico 6 prevé un prototipo de consulta que muestre, para cada estación, el pronóstico puntual, el intervalo del 90 % y la probabilidad de excedencia, con indicación de su alcance experimental. Se construyó una aplicación de consulta con Streamlit que opera en modo de repetición: solo lee los archivos de la evaluación única de 2025 ya guardados en la auditoría (predicciones horarias con intervalos, probabilidades diarias de excedencia, cobertura y amplitud de los intervalos, contraste de hipótesis, curva de fiabilidad y métricas de excedencia), no carga modelos y no emite pronósticos en tiempo real.

La persona usuaria elige la estación, el horizonte (D+1 o D+2) y un día de 2025, y la aplicación muestra el pronóstico del promedio diario, la probabilidad de superar 15 µg/m³, la decisión de alerta con la regla de probabilidad mayor o igual que 0,5, el valor observado de ese día y el pronóstico horario con su intervalo del 90 %. La probabilidad de superar 25 µg/m³ se presenta solo como dato descriptivo. Una advertencia visible indica que se trata de un prototipo experimental, que repite resultados ya guardados y que no debe usarse para decisiones de salud pública. Las opciones de consulta cubren las 1.383 combinaciones válidas de estación, horizonte y día de las 1.460 que contiene el archivo de probabilidades diarias (dos estaciones, dos horizontes y 365 días); las 77 restantes se excluyen por no tener observado diario suficiente. Los valores se leen de los archivos de auditoría y no se recalculan.

Una demostración complementaria reproduce un día ya guardado. Para el 15 de enero de 2025, carga en modo de solo lectura los modelos LightGBM operativos entrenados con 2021–2024, reconstruye los 27 predictores de las 24 horas de cada estación a partir de la base consolidada y compara las predicciones obtenidas con las guardadas. Las 96 predicciones (dos horizontes, dos estaciones y 24 horas) coinciden con las guardadas, con una diferencia máxima nula frente a una tolerancia de 1×10⁻⁶, y los archivos de los modelos conservaron su huella SHA-256 antes y después de la prueba.

El prototipo no es un sistema operativo ni un pronóstico en vivo: el día consultado debe existir entre las predicciones de 2025 ya guardadas y no se incorporan observaciones nuevas. Su uso de los resultados de 2025 se limitó a mostrarlos y a reproducir un día guardado; no se reentrenó, ajustó ni evaluó de nuevo ningún modelo, y no se recalcularon métricas.

## 6. Apartado 5.1, conclusión del objetivo 6
Antes: «**Objetivo 6, desarrollar un prototipo de consulta: no cumplido.** El prototipo no se desarrolló y no se afirma ninguna funcionalidad.»

Ahora: «**Objetivo 6, desarrollar un prototipo de consulta: cumplido.** Se construyó una aplicación de consulta con alcance experimental que muestra, para cada estación y horizonte, el pronóstico, el intervalo del 90 % y la probabilidad de excedencia de los días de 2025 ya evaluados (1.383 combinaciones válidas), y una demostración que reproduce sin diferencia las 96 predicciones del 15 de enero de 2025. Opera en modo de repetición y no emite pronósticos en tiempo real.»

## 7. Apartado 5.2, recomendación asociada
Antes: «Desarrollar el prototipo de consulta (objetivo 6), con indicación de su alcance experimental.»

Ahora: «Ampliar el prototipo de consulta (objetivo 6), hoy en modo de repetición, hacia un pronóstico con datos recientes, con indicación de su alcance experimental.»

## Sin cambios (a propósito)
- Enunciado del objetivo específico 6 en 1.6 («Desarrollar un prototipo de consulta de pronósticos»): es el objetivo declarado, no su estado.
- Párrafo del plan de doce semanas (1.2), que ya menciona una semana para el prototipo.
- Objetivo general: sigue «cumplido parcialmente», por las mismas limitaciones declaradas.
- Los borradores de `borrador/` (cap1 a cap5) no se modificaron: quedan desfasados respecto del .docx en estos siete puntos.
