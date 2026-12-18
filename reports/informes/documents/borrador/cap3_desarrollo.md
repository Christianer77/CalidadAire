<!-- BORRADOR 4ta versión. Capítulo 3. Método y descripción de los datos; los resultados de validación y de 2025 se presentan en el capítulo 4. Los datos de reproducibilidad están en el Anexo B. Las rutas de las figuras constan solo en los comentarios HTML. El apéndice "Trazabilidad de cifras" no va al documento final. -->

# CAPÍTULO 3: DESARROLLO

## 3.1 Desarrollo del trabajo

### Flujo general por fases

El trabajo se desarrolló en un único cuaderno de Python, organizado en secciones numeradas que se ejecutan en orden. La Tabla 3.1 resume las fases y su estado. Las fases 1 a 7 están completas, incluida la evaluación única de 2025, y la fase 8 (prototipo) se completó en modo de repetición, sin pronóstico en tiempo real.

**Tabla 3.1**

*Fases del trabajo y su estado*

| Fase | Contenido | Estado |
|---|---|---|
| 1. Adquisición y auditoría de fuentes | Descarga de 14 archivos de variables y del marco QA/QC de la REMMAQ; inventario con huella SHA-256; auditoría histórica por variable y estación | Completa |
| 2. Normalización | Nombres de estación, alineación horaria con tolerancia, resolución de duplicados | Completa |
| 3. QA/QC y consolidación | Reglas de calidad, selección de Centro y Belisario, exclusión de IUV y PM10, base horaria 2021–2025, partición temporal | Completa |
| 4. Auditoría final y descriptivos | Cobertura y faltantes; proporción de días sobre 15 µg/m³ | Completa |
| 5. Características y líneas base | Muestras por horizonte, prueba de no fuga, persistencia, climatología, modelo estadístico; margen X | Completa |
| 6. Modelado en validación y congelación | LightGBM, escenario diagnóstico, margen Z, intervalos, probabilidades de excedencia, prueba de no fuga ampliada, configuración congelada | Completa |
| 7. Evaluación única de 2025 | Comprobación del sello, entrenamiento final con 2021–2024, una sola lectura de 2025, métricas y figuras | Completa |
| 8. Prototipo de consulta | Aplicación de consulta en modo de repetición de los resultados de 2025 ya guardados y demostración de reproducción de un día con los modelos guardados | Completa, en modo de repetición |

*Nota.* Elaboración propia.

El desarrollo sigue una secuencia en la que cada decisión que depende de los datos se toma con 2022–2024 y se congela antes de abrir 2025. La base de 2025 se construye por completo en la fase 3, pero ninguna tabla de trabajo de las fases 5 y 6 la contiene: las tablas de modelado se obtienen filtrando la base por año (2024 como máximo), y cada tabla pasa por una función que detiene la ejecución si encuentra un año posterior. Las frecuencias descriptivas de excedencia de la fase 4 incluyen 2025 y se conocían antes de congelar la configuración.

### Entorno y reproducibilidad

Antes de la evaluación de 2025 se generó un sello de congelación que registra la huella SHA-256 de los archivos que fijan la evaluación: los márgenes X y Z, la configuración congelada, los residuos de calibración de 2024, los archivos de dependencias, la base consolidada y el cuaderno sin salidas. El sello se generó el 12 de noviembre de 2026, antes de leer los datos de 2025. El análisis usa semillas fijas y LightGBM se ejecuta en modo determinista. Las versiones del entorno, las semillas, las huellas del sello y la cadena de versiones del cuaderno se documentan en el Anexo B.

## 3.2 Descripción del dataset

### Fuente y estructura

Los datos provienen de la REMMAQ, administrada por la Secretaría de Ambiente del Municipio del Distrito Metropolitano de Quito, y se descargaron de su portal institucional de datos abiertos. La fuente publica cada variable como un archivo comprimido: CO, DIR, HUM, IUV, LLU, NO2, O3, PM10, PM2.5, PRE, RS, SO2, TMP y VEL, más el documento oficial del marco QA/QC.

Tras la depuración, la base consolidada tiene 87.648 horas-estación (43.824 por estación, del 1 de enero de 2021 a las 00:00 al 31 de diciembre de 2025 a las 23:00, hora local UTC−5) y 52 columnas: cuatro de identificación (`ESTACION`, `HORA`, `ANIO` y `PARTICION`) y cuatro por cada una de las 12 variables analíticas (dato original, dato validado, indicador de validez y motivo). La clave única es la combinación de estación y hora. La partición tiene 70.128 filas de entrenamiento (2021–2024) y 17.520 de prueba (2025). La Tabla 3.2 lista las variables.

**Tabla 3.2**

*Variables analíticas de la base horaria*

| Variable | Descripción | Unidad | Papel en el modelo operativo |
|---|---|---|---|
| PM2.5 | Material particulado fino | µg/m³ | Variable objetivo y predictor rezagado |
| TMP | Temperatura del aire | °C | Predictor (observado antes de la emisión) |
| HUM | Humedad relativa | % | Predictor (observado antes de la emisión) |
| VEL | Velocidad del viento | m/s | Predictor (observado antes de la emisión) |
| DIR | Dirección del viento | grados | Predictor, como seno y coseno |
| PRE | Presión atmosférica | hPa | Predictor (observado antes de la emisión) |
| RS | Radiación solar | W/m² | Predictor (observado antes de la emisión) |
| LLU | Precipitación | mm | Predictor (observado antes de la emisión) |
| CO | Monóxido de carbono | mg/m³ | Auxiliar; no entra en el modelo con el que se fijaron X y Z |
| NO2 | Dióxido de nitrógeno | µg/m³ | Auxiliar; ídem |
| O3 | Ozono | µg/m³ | Auxiliar; ídem |
| SO2 | Dióxido de azufre | µg/m³ | Auxiliar; ídem |

*Nota.* Elaboración propia con datos de la REMMAQ.

La base no contiene columnas de IUV ni de PM10. La fuente publica IUV solo para la estación Jipijapa y PM10 solo para Carapungo, San Antonio y Tumbaco, de modo que ambas son ausencias estructurales de la fuente para Centro y Belisario y no fallas de descarga. Tampoco se imputa ningún valor: las horas sin medición quedan como nulos explícitos.

### Cobertura de las variables

PM2.5 cuenta con 85.131 horas válidas de las 87.648 esperadas (97,13 %). Por estación, la cobertura válida es 97,11 % en Belisario y 97,15 % en Centro. Las siete variables meteorológicas tienen coberturas válidas de entre 97,87 % y 98,76 %, y los cuatro contaminantes auxiliares de entre 92,37 % y 95,53 % (Tabla 3.3). La cobertura de PM2.5 por estación y año se presenta en la Tabla 3.4, y el porcentaje de horas con dato por estación y variable, en la Figura 3.1. En PM2.5 la racha más larga de horas faltantes es de 84 horas en Belisario y de 80 en Centro, y ninguna estación tiene huecos de siete días o más. Algunas variables auxiliares presentan rachas largas de faltantes. El NO2 de Centro tiene cuatro rachas de siete días o más, la más larga de 726 horas, y su cobertura válida baja a 68,06 % en 2025. La distribución mensual de las horas válidas se muestra en la Figura 3.2.

**Tabla 3.3**

*Cobertura de las variables, 2021–2025 (ambas estaciones)*

