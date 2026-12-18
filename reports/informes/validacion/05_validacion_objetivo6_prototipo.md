# Validación de cifras — 2026-12-02 (objetivo 6, prototipo de consulta)
**Alcance:** `reports/informes/documents/borrador/cambios_objetivo6_prototipo.md` (siete cambios) y su aplicación en `reports/informes/documents/Anteproyecto_Titulo_Maestria_UIDE (4ta version).docx`, comparado con `... (4ta version) - respaldo antes de objetivo 6.docx`. Revisión tras el cambio del autor: la conclusión 5.1 ahora dice «cumplido» (antes «cumplido parcialmente»).
**Veredicto:** APROBADO CON OBSERVACIONES

## Resumen
- Cifras revisadas: 14 (1.383, 1.460, 77, 365, 2×2, 96, 27, 24, 1×10⁻⁶, diferencia 0, 15/25 µg/m³, 0,5, 90 %, 15-01-2025). Coinciden: 14. Discrepantes: 0. Sin origen: 0.
- Afirmaciones factuales sobre la app y la demo: todas coinciden con el código.
- .docx: el texto difiere del respaldo en exactamente 7 puntos (6 párrafos modificados, 1 fila de tabla, 3 párrafos añadidos en 3.6; 1009 a 1012 párrafos), todos idénticos al markdown (incluida la nueva palabra «cumplido»). No hay otros cambios de texto.
- Limitación: no reejecuté la demo (necesita `data/`); verifiqué la diferencia 0,0 y las huellas con las salidas guardadas del cuaderno de comprobaciones.

## Hallazgos
### CRÍTICO
- Ninguno.

### ADVERTENCIA
- [C-01] Apartado 5.1, «Objetivo 6 … cumplido». El enunciado del objetivo (1.6) es «Desarrollar un prototipo de consulta de pronósticos»; el prototipo opera en modo de repetición y no emite pronósticos en tiempo real (el propio texto lo declara), y 5.2 recomienda «ampliar» hacia un pronóstico con datos recientes. Con «cumplido», la salvedad queda en la oración final, y la fase 8 pasa a «Completa, en modo de repetición». Es coherente con 3.1, pero el calificativo sin matiz puede leerse como más de lo evidenciado. Esperado: «cumplido» solo si se acepta que «consulta» no exige pronóstico en vivo; sugiero «cumplido, en modo de repetición» (decisión del autor). Encontrado: «cumplido».
- [C-02] Apartado 3.6, última oración: «La coherencia del prototipo con los archivos de auditoría fue revisada de forma independiente y resultó aprobada con observaciones.» Es lenguaje de proceso interno (validación entre agentes) y no cita un origen en el texto. Su único respaldo es `docs/autorizacion_prototipo_resultados_2025.md`, línea 9, un documento interno. Acción: eliminar la oración, o sustituirla por la descripción de las comprobaciones (cuaderno `Prototipo_Objetivo6_comprobaciones.ipynb`). También sobra en el mismo párrafo «no se modificó ninguna decisión del diseño», que es lenguaje de proceso.
- [C-03] Los borradores `borrador/cap1` a `cap5` quedan desfasados respecto del .docx en estos siete puntos (declarado en el markdown). CLAUDE.md los define como fuentes de trabajo; conviene sincronizarlos o marcarlos antes del ensamblado.

### SUGERENCIA
- [C-04] «Las 77 restantes se excluyen por no tener observado diario suficiente»: en el CSV, VALIDO=True tiene HORAS_Y entre 18 y 24 y VALIDO=False entre 0 y 24. El umbral (18 h) no se enuncia en el texto. Cierto, pero conviene citarlo si existe en DM.
- [C-05] La demo necesita `data/processed/...` (ignorado por git); el texto dice «a partir de la base consolidada», correcto. No hay cifra afectada.
- [C-06] Los componentes internos del .docx (`[Content_Types].xml`, `core.xml`, `document.xml`, estilos, rels, etc.) difieren en bytes del respaldo (el archivo fue reescrito; diferencias de 1 byte en varios XML). El texto es idéntico salvo los 7 puntos. No revisé el formato visual. Abrir el .docx y comprobar numeración, estilos y tabla 3.1.

