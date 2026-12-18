# Justificación de la exclusión de pronósticos meteorológicos externos

Texto para el anteproyecto. Delimitación temporal: 1 de enero de 2021 al 31 de diciembre de 2025.

## 1. Texto para el documento

### 1.1 Decisión metodológica

El estudio no empleará pronósticos meteorológicos de Open-Meteo ni de otros proveedores externos (GFS, ECMWF IFS, ICON, entre otros) como variables predictoras. Las covariables meteorológicas provendrán de observaciones registradas en las estaciones de monitoreo de Quito durante el período 2021–2025. Esta decisión responde a cuatro razones.

### 1.2 Razones

**a) Requisito de un escenario operativo sin fuga de información.**
Un pronóstico de calidad del aire a 24 y 48 horas solo es operativamente válido si cada covariable meteorológica es la que estaba disponible en el momento de emitirlo, es decir, un pronóstico emitido 24 o 48 horas antes del instante a predecir. Usar valores observados o reanalizados del instante objetivo como si fueran pronósticos introduce fuga de información (*data leakage*) y sobreestima el desempeño. Los reanálisis (p. ej., ERA5) tampoco son pronósticos, y por eso se descartan como sustituto.

**b) El archivo de pronósticos con antelación fija no cubre homogéneamente el período de estudio.**
Se consultó la *Previous Runs API* de Open-Meteo (24 de octubre de 2026, coordenadas -0,18; -78,47). Esta API conserva el valor previsto 24 h y 48 h antes de la hora válida (`previous_day1`, `previous_day2`). Para el período 2021–2025 se encontró lo siguiente:

| Aspecto | Resultado verificado |
|---|---|
| Temperatura a 2 m (GFS) | Disponible desde el 23-mar-2021. Cobertura del 78 % en 2021 y 95–100 % en 2022–2025. El 1-ene-2021 queda sin cubrir. |
| Viento, dirección, precipitación, humedad relativa, presión, nubosidad y radiación (GFS) | Cobertura del 0 % en 2021, 2022 y 2023. Cobertura del 95 % en 2024 y 100 % en 2025. Equivale a ~39 % del período. |
| ECMWF IFS 0,25° | Disponible desde febrero de 2024. Cobertura aproximada del 38 % del período. |
| ICON, GEM y Météo-France | Disponibles desde enero de 2024. |
| Altura de la capa límite (`boundary_layer_height`) | No disponible a 24 h ni a 48 h. |

Por tanto, solo unos 24 de los 60 meses del estudio cuentan con un conjunto meteorológico completo y verificable a 24 y 48 h. Los 36 meses restantes, 2021–2023, carecerían de los principales predictores.

**c) Heterogeneidad e inestabilidad de las series externas.**
- La API de Open-Meteo ofrece la *Historical Forecast API*. Esta devuelve una serie empalmada con las primeras horas de cada corrida y no tiene una antelación fija de 24 o 48 h. No reproduce un escenario operativo.
- La opción por defecto (*best match*) combina modelos según criterios no documentados y puede cambiar con el tiempo, lo que compromete la reproducibilidad.
- Los modelos globales cambian de versión operativa durante el período. Esto genera no estacionariedad en el error del pronóstico y puede confundirse con cambios en el fenómeno estudiado.
- La resolución de 0,25° (~28 km) suaviza el relieve del valle interandino. La elevación del modelo para Quito es de 2903 m, y la brecha con las estaciones introduce un sesgo sistemático.

**d) Dependencia y trazabilidad.**
Un archivo mantenido por terceros puede revisarse, reprocesarse o descontinuarse sin control del investigador, lo que limita la replicabilidad de una tesis. Las observaciones de estaciones oficiales sí pueden documentarse, respaldarse y citarse con una versión fija.

### 1.3 Consecuencia para el diseño

Se trabajará con un escenario de pronóstico con insumos observados: el modelo predice la calidad del aire a 24 y 48 h usando contaminantes y meteorología observados hasta el instante de emisión. Esto es **coherente con** el período 2021–2025 completo y evita sesgos por datos no homogéneos.

### 1.4 Alcance y limitación declarada

Se reconoce que un sistema operativo real incorporaría pronósticos numéricos del tiempo. Este trabajo no evalúa ese escenario. Esta limitación se declara de forma explícita, y se propone como línea futura incorporar pronósticos de ECMWF y GFS a 24 y 48 h a medida que se acumule un archivo homogéneo (disponible de forma completa desde 2024).

## 2. Preguntas probables del tribunal

**¿Por qué no usar solo 2024–2025, donde sí hay pronósticos?**
Dos años reducirían la muestra a ~40 % del período, tendrían un ciclo estacional anual completo apenas repetido una vez, y perderían los años 2021–2023 con sus condiciones meteorológicas y de emisiones. Además, el 2024 tiene cobertura incompleta (91–95 %).

**¿Entonces el modelo es operativo?**
Es operativo respecto a los contaminantes y la meteorología observados al momento de emitir. No incluye información meteorológica futura. Es un alcance acotado y declarado.

**¿Por qué no usar ERA5 como reemplazo?**
Porque es un reanálisis con asimilación de observaciones posteriores al instante, no un pronóstico. Usarlo como si lo fuera inflaría el desempeño.

## 3. Ajuste sugerido a la redacción actual del anteproyecto

La frase "sin ese registro no se puede reconstruir un escenario operativo real" es demasiado absoluta. Open-Meteo sí conserva pronósticos a 24 y 48 h. Una formulación defendible es:

> "No se dispone de un registro homogéneo de pronósticos meteorológicos emitidos con 24 y 48 horas de antelación que cubra de forma completa el período 2021–2025 para las variables relevantes; por ello no se emplean pronósticos externos y se trabaja con observaciones."

## 4. Pendientes antes de presentar

- Citar la documentación oficial de Open-Meteo (*Previous Runs API*) con fecha de consulta.
- Si se menciona el cambio de versión de GFS (v16, marzo de 2021) o de los ciclos de ECMWF IFS, verificar la fecha exacta en las notas oficiales de NOAA y ECMWF antes de incluirla; no se comprobó en esta sesión.
- Conservar los scripts de verificación como anexo o respaldo de la tabla del apartado 1.2.