| Variable | Horas esperadas | Horas con dato válido | Horas invalidadas por QA/QC | Cobertura válida (%) |
|---|---|---|---|---|
| PM2.5 | 87.648 | 85.131 | 104 | 97,13 |
| TMP | 87.648 | 86.538 | 0 | 98,73 |
| HUM | 87.648 | 86.535 | 0 | 98,73 |
| VEL | 87.648 | 86.507 | 0 | 98,70 |
| DIR | 87.648 | 86.510 | 0 | 98,70 |
| PRE | 87.648 | 86.562 | 0 | 98,76 |
| RS | 87.648 | 85.781 | 738 | 97,87 |
| LLU | 87.648 | 86.094 | 0 | 98,23 |
| CO | 87.648 | 82.328 | 17 | 93,93 |
| NO2 | 87.648 | 80.958 | 19 | 92,37 |
| O3 | 87.648 | 83.731 | 54 | 95,53 |
| SO2 | 87.648 | 81.967 | 145 | 93,52 |

*Nota.* Elaboración propia con datos de la REMMAQ.

**Tabla 3.4**

*Cobertura válida de PM2.5 por estación y año*

| Estación | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| Belisario | 98,40 % | 96,78 % | 97,72 % | 94,60 % | 98,06 % |
| Centro | 98,58 % | 96,35 % | 98,47 % | 94,90 % | 97,43 % |

*Nota.* Los denominadores son 8.760 horas por año y 8.784 en 2024 (año bisiesto). Elaboración propia con datos de la REMMAQ.

<!-- figura: reports/figures/g01_cobertura_estacion_variable.png -->
**Figura 3.1.** Porcentaje de horas con dato por estación y variable, 2021–2025 (se destacan Centro y Belisario). *Nota.* La figura incluye las diez estaciones del inventario de fuentes; IUV y PM10 no tienen dato en las dos estaciones objetivo. Elaboración propia.

<!-- figura: reports/figures/g04_disponibilidad_mensual.png -->
**Figura 3.2.** Porcentaje de horas válidas por mes, variable y estación (Belisario y Centro), 2021–2025. *Nota.* La línea discontinua marca el inicio del año de prueba. Elaboración propia a partir de la base consolidada.

### Frecuencia de los niveles de 15 y 25 µg/m³

Un día supera un nivel cuando su promedio de 24 horas de PM2.5 es mayor que el nivel. Un día es válido si tiene al menos 18 horas con dato; es un criterio propio, porque el marco de la REMMAQ no define una completitud diaria. En el período 2021–2024, el promedio diario superó 15 µg/m³ en 46,5 % de los días válidos de Belisario y en 44,5 % de los de Centro. Como esa frecuencia es alta, se añade un segundo nivel de 25 µg/m³, que se superó en 3,5 % y 2,8 % de los días. La Tabla 3.5 muestra el número de días por estación y año. Las frecuencias de 2025 se presentan en el apartado 4.2 (Tabla 4.20).

**Tabla 3.5**

*Días válidos y días sobre 15 y 25 µg/m³ por estación y año (2021–2024)*

| Estación | Año | Días válidos | Días sobre 15 µg/m³ | % sobre 15 | Días sobre 25 µg/m³ | % sobre 25 |
|---|---|---|---|---|---|---|
| Belisario | 2021 | 357 | 100 | 28,0 | 0 | 0,0 |
| Belisario | 2022 | 348 | 202 | 58,0 | 16 | 4,6 |
| Belisario | 2023 | 351 | 168 | 47,9 | 5 | 1,4 |
| Belisario | 2024 | 332 | 175 | 52,7 | 27 | 8,1 |
| Belisario | 2021–2024 | 1.388 | 645 | 46,5 | 48 | 3,5 |
| Centro | 2021 | 357 | 107 | 30,0 | 0 | 0,0 |
| Centro | 2022 | 346 | 193 | 55,8 | 16 | 4,6 |
| Centro | 2023 | 357 | 167 | 46,8 | 6 | 1,7 |
| Centro | 2024 | 341 | 156 | 45,7 | 17 | 5,0 |
| Centro | 2021–2024 | 1.401 | 623 | 44,5 | 39 | 2,8 |

*Nota.* La tabla excluye 2025 de forma deliberada: el modelado usa 2021–2024. Elaboración propia con datos de la REMMAQ.

Los eventos sobre 25 µg/m³ son pocos: entre 0 y 27 días por estación y año. Esa escasez condiciona la forma de evaluar el nivel (apartado 3.5).

La norma ecuatoriana fija 50 µg/m³ para el promedio de 24 horas y considera sobrepasada la norma cuando el percentil 98 anual de las concentraciones de 24 horas en una estación es mayor o igual que ese valor (Ministerio del Ambiente del Ecuador, 2015). En ninguna de las dos estaciones se superó ese valor en promedio diario: el máximo de los días válidos fue 34,1 µg/m³ en Belisario (27 de septiembre de 2024) y 43,1 µg/m³ en Centro (12 de noviembre de 2024), y el percentil 98 anual más alto fue 27,7 y 27,9 µg/m³, respectivamente (ambos en 2024), por lo que la norma no sirve como umbral de evaluación en este período.

La Figura 3.3 muestra la serie de promedios diarios con la partición temporal, y la Figura 3.4, el porcentaje mensual de días sobre 15 µg/m³.

<!-- figura: reports/figures/g05_serie_pm25_particion.png -->
**Figura 3.3.** Promedio diario de PM2.5 y media móvil de 7 días en Belisario y Centro, 2021–2025, con la partición temporal (entrenamiento 2021–2024; prueba 2025). *Nota.* La figura muestra promedios diarios y no la serie horaria. Elaboración propia a partir de la base consolidada.

<!-- figura: reports/figures/g06_dias_superan_mes_anio.png -->
**Figura 3.4.** Porcentaje de días válidos con promedio de PM2.5 sobre 15 µg/m³, por mes y año, en Belisario y Centro. *Nota.* Elaboración propia a partir de la base consolidada.

## 3.3 Preparación y procesamiento de datos

### Adquisición y extracción

Se descargaron los 14 archivos comprimidos de variables y el documento del marco QA/QC desde el portal de la REMMAQ. Cada descarga se registró en un inventario con su dirección, tamaño y huella SHA-256, y cada archivo extraído se registró en un inventario de extracción. Si un archivo vuelve a descargarse y su huella coincide, el flujo conserva la procedencia original; si cambia, lo reporta. Cada archivo extraído contiene una hoja en formato ancho (una fila por fecha y una columna por estación), que el cuaderno convierte a formato largo antes de consolidar.

### Normalización de estaciones y del tiempo

Los nombres de estación se normalizaron porque varían entre archivos (por ejemplo, con y sin espacios o tildes). Las marcas de tiempo de la fuente traen segundos o milisegundos. Cada marca se asigna a la hora en punto más cercana si la diferencia está dentro de una tolerancia de 5 minutos; las marcas que exceden la tolerancia se excluyen y se reportan en una tabla de excepciones. Entre todas las fuentes, 338.057 registros tenían una marca no exacta, con una desviación máxima de 32,9 segundos, y ninguno quedó fuera de la tolerancia (Figura 3.5). Todas las horas están en hora local de Quito (UTC−5, sin horario de verano).

<!-- figura: reports/figures/g02_normalizacion_temporal.png -->
**Figura 3.5.** Normalización temporal: filas estación-hora de 2025 según el método de unión (izquierda) y desviación de las marcas de tiempo respecto de la hora en punto (derecha). *Nota.* La línea discontinua del panel derecho marca la tolerancia de 300 s. Elaboración propia.