## Tabla de cifras revisadas
| ID | Cifra | Ubicación | Origen (archivo, columna) | Esperado | Encontrado | Estado |
|---|---|---|---|---|---|---|
| N-01 | 1.383 combinaciones válidas | 3.6, 5.1 | `probabilidades_diarias_excedencia_prueba_2025.csv`, VALIDO | 1.383 True | 1.383 | OK |
| N-02 | 1.460 filas | 3.6 | mismo CSV, filas | 1.460 | 1.460 | OK |
| N-03 | 77 excluidas | 3.6 | VALIDO=False | 77 | 77 | OK |
| N-04 | 2 estaciones × 2 horizontes × 365 días | 3.6 | ESTACION, HORIZONTE, FECHA_OBJETIVO | 4×365 | 4×365 (válidos 349/347/343/344) | OK |
| N-05 | 96 predicciones del 15-01-2025 | 3.6, 5.1 | `predicciones_horarias_con_intervalos_prueba_2025.csv` (4×24 filas ese día); demo: assert 96 | 96 | 96 | OK |
| N-06 | 27 predictores | 3.6 | `demo_reproduccion_dia.py` (assert len(columnas)==27) | 27 | 27 | OK |
| N-07 | Tolerancia 1×10⁻⁶ | 3.6 | `demo_reproduccion_dia.py` TOLERANCIA | 1e-6 | 1×10⁻⁶ | OK |
| N-08 | Diferencia máxima nula | 3.6, 5.1 | cuaderno de comprobaciones, celda 5 | 0,0 | «nula» / «sin diferencia» | OK |
| N-09 | Huella SHA-256 sin cambio | 3.6 | cuaderno, celda 5 (10 archivos `models/*.joblib`) | antes == después | conservaron | OK |
| N-10 | 15 µg/m³ y 25 µg/m³ (solo descriptivo) | 3.6 | `app_repeticion.py` P_EXCEDE_15; P_EXCEDE_25 en `st.caption` | 15 alerta; 25 descriptivo | igual | OK |
| N-11 | Regla de alerta ≥ 0,5 | 3.6 | app (`ALERTA_MODELO_15`); cuaderno celda 3 (assert ==P≥0,5) | ≥ 0,5 | «mayor o igual que 0,5» | OK |
| N-12 | Intervalo del 90 % | 3.6, 5.1 | INF_ACI/SUP_ACI; app | 90 % | 90 % | OK |
| N-13 | D+1 y D+2 | 3.6 | HORIZONTE | D+1, D+2 | D+1, D+2 | OK |
| N-14 | 15 de enero de 2025 (modelos LightGBM operativos 2021–2024) | 3.6 | demo `--fecha 2025-01-15`; aviso de la app | 2025-01-15 | 15-01-2025 | OK |

Afirmaciones sobre la app (todas OK): lee solo `reports/auditoria/`, sin cargar modelos (assert del cuaderno, celda 2); muestra pronóstico del promedio diario, probabilidad >15, alerta, observado y pronóstico horario con intervalo; las seis fuentes listadas existen (cobertura, contraste, fiabilidad, excedencia, horaria, diaria); advertencia «PROTOTIPO EXPERIMENTAL … no debe usarse para decisiones de salud pública»; la demo carga modelos en solo lectura, no es pronóstico en vivo, el día debe existir en lo guardado. «Los valores se leen y no se recalculan»: coherente (la app solo lee CSV).

## Acciones requeridas
| ID | Acción | Responsable (agente) | Bloquea avance |
|---|---|---|---|
| C-01 | Decidir si 5.1 lleva matiz («cumplido, en modo de repetición») | autor / redactor-anteproyecto | No |
| C-02 | Quitar o reformular la oración de «revisada de forma independiente… aprobada con observaciones» y «ninguna decisión del diseño» | redactor-anteproyecto | No |
| C-03 | Sincronizar `borrador/` cap1–cap5 con el .docx | redactor-anteproyecto | No (sí antes del ensamblado final) |
| C-04 | Citar el umbral de horas del observado diario si consta en DM | redactor-anteproyecto | No |
| C-06 | Revisión visual del .docx (formato, tabla 3.1) | validador-academico | No |
