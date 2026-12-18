<!-- Anexo B. Va después del Anexo A. Reúne los datos técnicos de reproducibilidad que no se incluyen en el cuerpo del documento. -->

# Anexo B. Reproducibilidad

## B.1 Entorno de ejecución

El cuaderno de trabajo (`notebooks/Project_CalidadAire_final_v3.ipynb`) se ejecutó con Python 3.14.3, pandas 3.1.1, numpy 2.5.4, scikit-learn 1.9.1, LightGBM 4.7.0 y statsmodels 0.15.0. El análisis usa semillas fijas (42 como base y 43 a 47 para los remuestreos y las pruebas) y LightGBM se ejecuta en modo determinista. Las rutas se derivan de la raíz del proyecto. Las dependencias se registran en `requirements.txt` y `requirements.lock.txt`.

## B.2 Sello de congelación previo a la evaluación de 2025

Antes de la evaluación de 2025 se generó un sello de congelación (`reports/auditoria/sello_congelacion_pre_2025.json`) que registra la huella SHA-256 de los archivos que fijan la evaluación (Tabla B.1). El sello se generó el 12 de noviembre de 2026 a las 18:34:14, y el cuaderno sin salidas (145 celdas de código y texto) se selló a las 18:35:09.

**Tabla B.1**

*Huellas SHA-256 del sello de congelación previo a la evaluación de 2025*

| Archivo | SHA-256 |
|---|---|
| `umbral_mejora_persistencia.json` (X) | a624f813275b8b1f145ae3a17bfd68622cd3f454b8417d547a96a124da4bd638 |
| `umbral_mejora_climatologia.json` (Z) | 2fa761d0a843ca2f39f761af95c5b2002c70a2dd279af4dd909a96802a1b3578 |
| `configuracion_etapa2_congelada.json` | 491164294d08c1e3185e50d217055d576d781222303b9ba215b74ef17c111cca |
| `residuos_calibracion_pliegue_2024_para_evaluacion_posterior.csv` | 98b37a89cb5a80c953844247ad37e798512275a38fac1032742622b49ea9334b |
| `requirements.txt` | c942a61677e28af52c8b1d82ee246d5ced6d84fc4cdbdef77429bc1439059859 |
| `requirements.lock.txt` | 0cb55e0f5a290fcb4f2a41ba1a180e8e5047615495099cf648543d59283cda56 |
| Base consolidada (`calidad_aire_centro_belisario_2021_2025_horaria_validada.csv`) | 0faa74b9b41ae74998a7b4420bf79df564ca48c25949eaf727967b85f9adf1fd |
| Cuaderno sin salidas (`Project_CalidadAire_final_v3.ipynb`) | bc3a1dded078b4ef87bc40a3de98aebe764bf3d5b4fa0bdd5fbe8b6e62d3f964 |

*Nota.* Los archivos de umbrales, configuración y residuos están en `reports/auditoria/`. Elaboración propia.

La huella de la adenda que fija los criterios C1 y C2 de la Tabla 3.13 es 052e49add6a2fafc4836dd6af7c526a060f23552a019c02adcf13532ed001f83.

## B.3 Comprobación previa y ejecución de la evaluación

La evaluación se ejecutó el 12 de noviembre de 2026. La bitácora registra la verificación previa a las 19:01:42, la construcción de las muestras de 2025 a las 19:01:42 y el fin de la evaluación a las 19:01:57. Registra una lectura de 2025 y ninguna ejecución anterior.

Antes de leer 2025 se recalcularon las huellas SHA-256 de los siete archivos del sello distintos del cuaderno (los márgenes X y Z, la configuración congelada, los residuos de calibración de 2024, `requirements.txt`, `requirements.lock.txt` y la base consolidada), y las siete coincidieron con las de la Tabla B.1. Las celdas 0 a 139 del cuaderno resultaron idénticas a las de la copia sellada (huella `bc3a1dde…`). La copia sellada tiene 145 celdas y la comparación registrada abarca las celdas 0 a 139. Al empezar, el cuaderno tenía 174 celdas y su huella sin salidas era 22260a1bb5ab94e7dd5eace613ecb4413d9a00f7412451fd05b655a508613580, distinta de la sellada porque incluía el código de evaluación. El entorno coincidió con el de la sección B.1. La bitácora anotó «verificación previa superada; todavía no se lee ninguna fila de 2025», y el registro de la ejecución (`resultado_evaluacion_2025.json`) declara «evaluación única; no se reajustó nada después».

## B.4 Cadena de versiones del cuaderno

La cadena de versiones del cuaderno es: copia sellada (145 celdas; huella `bc3a1dde…`) y cuaderno al iniciar la evaluación (174 celdas; huella `22260a1b…`). Después de la evaluación de 2025 el cuaderno no se modificó: el archivo vigente es el ejecutado, tiene 174 celdas y su huella SHA-256 sin salidas es 22260a1bb5ab94e7dd5eace613ecb4413d9a00f7412451fd05b655a508613580, la misma que el cuaderno registra en su conclusión 22. El cuaderno se conserva tal como se ejecutó y puede reejecutarse de arriba abajo; la comprobación del sello de la sección 29 coincide.

Las secciones 1 a 28 del cuaderno quedaron selladas antes de evaluar 2025 y su texto se conserva literal; por eso algunas celdas se refieren a la evaluación de 2025 como «etapa posterior». La evaluación está en las secciones 29 a 34.

## B.5 Observación sobre un archivo de origen

La reejecución del cuaderno del 12 de noviembre de 2026 detectó que el archivo `CO.xlsx` presente en disco difiere del registrado en el inventario original (7.321.918 bytes frente a 9.359.019), aunque el archivo comprimido de origen tiene la misma huella. La huella de los datos de modelado (70.128 filas de 2021–2024) no cambió. Las fechas de descarga y la huella original del Excel de CO se conservan en la copia de respaldo del proyecto.

## B.6 Archivos de resultados y modelos

- Base consolidada: `data/processed/consolidated/calidad_aire_centro_belisario_2021_2025_horaria_validada.csv`.
- Cuaderno de trabajo: `notebooks/Project_CalidadAire_final_v3.ipynb`.
- Tablas y registros de resultados (CSV y JSON): `reports/auditoria/`. Incluyen la configuración congelada, los márgenes X y Z, el registro de la evaluación única (`resultado_evaluacion_2025.json`), la bitácora de lectura de 2025 (`bitacora_lectura_prueba_2025.json`) y las tablas de validación y de 2025 citadas en el capítulo 4.
- Cálculos derivados que sustentan cifras del texto: `pm25_promedio_diario_maximo_y_percentil98_derivado.csv` (máximo diario y percentil 98 anual de PM2.5 frente a 50 µg/m³, apartado 3.2) y `f1_alerta_climatologica_15ugm3_derivado.csv` (F1 de la alerta climatológica, apartado 4.2).
- Figuras: `reports/figures/`. Cada figura del documento se identifica por su rótulo.
- Modelos entrenados con 2021–2024 (diez modelos): carpeta `models/`.