### Resolución de duplicados

En todas las fuentes se encontraron 122.212 combinaciones de variable, estación y hora duplicadas: 110.640 con valores idénticos, que se reducen a un registro, y 11.572 con valores en conflicto, que no se promedian y se registran en una tabla. Los duplicados se concentran en PM10 y PRE. Dentro del alcance del proyecto (estaciones Centro y Belisario, 2021–2025) no hay conflictos en ninguna variable.

### Control de calidad (QA/QC)

Las reglas provienen del marco QA/QC de la REMMAQ, con decisiones propias donde el marco no fija valores numéricos. En los contaminantes (CO, NO2, O3, SO2 y PM2.5), un valor se invalida solo si cumple dos o más de los criterios siguientes: estar fuera del rango físico, alejarse de la mediana más de 7 veces la desviación absoluta mediana (MAD), quedar bajo el percentil 0,5 o sobre el 99,5, o ser un pico aislado (diferencia con la hora anterior y con la siguiente superior a 4 MAD). En las variables meteorológicas se invalida un valor si incumple el límite físico o presenta un salto imposible (pico aislado); esta regla evita invalidar subidas reales sostenidas. La dirección del viento se invalida además si mantiene el mismo valor 6 horas seguidas o más. Una racha de 24 horas o más con el mismo valor positivo en un contaminante se reporta para revisión, pero no se invalida. El cero es un valor válido y el faltante es una celda vacía. Los umbrales estadísticos se calculan por variable y estación con datos hasta 2024, de modo que 2025 no influye. La Tabla 3.6 resume los rangos.

**Tabla 3.6**

*Rangos físicos y saltos máximos del QA/QC*

| Variable | Rango físico | Salto máximo en 1 hora |
|---|---|---|
| CO | 0 a 50 | — |
| NO2, O3, SO2, PM2.5 | 0 a 1.000 | — |
| HUM (%) | 0 a 100 | 30 |
| TMP (°C) | −5 a 40 | 10 |
| VEL (m/s) | 0 a 40 | 20 |
| DIR (grados) | 0 a 360 | Dirección fija 6 horas o más |
| RS (W/m²) | 0 a 1.400 | 300 |
| LLU (mm) | 0 a 500 | 100 |
| PRE (hPa) | 650 a 800 | — |

*Nota.* El rango de PRE es un supuesto propio, porque hay estaciones a distinta altura. Elaboración propia.

El control invalidó 1.077 observaciones de las estaciones objetivo (Tabla 3.7; Figura 3.6). La radiación solar concentra 738 invalidaciones por la regla de salto, que puede coincidir con nubosidad real, por lo que se marca para revisión antes de descartarla en el modelado. PM2.5 tuvo 104 invalidaciones (0,12 % de sus observaciones). Los conteos por criterio superan a las invalidaciones porque un valor necesita cumplir al menos dos.

**Tabla 3.7**

*Observaciones evaluadas e invalidadas por QA/QC, por variable (estaciones objetivo, 2021–2025)*

| Variable | Observaciones | Físico | MAD | Percentil | Pico aislado | Salto | Invalidadas | % invalidado |
|---|---|---|---|---|---|---|---|---|
| PM2.5 | 85.235 | 0 | 94 | 777 | 142 | 0 | 104 | 0,122 |
| CO | 82.345 | 0 | 149 | 751 | 45 | 0 | 17 | 0,021 |
| NO2 | 80.977 | 0 | 18 | 430 | 3 | 0 | 19 | 0,023 |
| O3 | 83.785 | 0 | 53 | 466 | 1 | 0 | 54 | 0,064 |
| SO2 | 82.112 | 0 | 577 | 301 | 162 | 0 | 145 | 0,177 |
| RS | 86.519 | 0 | 0 | 0 | 0 | 738 | 738 | 0,853 |
| TMP, HUM, VEL, DIR, PRE, LLU | 86.094 a 86.562 | 0 | 0 | 0 | 0 | 0 | 0 | 0,000 |

*Nota.* Los umbrales estadísticos se calcularon con datos de 2021–2024, por lo que el pliegue de validación de 2022 se depuró con información estadística de años posteriores; el efecto sobre los resultados no se cuantificó. Elaboración propia.

<!-- figura: reports/figures/g03_qaqc_invalidados.png -->
**Figura 3.6.** Observaciones invalidadas por QA/QC según variable, saltos de radiación solar por hora del día y ejemplo en Belisario (29 de octubre al 4 de noviembre de 2021). *Nota.* Elaboración propia.

### Consolidación y exclusiones

Se conservaron las dos estaciones objetivo, Centro y Belisario, que cuentan con PM2.5 y con las variables auxiliares en el período de estudio; las demás estaciones se mantienen en la auditoría de fuentes, no en la base analítica. Se construyó una cuadrícula horaria completa de 43.824 horas por estación, de modo que las horas sin registro permanecen como nulos explícitos con el motivo «sin medición» y no se imputan. Para cada variable se conservan el dato original, el dato validado, un indicador de validez y el motivo, de manera que cualquier decisión de QA/QC puede auditarse sin volver a descargar las fuentes. IUV y PM10 se excluyen por ausencia estructural en la fuente. Los contaminantes auxiliares permanecen en la base: el modelo con el que se fijaron los márgenes no los usa, y en una etapa posterior podrán evaluarse sin modificar la hipótesis.

## 3.4 Ingeniería de características y línea base

### Unidad de análisis y horizontes

Cada fila de la tabla de modelado corresponde a una hora objetivo en una estación. El pronóstico se emite a las 00:00 del día D con los datos hasta las 23:00 del día D−1, que es el último día completo observado. El horizonte de 24 horas (D+1) pronostica las 24 horas del día siguiente, y el de 48 horas (D+2) las 24 horas del día subsiguiente. Se entrena un modelo por horizonte.

### Predictores

El modelo operativo usa 27 predictores, todos disponibles a las 00:00 del día de emisión (Tabla 3.8): el código de estación, rezagos de PM2.5 a la misma hora, resúmenes del PM2.5 del último día completo y de los últimos siete días, la meteorología observada a la misma hora del último día y su resumen diario, y variables de calendario. La dirección del viento se transforma en seno y coseno para que 359° y 1° queden cercanos. Los contaminantes auxiliares y la meteorología de la hora objetivo no entran en el modelo operativo.

**Tabla 3.8**

*Predictores del modelo operativo (27)*

| Grupo | Variables | N.º |
|---|---|---|
| Estación | Código de estación | 1 |
| PM2.5 rezagado (misma hora) | Último día (D−1), penúltimo día (D−2) y hace siete días (D−7) | 3 |
| PM2.5 resumido | Media y máximo del último día; media de los siete días que terminan en D−1 | 3 |
| Meteorología a la misma hora del último día | Temperatura, humedad, velocidad del viento, presión, radiación solar, lluvia y seno y coseno de la dirección | 8 |
| Meteorología resumida del último día | Media diaria de temperatura, humedad, velocidad, presión, radiación y de seno y coseno de la dirección; lluvia total del día | 8 |
| Calendario | Hora del día, día de la semana, mes e indicador de fin de semana | 4 |

*Nota.* Los rezagos son idénticos para ambos horizontes en su definición relativa al último día observado. Elaboración propia.

### Prueba automática de no fuga

El objetivo específico 2 exige comprobar con una prueba automática que ningún predictor use información posterior a la emisión. La prueba altera todos los datos desde la hora de emisión y reconstruye las muestras: si algún predictor cambia, hay fuga. Cada prueba lleva un control positivo, esto es, una alteración que sí debe cambiar el resultado, para verificar que la prueba es capaz de detectar un cambio. La prueba ampliada abarcó 70 casos (Tabla 3.9), sin fugas y sin controles positivos que dejaran de detectar el cambio. Los predictores diagnósticos sí cambian, por lo cual ese escenario no es operativo.

**Tabla 3.9**

*Pruebas de no fuga*

| Prueba | Casos | Con fuga | Control positivo sin cambio |
|---|---|---|---|
| Predictores operativos, 12 variables alteradas desde la emisión | 20 | 0 | 0 |
| Hora objetivo alterada: columnas operativas y diagnósticas | 20 | 0 | 0 |
| Climatología (6 pares pliegue–horizonte) | 6 | 0 | 0 |
| Modelo estadístico (2 pliegues) | 2 | 0 | 0 |
| LightGBM (2 pliegues) | 2 | 0 | 0 |
| Residuos de calibración horarios y diarios | 8 | 0 | 0 |
| Probabilidad diaria | 8 | 0 | 0 |
| ACI con retraso de k días | 4 | 0 | 0 |
| **Total** | **70** | **0** | **0** |

*Nota.* Elaboración propia.

### Validación cronológica

Se valida con una ventana expansiva por años completos. Cada pliegue entrena con los años anteriores y evalúa en un año: se entrena con 2021 y se valida en 2022, se entrena con 2021–2022 y se valida en 2023, y se entrena con 2021–2023 y se valida en 2024 (Tabla 3.10). Entre el final del entrenamiento y el inicio de la validación se deja un hueco de 48 horas, para que ninguna muestra de entrenamiento use información posterior a la emisión más temprana del año evaluado. Solo se evalúan las horas en las que existen a la vez el valor observado y la persistencia, de modo que todos los métodos se comparan sobre las mismas filas. El año 2025 se reserva como prueba.

**Tabla 3.10**

*Pliegues de validación cronológica*

| Pliegue | Entrena con | Valida en | Filas de entrenamiento | Horas evaluadas D+1 | Horas evaluadas D+2 |
|---|---|---|---|---|---|
| 1 | 2021 | 2022 | 17.160 | 16.378 | 16.379 |
| 2 | 2021–2022 | 2023 | 34.080 | 16.893 | 16.877 |
| 3 | 2021–2023 | 2024 | 51.265 | 16.100 | 16.031 |

*Nota.* Elaboración propia.

### Líneas base

Las cuatro líneas base se definen en el apartado 2.2. Aquí se precisan los detalles de su construcción.

1. *Persistencia.* No requiere entrenamiento.
2. *Climatología.* Se calcula solo con las horas de entrenamiento de cada pliegue (las anteriores al inicio de la validación menos 48 horas). Si una combinación de estación, mes y hora no tiene datos, se usa el promedio de la estación y la hora del día. Solo usa calendario, por lo que no introduce fuga.
3. *Modelo estadístico.* Regresión lineal por mínimos cuadrados ordinarios (`statsmodels`), con los mismos predictores operativos (apartado 3.5).
4. *Modelo diagnóstico.* Incorpora las ocho variables meteorológicas de la hora objetivo como columnas adicionales. Sirve para medir cuánto desempeño se pierde al pasar de un escenario a otro.

### Márgenes X y Z

Los márgenes de la hipótesis se fijaron con la misma regla y solo con 2022–2024. Para cada año y horizonte se calcula la mejora del MAE respecto de la referencia, en promedio de Belisario y Centro. Se remuestrea por bloques de 7 días (1.000 remuestras), se toma el percentil 10 de la mejora y se elige el peor caso entre los seis pares año–horizonte. No se aplica descuento. El resultado se redondea hacia abajo: a un múltiplo de 5 puntos para X y a 1 punto para Z, porque con el redondeo de 5 puntos cualquier Z menor que 5 % quedaría en cero. Si el valor antes de redondear no es positivo, no se demuestra superioridad y no se agrega ninguna tolerancia después de ver los datos.

X se fijó con HistGradientBoostingRegressor (HGB) y se verificó con LightGBM, el modelo principal, que conduce al mismo valor. Z se fijó con LightGBM. Las mejoras por año y horizonte se presentan en el apartado 4.2 (Tablas 4.2 y 4.3); la Tabla 3.11 resume los peores casos y los valores fijados. En LightGBM, el MAE puntual fue menor que el de la climatología en los seis pares, pero el percentil 10 del par D+2 de 2022 fue −0,59 %; por la regla, el candidato queda en la rama en que no se demuestra superioridad y Z = 0 %. Con el contraste HGB, el peor percentil 10 frente a la climatología es −1,63 %, también negativo, de modo que la conclusión no depende del algoritmo.

**Tabla 3.11**

*Márgenes de la hipótesis fijados con la validación 2022–2024*

| Margen | Referencia | Modelo con el que se fijó | Peor percentil 10 (año, horizonte) | Valor fijado |
|---|---|---|---|---|
| X | Persistencia | HGB | 17,64 % (2024, D+1) | 15 % |
| X (verificación) | Persistencia | LightGBM | 17,86 % (2024, D+1) | 15 % (mismo valor) |
| Z | Climatología | LightGBM | −0,59 % (2022, D+2) | 0 % |

*Nota.* Elaboración propia con los resultados de validación.

Dado que el valor de Z antes de redondear fue −0,59 %, la condición (b) de la hipótesis exige que el MAE del modelo no sea mayor que el de la climatología, sin tolerancia, y no una mejora con margen.

## 3.5 Implementación y optimización de modelos

### Modelo estadístico

El modelo estadístico de referencia es una regresión lineal por mínimos cuadrados ordinarios (`statsmodels` 0.15.0). Se ajusta un modelo por estación, horizonte y pliegue, con 23 predictores numéricos operativos más variables indicadoras de hora del día (23, con la hora 0 como referencia) y de mes (11, con enero como referencia). Un predictor faltante se reemplaza dentro del modelo por su promedio de entrenamiento; la base no se imputa. Las predicciones menores que cero se llevan a cero. No se usó un modelo ARIMA, porque con emisión a las 00:00 y horizontes de 24 a 71 horas un ARIMA horario solo reproduciría el ciclo diario medio, equivalente a la climatología.

### LightGBM: modelo operativo y diagnóstico

El modelo principal es `lightgbm.LGBMRegressor` (versión 4.7.0) con pérdida de error absoluto (`objective = l1`), coherente con el MAE de la hipótesis. Los hiperparámetros fijos son `subsample` 0,8 con frecuencia 1, `colsample_bytree` 0,8, `reg_lambda` 1,0, `random_state` 42 y modo determinista. Se probaron 12 configuraciones combinando tres tamaños de árbol (15, 31 y 63 hojas), dos combinaciones de tasa de aprendizaje y número de árboles (0,05 con 300 y 0,03 con 600) y dos tamaños mínimos de hoja (50 y 200). El criterio fue el menor MAE promedio de los seis casos (3 años por 2 horizontes) en validación 2022–2024. Resultó elegida la configuración 8: 31 hojas, tasa de aprendizaje de 0,03, 600 árboles y 200 observaciones mínimas por hoja, con MAE promedio de 7,0305 µg/m³ (Tabla 3.12).

La búsqueda es optimista, porque la misma validación elige la configuración y la evalúa. La diferencia entre la mejor y la peor configuración fue de 0,015 µg/m³, por lo que el optimismo es pequeño. La diferencia entre LightGBM e HGB es del mismo orden que la diferencia entre las configuraciones exploradas; no se espera que esto modifique las conclusiones sobre X ni Z, aunque no se cuantificó. No se afinó ningún parámetro con 2025.

**Tabla 3.12**

*Cuadrícula de hiperparámetros de LightGBM (MAE promedio de 6 casos, µg/m³)*

| Config. | Hojas | Tasa de aprendizaje | Árboles | Mínimo por hoja | MAE promedio |
|---|---|---|---|---|---|
| **8** | 31 | 0,03 | 600 | 200 | **7,0305** |
| 1 | 15 | 0,05 | 300 | 50 | 7,0322 |
| 4 | 15 | 0,03 | 600 | 200 | 7,0322 |
| 7 | 31 | 0,03 | 600 | 50 | 7,0327 |
| 3 | 15 | 0,03 | 600 | 50 | 7,0357 |
| 2 | 15 | 0,05 | 300 | 200 | 7,0362 |
| 6 | 31 | 0,05 | 300 | 200 | 7,0373 |
| 11 | 63 | 0,03 | 600 | 50 | 7,0380 |
| 5 | 31 | 0,05 | 300 | 50 | 7,0395 |
| 12 | 63 | 0,03 | 600 | 200 | 7,0412 |
| 9 | 63 | 0,05 | 300 | 50 | 7,0444 |
| 10 | 63 | 0,05 | 300 | 200 | 7,0455 |

*Nota.* Elaboración propia con los resultados de validación.

El escenario diagnóstico usa el mismo algoritmo, los mismos hiperparámetros, los mismos pliegues y el mismo hueco de 48 horas; solo se añaden las ocho variables meteorológicas de la hora objetivo (temperatura, humedad, viento, presión, radiación, lluvia y seno y coseno de la dirección). El contraste HGB (pérdida de error absoluto, tasa de aprendizaje 0,05, 300 iteraciones, profundidad máxima 6 y 50 observaciones mínimas por hoja) queda congelado y es el modelo con el que se fijó X.

### Importancia por permutación

La importancia por permutación mide cuánto empeora el MAE de un modelo ya entrenado cuando se baraja una variable en el año de validación, lo que rompe su relación con el objetivo. Se calculó con LightGBM operativo en los seis casos de validación (dos horizontes por tres años), con tres repeticiones, y se promedió entre los tres años; 2025 no interviene. Los resultados se presentan en el apartado 4.1.

### Intervalos conformes adaptativos

Los intervalos del 90 % usan el método conforme dividido con ajuste adaptativo (ACI; Gibbs y Candès, 2021), implementado directamente en el código del trabajo. La calibración usa los residuos absolutos horarios del pliegue de validación anterior, por estación y horizonte: 2022 calibra 2023 y 2023 calibra 2024. Por eso el pliegue 2022 no tiene intervalos. El semiancho es el cuantil de los residuos que corresponde al nivel de error α = 0,10, y el límite inferior no puede ser negativo. Cada día se corrige α con la regla α(t+1) = α(t) + γ (α − err(t)), donde err(t) es la fracción de horas del día que quedó fuera del intervalo y γ = 0,005. Como al emitir a las 00:00 solo se conoce lo observado hasta el día D−1, la corrección para el día objetivo T usa únicamente días objetivo hasta T−k, con k = 2 para D+1 y k = 3 para D+2. La prueba de no fuga ampliada verifica este retraso (Tabla 3.9). Los resultados de cobertura y amplitud en validación se presentan en el apartado 4.2 (Tabla 4.6).

### Probabilidad de excedencia

El modelo pronostica las 24 horas del día objetivo y el promedio diario pronosticado es el promedio de esas 24 predicciones. El error diario con signo de calibración es el promedio observado menos el promedio pronosticado de cada día del pliegue de validación anterior; al ser fuera de muestra y con signo, corrige el sesgo de promediar medianas horarias, resultado de entrenar con pérdida de error absoluto. La probabilidad de superar un nivel es la proporción de valores «promedio pronosticado más error diario» que lo superan. Se emite alerta cuando esa probabilidad es mayor o igual que 0,5, corte que no se optimiza, porque elegirlo para maximizar el F1 sobre las mismas predicciones sobreajustaría el umbral. Un día observado es válido con al menos 18 horas con dato, y los métodos se comparan en los mismos días válidos, que además requieren al menos 18 horas de persistencia. Con esta calibración solo hay probabilidades en 2023 y 2024; por esa razón el pliegue 2022 no se incluye. La calibración de los primeros días de cada año incluye uno o dos errores diarios cuyo día objetivo aún no se conoce a la emisión; el efecto es mínimo y se declara como tolerancia.

Las métricas son precisión, exhaustividad y F1 de la alerta, el puntaje de Brier y el puntaje de habilidad de Brier (BSS) frente a dos referencias: la frecuencia climatológica de excedencia por estación y mes, calculada con los años de entrenamiento, y la persistencia diaria expresada como probabilidad 0 o 1. La incertidumbre del BSS y del F1 se mide con remuestreo por bloques de 7 días. Los resultados de validación se presentan en el apartado 4.2 (Tabla 4.7).

### Decisión sobre el nivel de 25 µg/m³

El nivel de 25 µg/m³ no se evalúa con F1. Con entre 0 y 27 días sobre ese nivel por estación y año (Tabla 3.5), un día de más o de menos cambia el F1 varios puntos, de manera que ese indicador no distingue a un buen modelo de uno con suerte; en la validación, además, con el corte de 0,5 se emite una alerta una vez en D+1 y ninguna en D+2, por lo que precisión, exhaustividad y F1 no están definidos (Tabla 4.7). Se evalúa con Brier y BSS, que usan todos los días y miden la calidad de la probabilidad; se agrupan los años de validación con probabilidad (2023 y 2024), se acompaña el BSS con su intervalo, se reporta el número de eventos y no se fija un criterio de aprobación. Así el nivel queda integrado al diseño como evaluación descriptiva y no como condición de la hipótesis.

## 3.6 Predicción y evaluación

Este apartado describe el protocolo con el que se evaluó el modelo en 2025 y el procedimiento que se ejecutó. El protocolo se congeló antes de acceder a los resultados de 2025; estos se presentan en el capítulo 4.

### Procedimiento de predicción

1. *Entrenamiento.* Se entrenan los modelos con toda la base hasta el 29 de diciembre de 2024 a las 23:00 (el hueco de 48 horas antes del inicio de 2025), con el valor objetivo observado, usando LightGBM con los hiperparámetros congelados (configuración 8), los 27 predictores de cada horizonte y un modelo por horizonte. Los modelos de referencia (modelo estadístico, contraste HGB y escenario diagnóstico) y la climatología se recalculan con el mismo entrenamiento.
2. *Predicción.* Se predicen las 24 horas de cada día de 2025 para D+1 y D+2, en cada estación, con emisión a las 00:00.
3. *Intervalos.* Se aplica el método conforme adaptativo con nivel 0,90, γ = 0,005 y retraso de 2 y 3 días, calibrado con los residuos absolutos del pliegue de validación de 2024, que forman parte de los archivos sellados (Anexo B).
4. *Probabilidades.* Se calculan con el error diario con signo del pliegue de 2024 y se emite alerta si la probabilidad es mayor o igual que 0,5.

### Métricas y criterios

Se calculan MAE y RMSE por estación, horizonte y promedio de estaciones; la mejora porcentual frente a la persistencia y la climatología, con el percentil 10 del remuestreo por bloques de 7 días como dato descriptivo, sin tolerancia ni umbral; la diferencia entre los escenarios diagnóstico y operativo; la cobertura y la amplitud de los intervalos; y, para las excedencias, F1, Brier y BSS. Solo se evalúan las horas con valor observado y persistencia, y los días válidos definidos en el apartado 3.5. La Tabla 3.13 recoge los criterios, fijados el 12 de noviembre de 2026 antes de evaluar 2025. Los dos primeros son los criterios confirmatorios de la hipótesis; los restantes son los indicadores de los objetivos específicos.

**Tabla 3.13**

*Criterios de la evaluación de 2025*

| Criterio | Qué se mide | Regla | Referencia en el documento |
|---|---|---|---|
| C1. Hipótesis (a) | MAE del modelo frente a la persistencia, promedio de Centro y Belisario, en cada horizonte | El MAE del modelo es al menos 15 % menor que el de la persistencia (X = 15 %) | Hipótesis (apartado 1.5) |
| C2. Hipótesis (b) | MAE del modelo frente a la climatología, promedio de Centro y Belisario, en cada horizonte | El MAE del modelo no es mayor que el de la climatología (Z = 0 %, sin tolerancia) | Hipótesis (apartado 1.5) |
| C3. Objetivo 3 | MAE por estación | Ninguna estación con MAE mayor que el de la persistencia; la diferencia frente a la climatología se reporta por estación, sin criterio adicional | Objetivo específico 3 |
| C4. Objetivo 4 | Cobertura empírica del intervalo del 90 % por estación y horizonte | Cobertura entre 85 % y 95 %; se reporta la amplitud media | Objetivo específico 4 |
| C5. Objetivo 5, nivel de 15 µg/m³ | F1 de la alerta (probabilidad ≥ 0,5) por estación y horizonte; BSS frente a la climatología | F1 del modelo mayor que el de la persistencia; BSS mayor que 0, y si el intervalo bootstrap incluye 0 no se afirma mejora | Objetivo específico 5 |
| C6. Objetivo 5, nivel de 25 µg/m³ | Brier y BSS con los años de validación con probabilidad agrupados; número de eventos | Descriptivo; sin F1 y sin criterio de aprobación | Objetivo específico 5 |

*Nota.* Elaboración propia.

La hipótesis se considera sustentada solo si C1 y C2 se cumplen a la vez en los dos horizontes. Como Z = 0 %, cumplir C2 indica que el modelo no es peor que la climatología y no que la supere con un margen. El cumplimiento de C1 aislado no basta, porque la climatología por sí sola reduce el MAE de la persistencia de forma apreciable (Tabla 4.4).

### Evaluación única y tamaño de la prueba

Las reglas de la evaluación de 2025 fueron cuatro: una sola ejecución con la configuración congelada; ningún reentrenamiento después de ver los resultados; ningún ajuste de hiperparámetros, variables, márgenes ni cortes; y reporte de los resultados cualquiera fuese su signo. Si un error de ejecución hubiera obligado a repetirla, se habría documentado la repetición y su motivo. Antes de la ejecución se verificaron las huellas del sello (Anexo B).

La base de 2025 contiene 356 días válidos en Belisario (143 sobre 15 µg/m³) y 353 en Centro (96 sobre 15 µg/m³). Como la evaluación exige además al menos 18 horas de persistencia, los días efectivamente evaluados son menos (Tabla 3.14). Los eventos sobre 25 µg/m³ fueron pocos (5 en Belisario y 1 en Centro), razón por la cual ese nivel se informa de forma descriptiva y con el número de eventos a la vista.

**Tabla 3.14**

*Tamaño de la prueba de 2025 por horizonte y estación*

| Horizonte | Estación | Horas de 2025 | Horas con valor observado | Horas pareadas con persistencia | Días válidos evaluados | Días sobre 15 µg/m³ | Días sobre 25 µg/m³ |
|---|---|---|---|---|---|---|---|
| D+1 | Belisario | 8.760 | 8.590 | 8.446 | 349 | 140 | 5 |
| D+1 | Centro | 8.760 | 8.535 | 8.340 | 343 | 92 | 1 |
| D+2 | Belisario | 8.760 | 8.590 | 8.420 | 347 | 140 | 5 |
| D+2 | Centro | 8.760 | 8.535 | 8.378 | 344 | 91 | 1 |

*Nota.* Los días válidos evaluados exigen al menos 18 horas con dato y 18 horas de persistencia; por eso difieren de los 356 y 353 días de la base de 2025. Elaboración propia.

### Ejecución de la evaluación única

La evaluación se ejecutó el 12 de noviembre de 2026. La secuencia fue la siguiente.

1. *Comprobación previa, antes de leer 2025.* Se recalcularon las huellas SHA-256 de los siete archivos del sello (los márgenes X y Z, la configuración congelada, los residuos de calibración de 2024, los dos archivos de dependencias y la base consolidada) y las siete coincidieron con las registradas. Se comprobó además que el código del cuaderno hasta la sección sellada es idéntico al de la copia sellada, y que el entorno coincidió con el sellado. El Anexo B detalla estas comprobaciones.
2. *Lectura de los parámetros congelados.* Se leyeron de los archivos sellados X = 15 %, Z = 0 %, los hiperparámetros de LightGBM (configuración 8) y de HGB, el nivel de 0,90 y γ = 0,005 del ACI con retrasos de 2 y 3 días, el corte de alerta de 0,5, los niveles de 15 y 25 µg/m³, el mínimo de 18 horas por día válido y el remuestreo (1.000 remuestras, bloques de 7 días). No se redefinió ningún valor.
3. *Entrenamiento final.* Se entrenaron una sola vez la climatología, el modelo estadístico, HGB, LightGBM operativo y LightGBM diagnóstico, para cada horizonte, con las horas comprendidas entre el 1 de enero de 2021 (primera muestra disponible: 1 de enero de 2021 a las 07:00 en Belisario y a las 10:00 en Centro) y el 29 de diciembre de 2024 a las 23:00 (límite exclusivo: 30 de diciembre de 2024 a las 00:00, esto es, el hueco de 48 horas). El entrenamiento usó 33.920 filas de Belisario y 33.990 de Centro por horizonte. La persistencia no requiere entrenamiento.
4. *Lectura única de 2025.* Se construyeron las muestras del año de prueba y se predijo cada hora de 2025 a D+1 y D+2 en cada estación. El registro de ejecución consigna una lectura de 2025 y ninguna ejecución anterior. La Tabla 3.14 muestra el tamaño de la prueba.
5. *Intervalos y probabilidades.* Los intervalos ACI se calibraron con los residuos del pliegue de 2024 y las probabilidades de excedencia con los errores diarios con signo del mismo pliegue.
6. *Registro.* Se guardaron las tablas de resultados, las figuras y un registro de la ejecución con la fecha, las huellas verificadas, el entorno, los parámetros leídos y los veredictos. Después de la ejecución no se modificó ningún parámetro, variable, margen ni corte.

### Condiciones de lectura

Los resultados de 2025 se interpretan con tres precauciones, que se desarrollan en el apartado 4.2: 2025 puede no ser representativo, porque tuvo una frecuencia de excedencia menor que la de los años de validación; el modelo no conoce la meteorología futura, porque no se usan pronósticos externos; y las frecuencias de excedencia por año se conocían antes de congelar la configuración.

### Prototipo de consulta

El objetivo específico 6 prevé un prototipo de consulta que muestre, para cada estación, el pronóstico puntual, el intervalo del 90 % y la probabilidad de excedencia, con indicación de su alcance experimental. Se construyó una aplicación de consulta con Streamlit que opera en modo de repetición: solo lee los archivos de la evaluación única de 2025 ya guardados en la auditoría (predicciones horarias con intervalos, probabilidades diarias de excedencia, cobertura y amplitud de los intervalos, contraste de hipótesis, curva de fiabilidad y métricas de excedencia), no carga modelos y no emite pronósticos en tiempo real.

La persona usuaria elige la estación, el horizonte (D+1 o D+2) y un día de 2025, y la aplicación muestra el pronóstico del promedio diario, la probabilidad de superar 15 µg/m³, la decisión de alerta con la regla de probabilidad mayor o igual que 0,5, el valor observado de ese día y el pronóstico horario con su intervalo del 90 %. La probabilidad de superar 25 µg/m³ se presenta solo como dato descriptivo. Una advertencia visible indica que se trata de un prototipo experimental, que repite resultados ya guardados y que no debe usarse para decisiones de salud pública. Las opciones de consulta cubren las 1.383 combinaciones válidas de estación, horizonte y día de las 1.460 que contiene el archivo de probabilidades diarias (dos estaciones, dos horizontes y 365 días); las 77 restantes se excluyen por no tener observado diario suficiente. Los valores se leen de los archivos de auditoría y no se recalculan.

Una demostración complementaria reproduce un día ya guardado. Para el 15 de enero de 2025, carga en modo de solo lectura los modelos LightGBM operativos entrenados con 2021–2024, reconstruye los 27 predictores de las 24 horas de cada estación a partir de la base consolidada y compara las predicciones obtenidas con las guardadas. Las 96 predicciones (dos horizontes, dos estaciones y 24 horas) coinciden con las guardadas, con una diferencia máxima nula frente a una tolerancia de 1×10⁻⁶, y los archivos de los modelos conservaron su huella SHA-256 antes y después de la prueba.

El prototipo no es un sistema operativo ni un pronóstico en vivo: el día consultado debe existir entre las predicciones de 2025 ya guardadas y no se incorporan observaciones nuevas. Su uso de los resultados de 2025 se limitó a mostrarlos y a reproducir un día guardado; no se reentrenó, ajustó ni evaluó de nuevo ningún modelo, y no se recalcularon métricas.

---

## Apéndice de trabajo: Trazabilidad de cifras (Capítulo 3) — no va al documento final

### A. Tablas y cifras (cifra → archivo → columna/clave)

| Tabla o cifra | Archivo de origen | Columna o clave |
|---|---|---|
| Fecha del sello (12-nov-2026); detalle en el Anexo B | `reports/auditoria/sello_congelacion_pre_2025.json` | `fecha_hora_sello` |
| 87.648 filas; 52 columnas; 70.128 / 17.520; período 2021-01-01 a 2025-12-31 | `reports/auditoria/metadatos_ejecucion.json`; `docs/diccionario_datos.md` | `filas`; `periodo`; `particion` |
| Tabla 3.2 (variables y unidades) | `reports/auditoria/diccionario_datos.csv` | columnas de variable y unidad |
| IUV solo Jipijapa; PM10 solo Carapungo, San Antonio y Tumbaco | `reports/auditoria/exclusion_iuv_pm10.csv` | `ESTACIONES_EN_EL_ARCHIVO`, `MOTIVO` |
| Tabla 3.3 (cobertura por variable); 85.131; 97,13 % | `reports/auditoria/disponibilidad_total.csv` | `HORAS_ESPERADAS`, `HORAS_CON_DATO_VALIDO`, `INVALIDADAS_QAQC`, `PCT_VALIDO` |
| PM2.5: 97,11 % (Belisario) y 97,15 % (Centro) | `reports/auditoria/disponibilidad_estacion.csv` | `PCT_VALIDO` (PM2.5) |
| Meteorológicas 97,87 a 98,76 %; auxiliares 92,37 a 95,53 % | `reports/auditoria/disponibilidad_total.csv` | `PCT_VALIDO` |
| Tabla 3.4 (PM2.5 por estación y año) | `reports/auditoria/disponibilidad_estacion_anio.csv` | `PCT_VALIDO` (PM2.5) |
| Racha más larga de PM2.5: 84 h y 80 h; sin rachas de 7 días o más | `reports/auditoria/rachas_faltantes_resumen.csv`; `rachas_faltantes_7_dias_o_mas.csv` | `RACHA_MAS_LARGA_H`, `RACHAS_7_DIAS_O_MAS` (=0); el segundo archivo no lista PM2.5 |
| NO2 de Centro: 4 rachas de 7 días o más, la más larga de 726 h; 68,06 % en 2025 | `rachas_faltantes_resumen.csv`; `disponibilidad_estacion_anio.csv` | `RACHAS_7_DIAS_O_MAS` = 4; `RACHA_MAS_LARGA_H` = 726; `PCT_VALIDO` (CENTRO, 2025, NO2) |
| Tabla 3.5 y 46,5 / 44,5 / 3,5 / 2,8 % | `reports/auditoria/dias_sobre_15_y_25_por_estacion_anio_2021_2024.csv` | todas las columnas |
| Máximo del promedio diario: 34,1 µg/m³ (Belisario, 27-sep-2024) y 43,1 µg/m³ (Centro, 12-nov-2024); percentil 98 anual más alto: 27,7 (Belisario, 2024) y 27,9 (Centro, 2024) | `reports/auditoria/pm25_promedio_diario_maximo_y_percentil98_derivado.csv` | máximo diario y percentil 98 por estación y año (día válido con al menos 18 h de PM2.5) |
| Tolerancia 5 min; 338.057 marcas no exactas; desviación máxima 32,9 s; 0 fuera de tolerancia | `reports/auditoria/resumen_normalizacion_temporal.csv`; notebook sección 8 (salida) | `MARCAS_NO_EXACTAS` (suma 338.057); `DESVIACION_MAX_S` (máx. 32,925); `FUERA_DE_TOLERANCIA` (0); `metadatos_ejecucion.json` `tolerancia_alineacion_s` = 300 |
| 122.212 duplicados (110.640 idénticos y 11.572 en conflicto); concentrados en PM10 y PRE; 0 en el alcance | `reports/auditoria/duplicados_y_conflictos.csv`; notebook sección 9 (salida) y sección 30 (texto); `resumen_qaqc_alcance.csv` | `TIPO`; `CONFLICTOS` (=0 en todas las variables) |
| Tabla 3.6 (rangos, saltos, factores MAD 7 y 4, percentiles 0,5 y 99,5, dirección fija 6 h, umbrales con datos hasta 2024) | `reports/auditoria/metadatos_ejecucion.json`; notebook sección 10 (markdown) | `qaqc.rangos_fisicos`, `qaqc.saltos_maximos`, `qaqc.factor_mad`, `qaqc.factor_mad_spike`, `qaqc.percentiles`, `qaqc.horas_direccion_fija`, `qaqc.anio_fin_umbrales` |
| Tabla 3.7; 1.077 invalidaciones; 738 en RS; 104 en PM2.5 (0,122 %) | `reports/auditoria/resumen_qaqc_alcance.csv`; notebook sección 30 (1.077) | `OBSERVACIONES`, `FISICO`, `MAD`, `PERCENTIL`, `SPIKE`, `SALTO`, `INVALIDADAS`, `INVALIDADAS_PCT` |
| 43.824 horas por estación | `reports/auditoria/disponibilidad_estacion.csv` | `HORAS_ESPERADAS` |
| Tabla 3.8 (27 predictores; conteo por grupo) | `reports/auditoria/configuracion_etapa2_congelada.json` | `modelo_principal.variables_operativas` |
| Tabla 3.9 (70 casos, 0 fugas) | `reports/auditoria/prueba_no_fuga_ampliada_resumen.csv` | `CASOS`, `CON_FUGA`, `CONTROL_POSITIVO_SIN_CAMBIO` |
| Tabla 3.10: 17.160, 34.080, 51.265 filas de entrenamiento | Notebook sección 17.4 (salida de la celda de validación cronológica) | Texto «entrenó con N filas» |
| Tabla 3.10: horas evaluadas | `reports/auditoria/mejora_validacion_2022_2024.csv` | `HORAS_EVALUADAS` |
| Bootstrap 1.000 remuestras, bloques de 7 días, percentil 10, sin descuento, redondeo 5 y 1 | `umbral_mejora_persistencia.json`; `umbral_mejora_climatologia.json` | `bootstrap.*`, `descuento_puntos`, `redondeo_puntos` |
| Tabla 3.11: 17,64 % (X, HGB, 2024 D+1); 17,86 % (X, LightGBM); −0,59 % (Z, 2022 D+2); X = 15; Z = 0 | `umbral_mejora_persistencia.json`; `comparacion_mejora_p10_modelos_vs_referencias.csv`; `umbral_mejora_climatologia.json` | `resumen_mejora[].MEJORA_P10_PCT`; `PEOR_P10_PCT`; `candidato_antes_de_redondear_pct` (−0,5901); `margen_z_pct` |
| HGB: peor P10 frente a la climatología −1,63 % | ídem | `contraste_hgb_vs_climatologia[].MEJORA_P10_PCT` (−1,6347); `PEOR_P10_PCT` |
| Tabla 3.12; configuración 8; MAE 7,0305; diferencia 0,015 | `busqueda_hiperparametros_lightgbm_resumen.csv`; `configuracion_etapa2_congelada.json` | `MAE_PROMEDIO_6_CASOS`; `modelo_principal.seleccion.diferencia_mejor_peor_ug_m3` |
| Hiperparámetros de LightGBM y de HGB; 23 predictores del OLS; indicadoras hora (1 a 23) y mes (2 a 12) | `configuracion_etapa2_congelada.json` | `modelo_principal.hiperparametros`; `contraste_hgb.hiperparametros`; `modelo_estadistico.predictores_numericos`, `.indicadoras` |
| ACI α = 0,10, γ = 0,005, k = 2 y 3 | `configuracion_etapa2_congelada.json` | `intervalos.*` |
| Criterios C1 a C6 | `configuracion_etapa2_congelada.json` | `criterio_confirmatorio_2025.*`; `excedencia.*`; `intervalos.cobertura_aceptable` |
| Entrenamiento 2025 hasta 2024-12-29 23:00 | ídem | `particiones.entrenamiento_para_evaluar_2025` |
| Tabla 3.14 (filas de entrenamiento 33.920 y 33.990; horas 8.760, 8.590/8.535, pareadas) | `reports/auditoria/entrenamiento_final_y_horas_evaluadas_prueba_2025.csv` | `ENTRENAMIENTO_FILAS`, `PRUEBA_HORAS`, `PRUEBA_CON_OBJETIVO`, `PRUEBA_PAREADAS` |
| Tabla 3.14 (días válidos evaluados 349, 343, 347, 344; eventos 15 y 25) | `reports/auditoria/eventos_15_y_25_por_estacion_horizonte_prueba_2025.csv` | `DIAS_VALIDOS`, `EVENTOS_15`, `EVENTOS_25` |
| 356 y 353 días válidos de 2025; 143 y 96 días sobre 15 | `reports/auditoria/dias_superan_15ugm3_estacion_anio.csv` | `DIAS_VALIDOS`, `DIAS_SUPERAN` (2025) |
| Entrenamiento final desde 2021-01-01 07:00 (Belisario) y 10:00 (Centro) hasta 2024-12-29 23:00; límite exclusivo 2024-12-30 00:00 | `reports/auditoria/resultado_evaluacion_2025.json` | `entrenamiento_final.desde`, `.hasta_maximo`, `.limite_exclusivo`, `.hueco_horas` |
| Siete huellas verificadas y coincidentes; una lectura de 2025 y ninguna ejecución anterior; fecha 12-nov-2026 | `resultado_evaluacion_2025.json`; `reports/auditoria/bitacora_lectura_prueba_2025.json` | `hashes_sello_verificados.*.coincide`; `lecturas_de_2025_registradas_en_la_bitacora`, `ejecuciones_anteriores_en_la_bitacora`; `fecha_hora_ejecucion` |
| Parámetros congelados leídos (X, Z, hiperparámetros, ACI, corte, niveles, 18 h, remuestreo) | `resultado_evaluacion_2025.json` | `parametros_congelados_leidos.*` |
| Prototipo de consulta (1.383 días válidos de 1.460; 96 predicciones reproducidas) | `reports/auditoria/probabilidades_diarias_excedencia_prueba_2025.csv`; `prototipo/demo_reproduccion_dia.py` | Ver `cambios_objetivo6_prototipo.md` |
| Referencias a tablas de validación movidas al capítulo 4 | Ver apéndice del capítulo 4 | Tablas 4.2 a 4.7 |

### B. Cifras de la 3ra versión que no coinciden con los archivos o se retiraron

- "97,1 % en Belisario y 97,2 % en Centro" se sustituye por 97,11 % y 97,15 % (`disponibilidad_estacion.csv`).
- "Faltan cerca de 2,9 % de los registros": el archivo da 2,87 % faltante (100 − 97,13), por lo que se retiró la frase y se presenta la cobertura.
- "Siete variables meteorológicas con al menos 80 % de horas válidas": el archivo no contiene ese criterio; se sustituyó por el rango de cobertura (97,87 % a 98,76 %).
- "45,2 % y 41,0 %" (2021–2025) y "3,0 % y 2,3 %": se reemplazan por los totales 2021–2024 (46,5 %, 44,5 %, 3,5 %, 2,8 %); los primeros constan en la salida del notebook (sección 36, punto 10) y se reproducen sumando `dias_superan_15ugm3_estacion_anio.csv`.
- "Ningún promedio diario superó 50 µg/m³": confirmada con el cálculo de `pm25_promedio_diario_maximo_y_percentil98_derivado.csv` (máximos 34,1 y 43,1 µg/m³; ningún día con promedio ≥ 50).
- "Máximo teórico aproximadamente de 88.000 observaciones": se sustituye por 87.648 (exacto).
- "NO2 de Centro baja a 68,1 % en 2025": se unifica en 68,06 %.
