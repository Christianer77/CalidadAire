<!-- BORRADOR 4ta versión. Capítulo 4: resultados de la validación 2022–2024 y de la evaluación única de 2025 (ejecutada el 12-nov-2026). Las rutas de las figuras constan solo en los comentarios HTML. El apéndice "Trazabilidad de cifras" no va al documento final. -->

# CAPÍTULO 4: ANÁLISIS DE RESULTADOS

Este capítulo interpreta las variables del modelo (apartado 4.1) y analiza los resultados de la validación cronológica 2022–2024 y de la evaluación única de 2025 frente a los criterios fijados antes de abrir ese año (apartado 4.2). El procedimiento de la evaluación se describe en el apartado 3.6. Todas las cifras de 2025 proceden de una única ejecución, y los resultados se reportan cualquiera sea su signo.

## 4.1 Interpretación de variables

La importancia por permutación se calculó con el procedimiento descrito en el apartado 3.5. La Tabla 4.1 recoge las once variables que ocupan los diez primeros lugares en alguno de los dos horizontes, con el promedio y el rango entre años, y la Figura 4.1 muestra las quince de mayor importancia por horizonte.

**Tabla 4.1**

*Importancia por permutación de LightGBM operativo, validación 2022–2024 (aumento del MAE al barajar la variable, µg/m³)*

| Variable | Familia | D+1 promedio | D+1 rango entre años | D+2 promedio | D+2 rango entre años |
|---|---|---|---|---|---|
| `HORA_DIA` | Calendario | 0,260 | 0,167 a 0,364 | 0,320 | 0,221 a 0,444 |
| `RS_ULT_DIA_MISMA_HORA` | Meteorología rezagada | 0,177 | 0,061 a 0,302 | 0,141 | 0,040 a 0,245 |
| `DIA_SEMANA` | Calendario | 0,140 | 0,116 a 0,174 | 0,148 | 0,109 a 0,198 |
| `MES` | Calendario | 0,122 | 0,083 a 0,171 | 0,126 | 0,112 a 0,146 |
| `PM_MEDIA_7D` | PM2.5 rezagado | 0,102 | −0,004 a 0,207 | 0,163 | −0,017 a 0,300 |
| `PM_MEDIA_ULT_DIA` | PM2.5 rezagado | 0,086 | 0,027 a 0,124 | 0,026 | 0,005 a 0,063 |
| `PM_ULT_DIA_MISMA_HORA` | PM2.5 rezagado | 0,073 | 0,005 a 0,132 | 0,041 | 0,008 a 0,067 |
| `PM_HACE_7D_MISMA_HORA` | PM2.5 rezagado | 0,054 | 0,037 a 0,073 | 0,034 | 0,010 a 0,048 |
| `HUM_ULT_DIA_MISMA_HORA` | Meteorología rezagada | 0,034 | 0,023 a 0,041 | 0,008 | 0,005 a 0,012 |
| `TMP_MEDIA_ULT_DIA` | Meteorología rezagada | 0,023 | 0,014 a 0,031 | 0,014 | 0,004 a 0,022 |
| `PM_PEN_DIA_MISMA_HORA` | PM2.5 rezagado | 0,016 | 0,000 a 0,030 | 0,028 | 0,021 a 0,039 |

*Nota.* El rango es el mínimo y el máximo del aumento del MAE entre los tres años de validación. Las variables restantes tienen un aumento promedio menor que 0,015 µg/m³ en D+1 y menor que 0,014 en D+2. Elaboración propia.

<!-- figura: reports/figures/g07_importancia_permutacion_lightgbm.png -->
**Figura 4.1.** Importancia por permutación de LightGBM operativo, validación 2022–2024: aumento del MAE al barajar cada variable (las 15 de mayor importancia por horizonte). *Nota.* Elaboración propia.

**Familias de variables.** Tres lecturas se desprenden de la Tabla 4.1.

1. *El calendario tiene el mayor peso.* La hora del día es la variable de mayor importancia en los dos horizontes (0,260 y 0,320 µg/m³), y el día de la semana y el mes ocupan lugares altos. El ciclo diario y estacional del PM2.5 es, por tanto, una fuente principal de información del modelo. Esto es coherente con que la climatología, que usa solo mes y hora, sea una línea base exigente (apartado 4.2). El día de la semana, en cambio, no forma parte de la climatología.
2. *La memoria reciente del PM2.5 pesa menos al alejarse el horizonte, con una excepción.* El promedio del último día pasa de 0,086 en D+1 a 0,026 en D+2, y el valor de la misma hora del último día pasa de 0,073 a 0,041. El promedio de los siete días anteriores sube de 0,102 a 0,163, pero su rango entre años es amplio y llega a ser ligeramente negativo en uno de ellos (−0,004 y −0,017), de modo que su importancia no es estable.
3. *La meteorología rezagada aporta poco, salvo una variable.* Solo la radiación solar a la misma hora del último día (0,177 y 0,141) alcanza un peso comparable al de las variables de calendario. Las restantes variables meteorológicas tienen aumentos de 0,034 o menos. En D+2, siete variables meteorológicas tienen un aumento promedio ligeramente negativo (entre −0,0002 y −0,007), es decir, barajarlas no empeora el MAE.

**Lectura física prudente.** La importancia por permutación describe la dependencia del modelo y no una causa física. Con esa salvedad, el peso de la radiación solar de la víspera a la misma hora puede reflejar condiciones de insolación y nubosidad del día anterior, que se relacionan con la estabilidad de la atmósfera y con la acumulación de contaminantes. Dos precauciones limitan esta lectura. La primera es que la radiación a una hora fija está fuertemente ligada a la hora del día y a la estación del año, de modo que parte de su importancia puede compartirse con variables de calendario; la permutación de una variable correlacionada con otras tiende a repartir o a subestimar la importancia. La segunda es que la radiación solar fue la variable con más invalidaciones por QA/QC (738 de 1.077, concentradas entre las 8 y las 16 horas; Figura 3.6), y el patrón de valores faltantes al mediodía podría contribuir a su importancia; esto no se examinó. La baja importancia de la humedad y del viento rezagados no contradice los estudios de causalidad en Quito, como el de Rybarczyk et al. (2025a), que hallaron una relación entre PM2.5 y humedad cambiante en el tiempo: una relación causal entre variables y la utilidad de una lectura rezagada para pronosticar son nociones distintas.

**Qué aporta la meteorología de la hora pronosticada.** La Tabla 4.1 describe el modelo operativo, que no conoce la meteorología de la hora que pronostica. El aporte de esa información se mide por la diferencia de MAE entre el escenario diagnóstico y el operativo (apartado 4.2): en 2025, 0,700 µg/m³ en D+1 y 0,760 µg/m³ en D+2 (Tabla 4.14). Esa diferencia es mayor que la que separa al modelo operativo de la climatología (6,385 frente a 5,901 µg/m³ en D+1; Tabla 4.9). Como el escenario diagnóstico usa meteorología observada, equivale a un pronóstico meteorológico perfecto y marca una cota superior de lo que aportaría un pronóstico real, que tendría error. No se calculó la importancia por permutación del modelo diagnóstico ni se realizó un ejercicio de ablación por familias, de modo que el aporte conjunto de la meteorología rezagada del modelo operativo no se midió de forma directa.

## 4.2 Análisis de resultados

El apartado presenta primero los resultados de la validación 2022–2024, con los que se fijaron los márgenes X y Z y se configuró el modelo, y después los de la evaluación única de 2025 frente a los criterios fijados antes de abrirla (Tabla 3.13). La Tabla 4.8 resume esos criterios y su veredicto. Las secciones de 2025 desarrollan cada criterio y presentan, además, comparaciones que no formaban parte de ellos; estas se señalan como exploratorias.

### Resultados de la validación 2022–2024

**Mejora del MAE frente a la persistencia y la climatología.** Las Tablas 4.2 y 4.3 presentan, por año y horizonte, la mejora del MAE de los modelos frente a la persistencia y de LightGBM frente a la climatología, en promedio de las dos estaciones, con el percentil 10 del remuestreo por bloques. El peor percentil 10 frente a la persistencia fue 17,64 % con HGB y 17,86 % con LightGBM, ambos en D+1 de 2024, por lo que X = 15 %. Frente a la climatología, el MAE puntual de LightGBM fue menor en los seis pares, pero el percentil 10 del par D+2 de 2022 fue −0,59 %, por lo que Z = 0 % (apartado 3.4). La Figura 4.2 muestra los percentiles 10 frente a los márgenes fijados.

**Tabla 4.2**

*Mejora del MAE frente a la persistencia, validación 2022–2024 (promedio de estaciones)*

| Horizonte | Año | MAE persistencia | MAE HGB | Mejora HGB (%) | Percentil 10 HGB (%) | Mejora LightGBM (%) | Percentil 10 LightGBM (%) |
|---|---|---|---|---|---|---|---|
| D+1 | 2022 | 9,08 | 7,11 | 21,74 | 20,24 | 21,97 | 20,25 |
| D+1 | 2023 | 8,91 | 6,82 | 23,48 | 22,62 | 23,59 | 22,71 |
| D+1 | 2024 | 8,79 | 7,03 | 19,93 | **17,64** | 20,09 | 17,86 |
| D+2 | 2022 | 9,42 | 7,22 | 23,33 | 21,29 | 24,17 | 22,12 |
| D+2 | 2023 | 9,18 | 6,97 | 24,00 | 22,69 | 24,16 | 22,79 |
| D+2 | 2024 | 9,19 | 7,19 | 21,79 | 19,46 | 22,00 | 19,73 |

*Nota.* HGB: HistGradientBoosting. Peor percentil 10: 17,64 % (HGB, con el que se fijó X = 15 %) y 17,86 % (LightGBM). Elaboración propia con los resultados de validación.

**Tabla 4.3**

*Mejora del MAE de LightGBM frente a la climatología, validación 2022–2024 (promedio de estaciones)*

| Horizonte | Año | MAE LightGBM | MAE climatología | Mejora (%) | Percentil 10 (%) |
|---|---|---|---|---|---|
| D+1 | 2022 | 7,0839 | 7,1861 | 1,42 | 0,33 |
| D+1 | 2023 | 6,8099 | 7,2030 | 5,46 | 3,95 |
| D+1 | 2024 | 7,0203 | 7,2951 | 3,77 | 2,74 |
| D+2 | 2022 | 7,1416 | 7,1733 | 0,44 | **−0,59** |
| D+2 | 2023 | 6,9590 | 7,1982 | 3,32 | 2,12 |
| D+2 | 2024 | 7,1682 | 7,2962 | 1,75 | 0,53 |

*Nota.* Candidato antes de redondear: −0,5901 %; Z = 0 %. Elaboración propia con los resultados de validación.

<!-- figura: reports/figures/g09_mejora_p10_persistencia_climatologia.png -->
**Figura 4.2.** Percentil 10 de la mejora del MAE de LightGBM operativo frente a la persistencia (X = 15 %) y a la climatología (Z = 0 %), por año de validación y horizonte. *Nota.* Elaboración propia con los resultados de validación.

**Comparación de métodos.** La Tabla 4.4 compara el MAE y el RMSE de los métodos, en promedio de las dos estaciones (Figura 4.3). En los seis pares año–horizonte, LightGBM operativo tiene un MAE menor que el de la persistencia y menor que el de la climatología. Frente al contraste HGB las diferencias no superan 0,08 µg/m³. Frente al modelo estadístico, LightGBM tiene menor MAE en cuatro de los seis pares y mayor en los dos de 2024 (por 0,05 µg/m³ en D+1 y 0,04 µg/m³ en D+2), por lo que la ventaja del algoritmo sobre la regresión lineal es pequeña y no uniforme. El promedio de los seis casos es 7,031 µg/m³ para LightGBM (7,0305 con cuatro decimales, Tabla 3.12), 7,225 para la climatología, 7,077 para el modelo estadístico y 9,093 para la persistencia. El escenario diagnóstico es el de menor error en todos los casos, lo que es esperable porque usa información no disponible al emitir.

**Tabla 4.4**

*MAE y RMSE por método, validación 2022–2024 (µg/m³, promedio de estaciones)*

| Horizonte | Año | Métrica | Persistencia | Climatología | Modelo estadístico | HGB | LightGBM operativo | LightGBM diagnóstico |
|---|---|---|---|---|---|---|---|---|
| D+1 | 2022 | MAE | 9,08 | 7,19 | 7,20 | 7,11 | 7,08 | 6,39 |
| D+1 | 2022 | RMSE | 11,876 | 9,495 | 9,531 | 9,433 | 9,413 | 8,700 |
| D+1 | 2023 | MAE | 8,91 | 7,20 | 6,87 | 6,82 | 6,81 | 6,09 |
| D+1 | 2023 | RMSE | 11,995 | 9,407 | 9,009 | 9,067 | 9,019 | 8,382 |
| D+1 | 2024 | MAE | 8,79 | 7,30 | 6,97 | 7,03 | 7,02 | 6,26 |
| D+1 | 2024 | RMSE | 11,606 | 9,515 | 9,046 | 9,232 | 9,221 | 8,444 |
| D+2 | 2022 | MAE | 9,42 | 7,17 | 7,28 | 7,22 | 7,14 | 6,51 |
| D+2 | 2022 | RMSE | 12,247 | 9,475 | 9,612 | 9,568 | 9,460 | 8,810 |
| D+2 | 2023 | MAE | 9,18 | 7,20 | 7,01 | 6,97 | 6,96 | 6,12 |
| D+2 | 2023 | RMSE | 12,292 | 9,404 | 9,131 | 9,200 | 9,176 | 8,411 |
| D+2 | 2024 | MAE | 9,19 | 7,30 | 7,13 | 7,19 | 7,17 | 6,38 |
| D+2 | 2024 | RMSE | 12,097 | 9,513 | 9,240 | 9,390 | 9,371 | 8,617 |

*Nota.* Elaboración propia con los resultados de validación.

<!-- figura: reports/figures/g13_mae_por_metodo_validacion.png -->
**Figura 4.3.** MAE por método, año de validación y horizonte, 2022–2024 (promedio de las estaciones). *Nota.* Elaboración propia con los resultados de validación.

**Pérdida entre el escenario diagnóstico y el operativo.** La pérdida de desempeño se mide como la diferencia de MAE entre el modelo operativo y el diagnóstico. En la validación, la pérdida promedio de los seis casos es de 0,738 µg/m³ y varía entre 0,631 y 0,836 µg/m³ según el año y el horizonte (Tabla 4.5; Figura 4.4).

**Tabla 4.5**

*Pérdida de MAE del escenario diagnóstico al operativo, validación 2022–2024 (promedio de estaciones)*

| Horizonte | Año | MAE operativo | MAE diagnóstico | Pérdida (µg/m³) | Pérdida (% del diagnóstico) |
|---|---|---|---|---|---|
| D+1 | 2022 | 7,0839 | 6,3943 | 0,6896 | 10,78 |
| D+1 | 2023 | 6,8099 | 6,0903 | 0,7196 | 11,82 |
| D+1 | 2024 | 7,0203 | 6,2629 | 0,7575 | 12,09 |
| D+2 | 2022 | 7,1416 | 6,5105 | 0,6311 | 9,69 |
| D+2 | 2023 | 6,9590 | 6,1230 | 0,8360 | 13,65 |
| D+2 | 2024 | 7,1682 | 6,3758 | 0,7924 | 12,43 |

*Nota.* Elaboración propia con los resultados de validación.

<!-- figura: reports/figures/g08_diagnostico_vs_operativo.png -->
**Figura 4.4.** MAE de los escenarios operativo y diagnóstico de LightGBM frente a la persistencia y la climatología, validación 2022–2024. *Nota.* Elaboración propia con los resultados de validación.

**Intervalos del 90 %.** En la validación de 2023 y 2024, la cobertura agrupada del intervalo del 90 % fue de 90,4 % en D+1 y de 90,3 % en D+2, dentro del rango aceptable de 85 % a 95 %, con una amplitud media de unos 27 µg/m³ (Tabla 4.6; Figuras 4.5 y 4.6). En 2024 la cobertura promedio fue algo menor que en 2023 (89,5 % frente a 91,3 % en D+1), lo que ilustra la variación entre años. El método estático (conforme dividido sin ajuste adaptativo) da coberturas agrupadas casi idénticas.

**Tabla 4.6**

*Cobertura y amplitud del intervalo del 90 %, validación 2023–2024 (promedio de estaciones)*

| Horizonte | Período | Cobertura ACI (%) | Amplitud media ACI (µg/m³) | Cobertura estático (%) | Amplitud media estático (µg/m³) |
|---|---|---|---|---|---|
| D+1 | 2023 | 91,3 | 27,46 | 91,3 | 27,68 |
| D+1 | 2024 | 89,5 | 26,75 | 89,3 | 26,53 |
| D+1 | 2023–2024 agrupados | 90,4 | 27,12 | 90,4 | 27,12 |
| D+2 | 2023 | 91,1 | 27,72 | 91,2 | 27,64 |
| D+2 | 2024 | 89,5 | 26,93 | 89,3 | 26,74 |
| D+2 | 2023–2024 agrupados | 90,3 | 27,34 | 90,3 | 27,21 |

*Nota.* El pliegue 2022 no tiene intervalos. Elaboración propia con los resultados de validación.

<!-- figura: reports/figures/g10_cobertura_intervalos_90.png -->
**Figura 4.5.** Cobertura empírica del intervalo del 90 % por año, estación y horizonte, validación 2023–2024 (ACI y conforme dividido). *Nota.* Elaboración propia con los resultados de validación.

<!-- figura: reports/figures/g11_ejemplo_intervalo_aci.png -->
**Figura 4.6.** Ejemplo de intervalo ACI del 90 % a D+1: Belisario, octubre de 2024 (validación), con PM2.5 observado y predicción de LightGBM. *Nota.* Elaboración propia con las predicciones de validación.

**Excedencia de 15 y 25 µg/m³.** La Tabla 4.7 presenta los resultados de 2023 y 2024 agrupados (Figura 4.7). Para el nivel de 15 µg/m³, el modelo mejora al Brier de la climatología en D+1 (BSS de 0,078, con intervalo que excluye 0). En D+2 el BSS es de 0,037, con un intervalo que incluye 0. El F1 del modelo supera al de la persistencia en ambos horizontes. Para el nivel de 25 µg/m³, con 50 y 51 eventos agrupados, la alerta con corte 0,5 se emite una vez en D+1 y ninguna en D+2, por lo que precisión, exhaustividad y F1 no están definidos. El BSS frente a la climatología es negativo en ambos horizontes (−0,025 y −0,058) con intervalos que incluyen 0, de modo que no hay evidencia de mejora frente a la climatología; frente a la persistencia diaria el BSS es positivo. El nivel de 25 µg/m³ se informa de forma descriptiva, sin criterio de aprobación.

**Tabla 4.7**

*Excedencia de 15 y 25 µg/m³, validación 2023–2024 agrupados (ambas estaciones)*

| Nivel (µg/m³) | Horizonte | Días válidos | Eventos | Alertas | Brier modelo | Brier climatología | Brier persistencia | BSS vs. climatología [IC] | BSS vs. persistencia [IC] | F1 modelo [IC] | F1 persistencia [IC] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 | D+1 | 1.332 | 638 | 849 | 0,2344 | 0,25411 | 0,37353 | 0,078 [0,010; 0,144] | 0,372 [0,312; 0,420] | 0,668 [0,630; 0,704] | 0,610 [0,564; 0,657] |
| 15 | D+2 | 1.327 | 638 | 865 | 0,24522 | 0,25461 | 0,41486 | 0,037 [−0,036; 0,105] | 0,409 [0,351; 0,457] | 0,649 [0,607; 0,691] | 0,567 [0,524; 0,615] |
| 25 | D+1 | 1.332 | 50 | 1 | 0,03749 | 0,03657 | 0,05565 | −0,025 [−0,128; 0,027] | 0,326 [0,211; 0,432] | No definido | No definido |
| 25 | D+2 | 1.327 | 51 | 0 | 0,03952 | 0,03735 | 0,05446 | −0,058 [−0,181; 0,008] | 0,274 [0,153; 0,386] | No definido | No definido |

*Nota.* IC: intervalo bootstrap del 90 % por bloques de 7 días. Precisión y exhaustividad del modelo en 15 µg/m³: 0,585 y 0,779 (D+1) y 0,564 y 0,765 (D+2). Los eventos corresponden a los días válidos que además tienen al menos 18 horas de persistencia, por lo que no coinciden exactamente con la Tabla 3.5. Elaboración propia con los resultados de validación.

<!-- figura: reports/figures/g12_brier_skill_score_excedencia.png -->
**Figura 4.7.** Puntaje de habilidad de Brier de la probabilidad de excedencia de 15 y 25 µg/m³ frente a la climatología y a la persistencia, 2023–2024 agrupados, con intervalo bootstrap del 90 %. *Nota.* Elaboración propia con los resultados de validación.

### Criterios de la evaluación de 2025 y veredicto

La Tabla 4.8 resume los criterios de la evaluación de 2025 y su resultado.

**Tabla 4.8**

*Criterios de la evaluación de 2025 y veredicto*

| Criterio | Regla | Resultado en 2025 | Veredicto |
|---|---|---|---|
| C1. Hipótesis (a) | Mejora del MAE ≥ 15 % frente a la persistencia, en cada horizonte | 25,36 % (D+1) y 25,55 % (D+2) | Se cumple |
| C2. Hipótesis (b) | MAE no mayor que el de la climatología (Z = 0 %), en cada horizonte | 7,58 % (D+1) y 5,62 % (D+2) de mejora | Se cumple, con efecto pequeño |
| C3. Objetivo 3 | Ninguna estación peor que la persistencia | Mejoras de 25,06 % a 25,95 % por estación; frente a la climatología, de 2,66 % a 9,96 % | Se cumple |
| C4. Objetivo 4 | Cobertura del intervalo del 90 % entre 85 % y 95 % por estación y horizonte | De 91,87 % a 93,23 %; amplitud media de 23,54 a 25,78 µg/m³ | Se cumple |
| C5. Objetivo 5, nivel de 15 µg/m³ | F1 mayor que el de la persistencia; BSS mayor que 0 con intervalo que excluya 0 | F1 mayor que el de la persistencia en las cuatro combinaciones de estación y horizonte, pero sin ventaja clara frente a la alerta climatológica; BSS con intervalo sin 0 solo en D+1 | Se cumple parcialmente |
| C6. Objetivo 5, nivel de 25 µg/m³ | Descriptivo, sin F1 ni criterio de aprobación | 6 eventos por horizonte; BSS negativo con intervalo que incluye 0 | No concluyente |

*Nota.* Elaboración propia con los resultados de la evaluación de 2025.

### Desempeño en 2025 por método, horizonte y estación

Las Tablas 4.9 y 4.10 presentan el MAE y el RMSE de cada método en 2025, por estación y en promedio de las dos. Todos los métodos se evalúan en las mismas horas (Tabla 3.14). La Figura 4.8 resume los MAE.

**Tabla 4.9**

*MAE y RMSE de 2025 por método y estación, D+1 (µg/m³)*

| Método | MAE Belisario | MAE Centro | MAE promedio | RMSE Belisario | RMSE Centro | RMSE promedio |
|---|---|---|---|---|---|---|
| Persistencia | 8,321 | 7,490 | 7,906 | 10,928 | 9,798 | 10,363 |
| Climatología | 6,589 | 6,181 | 6,385 | 8,305 | 7,674 | 7,989 |
| Modelo estadístico (regresión lineal) | 6,415 | 5,856 | 6,136 | 8,128 | 7,359 | 7,744 |
| HGB (contraste) | 6,226 | 5,573 | 5,900 | 8,023 | 7,123 | 7,573 |
| LightGBM operativo (principal) | 6,236 | 5,565 | 5,901 | 8,033 | 7,109 | 7,571 |
| LightGBM diagnóstico (no operativo) | 5,526 | 4,876 | 5,201 | 7,287 | 6,363 | 6,825 |

*Nota.* Horas evaluadas: 8.446 en Belisario, 8.340 en Centro y 16.786 en el promedio. Elaboración propia con los resultados de la evaluación de 2025.

**Tabla 4.10**

*MAE y RMSE de 2025 por método y estación, D+2 (µg/m³)*

| Método | MAE Belisario | MAE Centro | MAE promedio | RMSE Belisario | RMSE Centro | RMSE promedio |
|---|---|---|---|---|---|---|
| Persistencia | 8,557 | 7,591 | 8,074 | 11,138 | 9,941 | 10,539 |
| Climatología | 6,576 | 6,163 | 6,370 | 8,291 | 7,659 | 7,975 |
| Modelo estadístico (regresión lineal) | 6,476 | 5,907 | 6,192 | 8,211 | 7,422 | 7,816 |
| HGB (contraste) | 6,400 | 5,611 | 6,006 | 8,224 | 7,159 | 7,692 |
| LightGBM operativo (principal) | 6,402 | 5,621 | 6,012 | 8,224 | 7,160 | 7,692 |
| LightGBM diagnóstico (no operativo) | 5,582 | 4,922 | 5,252 | 7,373 | 6,435 | 6,904 |

*Nota.* Horas evaluadas: 8.420 en Belisario, 8.378 en Centro y 16.798 en el promedio. Elaboración propia con los resultados de la evaluación de 2025.

<!-- figura: reports/figures/g14_mae_por_metodo_prueba_2025.png -->
**Figura 4.8.** MAE por método, horizonte y estación en la prueba de 2025. *Nota.* Los paneles corresponden a D+1 y D+2; las barras muestran Belisario, Centro y el promedio. Elaboración propia con los resultados de la evaluación de 2025.

El orden de los métodos es el mismo en los dos horizontes y en las dos estaciones, salvo entre HGB y LightGBM operativo, que alternan: la persistencia tiene el mayor error, seguida de la climatología, el modelo estadístico y los dos modelos de *gradient boosting*, y el escenario diagnóstico tiene el menor. El RMSE reproduce ese orden. Belisario presenta errores mayores que Centro en todos los métodos, lo que concuerda con su mayor frecuencia de días sobre 15 µg/m³ (Tabla 4.20). Entre HGB y LightGBM operativo las diferencias son inferiores a 0,01 µg/m³ en el MAE promedio (5,900 y 5,901 en D+1; 6,006 y 6,012 en D+2), y por estación no tienen un signo constante: HGB es ligeramente mejor en Belisario en D+1 y LightGBM en Centro. El MAE y el RMSE de validación constan en la Tabla 4.4.

### Contraste de la hipótesis

La hipótesis exige dos condiciones simultáneas en cada horizonte, evaluadas con el MAE promedio de Belisario y Centro: una mejora de al menos 15 % frente a la persistencia (C1) y un MAE no mayor que el de la climatología (C2). Ambas se cumplen en los dos horizontes (Tabla 4.11). Los criterios C1 y C2 se fijaron el 12 de noviembre de 2026 y las reglas no se modificaron después.

**Tabla 4.11**

*Contraste de la hipótesis en 2025 (LightGBM operativo, promedio de Belisario y Centro)*

| Horizonte | MAE modelo | MAE persistencia | MAE climatología | Mejora frente a la persistencia (%) | Percentil 10 (%) | Mejora frente a la climatología (%) | Percentil 10 (%) | Veredicto |
|---|---|---|---|---|---|---|---|---|
| D+1 | 5,901 | 7,906 | 6,385 | 25,36 | 24,01 | 7,58 | 6,09 | Se cumple |
| D+2 | 6,012 | 8,074 | 6,370 | 25,55 | 24,06 | 5,62 | 4,14 | Se cumple |

*Nota.* X = 15 % y Z = 0 %. El percentil 10 proviene del remuestreo por bloques de 7 días y es un dato descriptivo que no decide el criterio. Elaboración propia con los resultados de la evaluación de 2025.

El criterio C1 se cumple con holgura: la mejora puntual (25,36 % y 25,55 %) y su percentil 10 (24,01 % y 24,06 %) superan el margen X de 15 %. El criterio C2 se cumple en el sentido en que se formuló. Como Z = 0 %, la regla exige que el modelo no sea peor que la climatología y no que la supere con un margen. La mejora puntual es positiva y los dos percentiles 10 también lo son (6,09 % y 4,14 %), pero el tamaño del efecto es pequeño, como se analiza más adelante.

La hipótesis solo se considera sustentada si C1 y C2 se cumplen a la vez en los dos horizontes (apartado 3.6), y esa condición se satisface. En esta prueba, un modelo de *gradient boosting* con los predictores operativos reduce el MAE más de 15 % frente a la persistencia y no es peor que la climatología. El alcance de este resultado está acotado a dos estaciones y a un solo año de prueba, con las limitaciones del último apartado.

El criterio C3 del objetivo 3 pide que ninguna estación quede peor que la persistencia. Se cumple en las cuatro combinaciones de estación y horizonte (Tabla 4.12). Frente a la climatología, que no tiene criterio de aprobación por estación, todas las diferencias son positivas, pero la de Belisario en D+2 es de solo 2,66 %.

**Tabla 4.12**

*Mejora del MAE de LightGBM operativo por estación, 2025 (%)*

| Horizonte | Estación | Frente a la persistencia | Frente a la climatología |
|---|---|---|---|
| D+1 | Belisario | 25,06 | 5,35 |
| D+1 | Centro | 25,70 | 9,96 |
| D+2 | Belisario | 25,19 | 2,66 |
| D+2 | Centro | 25,95 | 8,79 |

*Nota.* Elaboración propia con los resultados de la evaluación de 2025.

### Lectura del tamaño del efecto

El cumplimiento de la hipótesis debe leerse junto con la magnitud de las diferencias, que es más modesta de lo que sugiere el veredicto.

*La persistencia es una referencia débil.* Una mejora de 25 % sobre la persistencia es holgada, pero la climatología, que no usa ningún dato reciente, ya reduce el MAE de la persistencia de 7,906 a 6,385 µg/m³ en D+1 y de 8,074 a 6,370 en D+2. La mejora sobre la persistencia incluye, por tanto, todo lo que la climatología ya logra. La comparación más exigente es la que se hace con la climatología.

*Frente a la climatología, la ganancia es pequeña.* El modelo reduce el MAE de 6,385 a 5,901 µg/m³ en D+1 (7,58 %) y de 6,370 a 6,012 en D+2 (5,62 %). En la validación 2022–2024 la mejora promedio fue de 3,55 % en D+1 y de 1,84 % en D+2, y el peor percentil 10 resultó negativo (−0,59 %, en D+2 de 2022), razón por la cual se fijó Z = 0 %. Los valores de 2025 superan el máximo observado en validación en ambos horizontes (5,46 % y 3,32 %; Tabla 4.21), de modo que no deben tomarse como estimación del efecto esperado en un año típico. Una lectura más cauta del efecto es la de la validación: reducciones promedio de 1,84 % a 3,55 % del MAE respecto de la climatología, con un caso en que el percentil 10 no se distingue de cero.

*El modelo lineal y HGB quedan cerca de LightGBM.* El MAE de HGB difiere del de LightGBM en menos de 0,01 µg/m³ y su mejora frente a la climatología es prácticamente la misma (Tabla 4.13). El modelo estadístico queda por detrás en 2025 (6,136 frente a 5,901 µg/m³ en D+1 y 6,192 frente a 6,012 en D+2), con mejoras de 3,91 % y 2,80 % sobre la climatología. En validación la distancia entre el modelo lineal y LightGBM era menor: LightGBM tuvo un MAE mayor que el lineal en 2024, por 0,05 µg/m³ en D+1 y 0,04 en D+2 (Tabla 4.4). Con estos datos, el algoritmo elegido aporta una ventaja pequeña sobre una regresión lineal con los mismos predictores y ninguna sobre HGB. No se aplicó una prueba de significancia a las diferencias entre modelos, de modo que la comparación es descriptiva.

**Tabla 4.13**

*Mejora del MAE de los modelos frente a la persistencia y la climatología, 2025 (promedio de estaciones, %)*

| Modelo | Horizonte | Frente a la persistencia | P10 | Frente a la climatología | P10 |
|---|---|---|---|---|---|
| LightGBM operativo | D+1 | 25,36 | 24,01 | 7,58 | 6,09 |
| LightGBM operativo | D+2 | 25,55 | 24,06 | 5,62 | 4,14 |
| HGB (contraste) | D+1 | 25,37 | 23,98 | 7,60 | 6,11 |
| HGB (contraste) | D+2 | 25,62 | 24,06 | 5,72 | 4,24 |
| Modelo estadístico | D+1 | 22,39 | 20,84 | 3,91 | 2,65 |
| Modelo estadístico | D+2 | 23,32 | 21,73 | 2,80 | 1,53 |

*Nota.* P10: percentil 10 del remuestreo por bloques de 7 días. Elaboración propia con los resultados de la evaluación de 2025.

*Interpretación.* Según la importancia por permutación (Tabla 4.1), que no equivale a una ablación, el calendario tiene el mayor peso en el modelo, y la climatología ya lo recoge en parte. La ventaja restante podría deberse al día de la semana, a la memoria reciente del PM2.5 y a la radiación solar de la víspera, que la climatología no usa; no se realizó un análisis de ablación que lo confirme.

### Pérdida entre el escenario diagnóstico y el operativo

El modelo diagnóstico, que usa la meteorología observada en la hora pronosticada, tiene un MAE menor que el operativo en las dos estaciones y los dos horizontes. La Tabla 4.14 mide esa diferencia.

**Tabla 4.14**

*Pérdida de MAE del escenario diagnóstico al operativo, 2025 (µg/m³)*

| Horizonte | Estación | MAE operativo | MAE diagnóstico | Pérdida | Pérdida (% del diagnóstico) |
|---|---|---|---|---|---|
| D+1 | Belisario | 6,236 | 5,526 | 0,710 | 12,86 |
| D+1 | Centro | 5,565 | 4,876 | 0,689 | 14,13 |
| D+1 | Promedio | 5,901 | 5,201 | 0,700 | 13,45 |
| D+2 | Belisario | 6,402 | 5,582 | 0,820 | 14,69 |
| D+2 | Centro | 5,621 | 4,922 | 0,699 | 14,21 |
| D+2 | Promedio | 6,012 | 5,252 | 0,760 | 14,47 |

*Nota.* En validación 2022–2024 la pérdida promedio fue de 0,722 µg/m³ en D+1 (rango de 0,690 a 0,757) y de 0,753 en D+2 (rango de 0,631 a 0,836). Elaboración propia con los resultados de validación y de la evaluación de 2025.

El costo de operar sin conocer la meteorología de la hora pronosticada es de 0,700 µg/m³ en D+1 y de 0,760 µg/m³ en D+2 en 2025, esto es, entre 13 % y 14 % del MAE del diagnóstico. En valores absolutos queda dentro del rango observado en validación, de modo que la medición es similar a la de los años anteriores. Expresada como porcentaje del MAE diagnóstico, la pérdida de D+2 (14,47 %) supera el máximo de validación (13,65 %; Tabla 4.5), porque el error del diagnóstico fue menor en 2025. La diferencia por estación es pequeña en D+1 y mayor en Belisario en D+2 (0,820 frente a 0,699 µg/m³).

En este estudio, el escenario diagnóstico sobrestimó lo que puede lograrse al emitir un pronóstico. Para el diagnóstico, el MAE promedio de 2025 es de 5,201 y 5,252 µg/m³; para el operativo, de 5,901 y 6,012. Esta diferencia es la magnitud definida en el primer vacío del apartado 2.1.

### Intervalos del 90 %

Los intervalos ACI, calibrados con los residuos del pliegue de 2024, tuvieron una cobertura de 92,45 % en D+1 y de 92,55 % en D+2 en el promedio de las estaciones, y de entre 91,87 % y 93,23 % por estación, todas dentro del rango de 85 % a 95 % (Tabla 4.15; Figuras 4.9 y 4.10). La amplitud media fue de 24,54 µg/m³ en D+1 y de 24,91 µg/m³ en D+2.

**Tabla 4.15**

*Cobertura y amplitud del intervalo del 90 % en 2025*

| Método | Horizonte | Estación | Cobertura (%) | Amplitud media (µg/m³) | Dentro de 85 a 95 % |
|---|---|---|---|---|---|
| ACI | D+1 | Belisario | 91,95 | 25,53 | Sí |
| ACI | D+1 | Centro | 92,95 | 23,54 | Sí |
| ACI | D+1 | Promedio | 92,45 | 24,54 | Sí |
| ACI | D+2 | Belisario | 91,87 | 25,78 | Sí |
| ACI | D+2 | Centro | 93,23 | 24,04 | Sí |
| ACI | D+2 | Promedio | 92,55 | 24,91 | Sí |
| Conforme dividido (estático) | D+1 | Belisario | 94,46 | 27,69 | Sí |
| Conforme dividido (estático) | D+1 | Centro | 95,22 | 25,40 | No |
| Conforme dividido (estático) | D+1 | Promedio | 94,84 | 26,55 | Sí |
| Conforme dividido (estático) | D+2 | Belisario | 94,05 | 27,67 | Sí |
| Conforme dividido (estático) | D+2 | Centro | 95,49 | 25,94 | No |
| Conforme dividido (estático) | D+2 | Promedio | 94,77 | 26,80 | Sí |

*Nota.* En validación 2023–2024 la cobertura agrupada del ACI fue de 90,4 % en D+1 y de 90,3 % en D+2, con amplitudes de 27,12 y 27,34 µg/m³ (Tabla 4.6). Elaboración propia con los resultados de la evaluación de 2025.

<!-- figura: reports/figures/g14_cobertura_intervalos_prueba_2025.png -->
**Figura 4.9.** Cobertura empírica del intervalo del 90 % en 2025 por horizonte y estación, con la cobertura del ACI en validación 2023–2024. *Nota.* Las barras muestran el ACI y el método conforme dividido; las líneas negras, la cobertura del ACI en validación; la banda verde, el rango de 85 % a 95 %. Elaboración propia con los resultados de la evaluación de 2025.

<!-- figura: reports/figures/g14_serie_con_intervalo_prueba_2025.png -->
**Figura 4.10.** Belisario, octubre de 2025 (prueba): PM2.5 observado, predicción de LightGBM a D+1 e intervalo ACI del 90 %. *Nota.* Elaboración propia con las predicciones horarias de 2025.

Los intervalos alcanzan una cobertura cercana al nivel nominal, con una sobrecobertura moderada: los resultados por estación se ubican entre 1,9 y 3,2 puntos por encima del 90 %, y la cobertura es mayor que la de validación (90,4 % y 90,3 %). La amplitud, en cambio, es menor que en validación. Una explicación coherente con los datos es que el ACI se calibró con los residuos de 2024, año de mayor error que 2025 (Tablas 4.4 y 4.21); no se contrastó con un análisis específico. El método estático cubre más (94,05 % a 95,49 %) con intervalos más anchos y excede el límite de 95 % en Centro, de modo que el ajuste adaptativo produce una cobertura más cercana a la nominal con intervalos más angostos. Los dos métodos cubren más que el nivel nominal, es decir, se equivocan en el sentido conservador.

Dos precauciones acompañan este resultado. La primera es que la amplitud es grande frente al nivel de interés: un intervalo de 24 a 25 µg/m³ de ancho para valores horarios, frente a un nivel de 15 µg/m³, comunica sobre todo que la incertidumbre es alta. En la Figura 4.10 el intervalo abarca un rango amplio y algunos picos horarios quedan por encima de su límite superior. La segunda es que la cobertura es un promedio sobre todas las horas; no se calculó la cobertura condicional a los días con concentraciones altas, que son los relevantes para una alerta. Estos intervalos son horarios y no equivalen a la incertidumbre del promedio diario, que se trata en el siguiente apartado.

### Excedencia del nivel de 15 µg/m³

Las Tablas 4.16 y 4.17 presentan el desempeño de la alerta (probabilidad mayor o igual que 0,5) y de la probabilidad para el nivel de 15 µg/m³. Los días evaluados son 692 en D+1 y 691 en D+2, con 232 y 231 días sobre el nivel.

**Tabla 4.16**

*Excedencia de 15 y 25 µg/m³ en 2025, dos estaciones agrupadas*

| Nivel | Horizonte | Días válidos | Eventos | Alertas | Brier modelo | Brier climatología | Brier persistencia | BSS frente a la climatología [IC] | BSS frente a la persistencia [IC] | F1 modelo [IC] | F1 persistencia [IC] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 | D+1 | 692 | 232 | 284 | 0,19841 | 0,21720 | 0,36090 | 0,086 [0,023; 0,161] | 0,450 [0,397; 0,511] | 0,581 [0,503; 0,657] | 0,464 [0,375; 0,548] |
| 15 | D+2 | 691 | 231 | 238 | 0,20841 | 0,21657 | 0,39775 | 0,038 [−0,022; 0,104] | 0,476 [0,418; 0,533] | 0,542 [0,459; 0,623] | 0,409 [0,320; 0,503] |
| 25 | D+1 | 692 | 6 | 1 | 0,01037 | 0,01012 | 0,01724 | −0,024 [−0,262; 0,133] | 0,399 [−0,011; 0,525] | No definido | No definido |
| 25 | D+2 | 691 | 6 | 1 | 0,01116 | 0,01015 | 0,01732 | −0,100 [−0,309; 0,031] | 0,355 [0,003; 0,490] | No definido | No definido |

*Nota.* IC: intervalo bootstrap del 90 % por bloques de 7 días. En 15 µg/m³, precisión y exhaustividad del modelo: 0,528 y 0,647 (D+1) y 0,534 y 0,550 (D+2). La proporción de remuestras en que el F1 del modelo superó al de la persistencia fue de 1,000 en D+1 y de 0,999 en D+2. Elaboración propia con los resultados de la evaluación de 2025.

**Tabla 4.17**

*Alerta de 15 µg/m³ en 2025 por estación y horizonte*

| Horizonte | Estación | Días válidos | Eventos | Precisión | Exhaustividad | F1 modelo | F1 persistencia | F1 climatología | Brier modelo | Brier climatología | BSS frente a la climatología |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D+1 | Belisario | 349 | 140 | 0,542 | 0,736 | 0,624 | 0,495 | 0,599 | 0,21649 | 0,22012 | 0,017 |
| D+1 | Centro | 343 | 92 | 0,500 | 0,511 | 0,505 | 0,417 | 0,498 | 0,18034 | 0,21428 | 0,158 |
| D+2 | Belisario | 347 | 140 | 0,563 | 0,643 | 0,600 | 0,443 | 0,603 | 0,22584 | 0,21970 | −0,028 |
| D+2 | Centro | 344 | 91 | 0,474 | 0,407 | 0,438 | 0,357 | 0,494 | 0,19099 | 0,21343 | 0,105 |

*Nota.* La columna de la climatología corresponde a una alerta emitida con la frecuencia climatológica de excedencia por estación y mes (corte 0,5). Esta comparación no formaba parte de los criterios. Elaboración propia con los resultados de la evaluación de 2025.

**F1 frente a la persistencia.** El criterio C5 se cumple en el F1: el del modelo supera al de la persistencia en las cuatro combinaciones de estación y horizonte (Tabla 4.17) y en el resultado agrupado (0,581 frente a 0,464 en D+1 y 0,542 frente a 0,409 en D+2). Los intervalos de ambos F1 se solapan; la comparación entre remuestras indica que el F1 del modelo fue mayor en la casi totalidad de ellas (1,000 y 0,999). Alrededor de la mitad de las alertas fueron falsas alarmas: la precisión agrupada es de 0,528 y 0,534. La exhaustividad es de 0,647 y 0,550, de modo que una parte importante de los días sobre el nivel no recibió alerta.

**BSS frente a la climatología.** En D+1 el BSS agrupado es de 0,086 y su intervalo, de 0,023 a 0,161, excluye 0: se afirma una mejora modesta del Brier frente a la climatología. En D+2 el BSS es de 0,038 y el intervalo, de −0,022 a 0,104, incluye 0: no se afirma mejora. Por estación, el BSS es positivo en tres de las cuatro combinaciones y negativo en Belisario D+2 (−0,028), donde el Brier del modelo es mayor que el de la climatología. Por esta razón el criterio C5 se cumple solo de forma parcial. El BSS frente a la persistencia es alto (0,450 y 0,476), pero la persistencia expresada como probabilidad 0 o 1 es una referencia muy débil para el Brier, de modo que ese valor no sustenta una conclusión sobre la calidad de la probabilidad.

**Alerta frente a la climatología: sin ventaja clara.** El F1 frente a la persistencia, que es la referencia más débil, no debe leerse como superioridad. Con las dos estaciones agrupadas, la alerta basada en la frecuencia climatológica obtiene un F1 de 0,555 en D+1 y de 0,556 en D+2; el modelo queda 0,026 por encima en D+1 (0,581) y 0,014 por debajo en D+2 (0,542). En validación 2023–2024 el F1 climatológico era de 0,459 y 0,457, frente a 0,668 y 0,649 del modelo: en 2025 la referencia climatológica subió alrededor de 0,10 y la ventaja del modelo desapareció. Estas cifras se calcularon a partir de las probabilidades diarias de cada período, con la alerta climatológica definida por la frecuencia climatológica de excedencia por estación y mes (corte 0,5), para los días válidos de las dos estaciones agrupados.

Por estación, el F1 del modelo es mayor en Belisario D+1 (0,624 frente a 0,599) y en Centro D+1 (0,505 frente a 0,498), prácticamente igual en Belisario D+2 (0,600 frente a 0,603) y menor en Centro D+2 (0,438 frente a 0,494). La referencia climatológica alerta con alta exhaustividad (de 0,703 a 0,721 según la estación y el horizonte), a costa de más falsas alarmas. Frente a esta referencia, el F1 del modelo no muestra una ventaja consistente.

**Fiabilidad de la probabilidad.** La Tabla 4.18 y la Figura 4.11 comparan la probabilidad pronosticada con la frecuencia observada. En todas las clases, en los dos horizontes, la frecuencia observada es menor que la probabilidad media pronosticada; la diferencia es mayor en las clases altas (en D+1, 0,901 pronosticada frente a 0,761 observada para la clase de 0,8 a 1,0; en D+2, 0,896 frente a 0,692). Las probabilidades de 2025 están, por tanto, sobrestimadas. Esto es coherente con que las correcciones se calcularon con los errores diarios de 2024, año con más días sobre 15 µg/m³ que 2025 (Tabla 4.20). La discriminación es moderada: la probabilidad media fue de 0,591 en los días con evento y de 0,396 en los días sin evento en D+1, y de 0,551 y 0,403 en D+2.

**Tabla 4.18**

*Fiabilidad de la probabilidad de superar 15 µg/m³ en 2025 (dos estaciones agrupadas)*

| Horizonte | Clase de probabilidad | Días | Probabilidad media pronosticada | Frecuencia observada |
|---|---|---|---|---|
| D+1 | 0,0 a 0,2 | 75 | 0,148 | 0,053 |
| D+1 | 0,2 a 0,4 | 231 | 0,301 | 0,177 |
| D+1 | 0,4 a 0,6 | 196 | 0,496 | 0,383 |
| D+1 | 0,6 a 0,8 | 144 | 0,695 | 0,535 |
| D+1 | 0,8 a 1,0 | 46 | 0,901 | 0,761 |
| D+2 | 0,0 a 0,2 | 52 | 0,158 | 0,058 |
| D+2 | 0,2 a 0,4 | 242 | 0,303 | 0,186 |
| D+2 | 0,4 a 0,6 | 231 | 0,477 | 0,403 |
| D+2 | 0,6 a 0,8 | 127 | 0,676 | 0,496 |
| D+2 | 0,8 a 1,0 | 39 | 0,896 | 0,692 |

*Nota.* Elaboración propia con los resultados de la evaluación de 2025.

<!-- figura: reports/figures/g14_curva_fiabilidad_15_prueba_2025.png -->
**Figura 4.11.** Fiabilidad de la probabilidad de superar 15 µg/m³ en 2025, por horizonte (el número indica los días de cada clase). *Nota.* La línea discontinua representa la fiabilidad perfecta. Elaboración propia con los resultados de la evaluación de 2025.

**Caída del F1 respecto de la validación.** En validación 2023–2024 el F1 del modelo fue de 0,668 (D+1) y 0,649 (D+2); en 2025 fue de 0,581 y 0,542. La exhaustividad bajó de 0,779 a 0,647 en D+1 y de 0,765 a 0,550 en D+2, y la precisión de 0,585 a 0,528 en D+1 y de 0,564 a 0,534 en D+2. El F1 de la persistencia también cayó (de 0,610 a 0,464 y de 0,567 a 0,409), por lo que el descenso puede deberse en parte a la menor frecuencia de eventos de 2025 y no solo al modelo, ya que el F1 depende de la frecuencia de eventos. La ventaja del modelo sobre la persistencia se mantiene. El criterio de F1 del objetivo 5 se cumple, con un F1 absoluto de 0,581 y 0,542 y alrededor de la mitad de las alertas falsas.

### Nivel de 25 µg/m³

El nivel de 25 µg/m³ se evalúa de forma descriptiva, sin F1 y sin criterio de aprobación. En 2025 hubo 6 días con evento por horizonte en las dos estaciones (5 en Belisario y 1 en Centro). El modelo emitió una alerta en cada horizonte: en D+1 fue una falsa alarma en Belisario, y en D+2 fue un acierto en Belisario. La Tabla 4.19 presenta el detalle por estación.

**Tabla 4.19**

*Nivel de 25 µg/m³ en 2025 por estación y horizonte*

| Horizonte | Estación | Días válidos | Eventos | Aciertos | Falsas alarmas | Omisiones | Brier modelo | Brier climatología | BSS frente a la climatología |
|---|---|---|---|---|---|---|---|---|---|
| D+1 | Belisario | 349 | 5 | 0 | 1 | 5 | 0,01548 | 0,01553 | 0,003 |
| D+1 | Centro | 343 | 1 | 0 | 0 | 1 | 0,00525 | 0,00472 | −0,114 |
| D+2 | Belisario | 347 | 5 | 1 | 0 | 4 | 0,01646 | 0,01560 | −0,055 |
| D+2 | Centro | 344 | 1 | 0 | 0 | 1 | 0,00586 | 0,00469 | −0,250 |

*Nota.* Elaboración propia con los resultados de la evaluación de 2025.

Con las dos estaciones agrupadas, el BSS frente a la climatología es de −0,024 en D+1 (intervalo de −0,262 a 0,133) y de −0,100 en D+2 (intervalo de −0,309 a 0,031) (Tabla 4.16). Ambos intervalos incluyen 0, de modo que no hay evidencia de mejora ni de empeoramiento frente a la climatología. Los valores son del mismo signo que en validación (−0,025 y −0,058; Tabla 4.7). El BSS frente a la persistencia es positivo, pero esa referencia es débil. Con 6 eventos, ningún resultado por estación permite una conclusión: en D+1 el modelo no detectó ninguno de los 6 eventos y en D+2 detectó uno y omitió cinco (Tabla 4.19). En consecuencia, el resultado en este nivel es no concluyente, y la prueba no permite afirmar que el modelo detecta los días de mayor concentración.

### Validación frente a prueba y frecuencia de excedencia de 2025

El año 2025 tuvo una frecuencia de días sobre 15 µg/m³ menor que la de 2022, 2023 y 2024 en las dos estaciones (Tabla 4.20). En Centro (27,2 %) fue cercana a la de 2021 (30,0 %) y es la menor de la serie; en Belisario (40,2 %) fue menor que en 2022–2024 y mayor que en 2021 (28,0 %). La frecuencia de días sobre 25 µg/m³ también fue baja. Esta diferencia condiciona la comparación entre validación y prueba; no se atribuye a una causa.

**Tabla 4.20**

*Días válidos sobre 15 y 25 µg/m³ por estación y año (%)*

| Estación | Indicador | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| Belisario | Sobre 15 µg/m³ | 28,0 | 58,0 | 47,9 | 52,7 | 40,2 |
| Belisario | Sobre 25 µg/m³ | 0,0 | 4,6 | 1,4 | 8,1 | 1,4 |
| Centro | Sobre 15 µg/m³ | 30,0 | 55,8 | 46,8 | 45,7 | 27,2 |
| Centro | Sobre 25 µg/m³ | 0,0 | 4,6 | 1,7 | 5,0 | 0,3 |

*Nota.* Días válidos de 2025: 356 en Belisario (143 sobre 15 y 5 sobre 25) y 353 en Centro (96 sobre 15 y 1 sobre 25). Elaboración propia con datos de la REMMAQ.

La Tabla 4.21 compara cada indicador entre la validación (promedio de los tres años y rango) y 2025, y la Figura 4.12 muestra los MAE.

**Tabla 4.21**

*Validación 2022–2024 frente a prueba 2025 (promedio de estaciones)*

| Indicador | Horizonte | Validación (promedio) | Validación (rango) | 2025 |
|---|---|---|---|---|
| MAE persistencia (µg/m³) | D+1 | 8,93 | 8,79 a 9,08 | 7,91 |
| MAE climatología (µg/m³) | D+1 | 7,23 | 7,19 a 7,30 | 6,38 |
| MAE LightGBM operativo (µg/m³) | D+1 | 6,97 | 6,81 a 7,08 | 5,90 |
| MAE LightGBM diagnóstico (µg/m³) | D+1 | 6,25 | 6,09 a 6,39 | 5,20 |
| Mejora frente a la persistencia (%) | D+1 | 21,89 | 20,09 a 23,59 | 25,36 |
| Mejora frente a la climatología (%) | D+1 | 3,55 | 1,42 a 5,46 | 7,58 |
| Percentil 10 de la mejora frente a la climatología (%) | D+1 | 2,34 | 0,33 a 3,95 | 6,09 |
| MAE persistencia (µg/m³) | D+2 | 9,26 | 9,18 a 9,42 | 8,07 |
| MAE climatología (µg/m³) | D+2 | 7,22 | 7,17 a 7,30 | 6,37 |
| MAE LightGBM operativo (µg/m³) | D+2 | 7,09 | 6,96 a 7,17 | 6,01 |
| MAE LightGBM diagnóstico (µg/m³) | D+2 | 6,34 | 6,12 a 6,51 | 5,25 |
| Mejora frente a la persistencia (%) | D+2 | 23,44 | 22,00 a 24,17 | 25,55 |
| Mejora frente a la climatología (%) | D+2 | 1,84 | 0,44 a 3,32 | 5,62 |
| Percentil 10 de la mejora frente a la climatología (%) | D+2 | 0,69 | −0,59 a 2,12 | 4,14 |
| Pérdida diagnóstico a operativo (µg/m³) | D+1 | 0,722 | 0,690 a 0,757 | 0,700 |
| Pérdida diagnóstico a operativo (µg/m³) | D+2 | 0,753 | 0,631 a 0,836 | 0,760 |
| Cobertura del ACI al 90 % (%) | D+1 | 90,4 | Un valor agrupado | 92,45 |
| Cobertura del ACI al 90 % (%) | D+2 | 90,3 | Un valor agrupado | 92,55 |
| F1 del modelo para 15 µg/m³ | D+1 | 0,668 | Un valor agrupado | 0,581 |
| F1 del modelo para 15 µg/m³ | D+2 | 0,649 | Un valor agrupado | 0,542 |
| BSS frente a la climatología para 15 µg/m³ | D+1 | 0,078 | Un valor agrupado | 0,086 |
| BSS frente a la climatología para 15 µg/m³ | D+2 | 0,037 | Un valor agrupado | 0,038 |
| BSS frente a la climatología para 25 µg/m³ | D+1 | −0,025 | Un valor agrupado | −0,024 |
| BSS frente a la climatología para 25 µg/m³ | D+2 | −0,058 | Un valor agrupado | −0,100 |

*Nota.* En validación, los indicadores de MAE y mejora son el promedio de los tres años y el mínimo y el máximo entre años; los de intervalos y excedencia son un único valor agrupado de 2023 y 2024. Elaboración propia con los resultados de validación y de la evaluación de 2025.

<!-- figura: reports/figures/g14_validacion_vs_prueba.png -->
**Figura 4.12.** MAE promedio de las estaciones de la persistencia, la climatología y LightGBM operativo, validación 2022–2024 y prueba 2025. *Nota.* Elaboración propia con los resultados de validación y de la evaluación de 2025.

Cuatro observaciones se desprenden de la comparación.

1. *Todas las referencias bajan su error en 2025.* Los MAE de la persistencia, la climatología y el modelo quedan por debajo del mínimo observado en validación en ambos horizontes. No solo mejora el modelo: también mejoran las referencias. Una explicación plausible, no contrastada, es que con menos días de concentraciones altas el error absoluto de cualquier método tiende a ser menor.
2. *El efecto del modelo es mayor en 2025 que en validación.* La mejora frente a la persistencia (25,36 % y 25,55 %) y frente a la climatología (7,58 % y 5,62 %) supera el promedio de validación y el máximo de validación frente a ambas referencias (23,59 % y 24,17 % frente a la persistencia; 5,46 % y 3,32 % frente a la climatología). Esa diferencia no debe atribuirse al modelo sin más: la frecuencia de excedencia de 2025 es distinta y es un solo año.
3. *Lo que se mantiene similar.* La pérdida entre el diagnóstico y el operativo y el BSS frente a la climatología para 15 µg/m³ son parecidos a los de validación.
4. *Lo que empeora.* El F1 baja de 0,668 a 0,581 en D+1 y de 0,649 a 0,542 en D+2; la cobertura del ACI se aleja del nivel nominal unos 2 puntos hacia arriba; y el BSS de 25 µg/m³ en D+2 pasa de −0,058 a −0,100, sin que el intervalo permita distinguirlos.

No se atribuye una causa a estas diferencias sin evidencia adicional. La menor frecuencia de excedencia de 2025 es un posible factor y se trata como tal.

### Discusión frente a los estudios revisados

Los resultados se contrastan con la literatura revisada con cautela, porque las comparaciones directas de cifras entre estudios son poco informativas.

*Galárraga Salinas (2026)* informa para la estación El Camal un MAE de 5,438 µg/m³ con XGBoost, sobre 52.578 observaciones horarias de 2020 a 2025. El MAE operativo de este trabajo en 2025 (5,901 y 6,012 µg/m³ en el promedio de Belisario y Centro) y el diagnóstico (5,201 y 5,252) quedan en la misma escala, pero las cifras no son comparables directamente. La estación es otra y el nivel de concentración y de variabilidad de cada sitio condiciona el MAE. Además, en el resumen consultado no se precisan el esquema de partición de los datos, la formulación del problema (si las covariables meteorológicas corresponden a la misma hora que la concentración) ni los MAE de referencias simples en esa estación. Un MAE sin su referencia no permite juzgar la habilidad: en este trabajo, un MAE de 5,9 µg/m³ supera a la persistencia en 25 % y a la climatología en 7,6 %.

*Chaves et al. (2024)* reportan en Curitiba exactitudes de 99,37 % para el modelo diario y de 99,71 % para el horario, mientras que una línea base ingenua alcanza 99,70 %. El presente resultado va en el mismo sentido: la mejora de 25 % sobre la persistencia parece grande, pero la climatología ya recoge buena parte de ella y la ganancia adicional es de entre 5,6 % y 7,6 % en 2025. La conclusión metodológica es la misma: reportar una referencia exigente además de la persistencia.

*Estudios de otras ciudades andinas.* Franceschi et al. (2018) y Casallas et al. (2022) en Bogotá, y Baena Salazar et al. (2019) y Pérez-Carrasquilla et al. (2023) en el Valle de Aburrá, muestran que un pronóstico de PM2.5 a un día o más es viable en ciudades de altura. Los resultados de este trabajo son coherentes con esa viabilidad para Quito en las dos estaciones estudiadas, a 24 y 48 horas. No se comparan cifras: las ciudades, los períodos, los promedios (diarios u horarios) y las métricas difieren, y los resúmenes consultados no permiten saber si esos estudios usaron la climatología como referencia. Pérez-Carrasquilla et al. (2023) incorporan además pronósticos meteorológicos globales, información que este trabajo descarta (apartado 1.3). La pérdida medida entre el escenario diagnóstico y el operativo (0,700 y 0,760 µg/m³) sugiere que esa información podría reducir la diferencia; es una hipótesis para trabajo futuro, no un resultado.

*Chintalapudi et al. (2026)* señalan que sus intervalos conformes cubrieron todas las evaluaciones y los califican de conservadores. En este trabajo el ACI también cubre por encima del nivel nominal de forma moderada (92,45 % y 92,55 % frente a 90 %), aunque en otro dominio, con datos anuales de inventario, de modo que la coincidencia es cualitativa. La garantía de Gibbs y Candès (2021) se refiere a la cobertura promedio de largo plazo bajo cambios de distribución y no a la de un año aislado.

*Rybarczyk et al. (2025a)* hallaron que la relación entre PM2.5 y humedad cambió entre 2004–2005 y 2022–2024. La no estacionariedad que ese estudio describe entre décadas respalda, por analogía, la cautela con que debe leerse la diferencia de 2025 respecto de los años de validación, aunque esos trabajos no evalúan pronósticos.

*Guía de la OMS.* La guía de 15 µg/m³ para 24 horas admite tres o cuatro días de superación por año (WHO, 2021). En 2025 el 40,2 % de los días válidos de Belisario y el 27,2 % de los de Centro superaron ese nivel, una frecuencia muy superior a la que la guía admite, aun en el año de menor frecuencia de la serie en Centro.

### Limitaciones y amenazas a la validez

Los resultados deben leerse con las siguientes limitaciones, agrupadas por categoría.

**Datos**

1. *Dos estaciones.* El estudio abarca Centro y Belisario. No se evaluó ninguna estación no usada en el entrenamiento, por lo que no hay evidencia de generalización a otros sitios de la red.
2. *Sin imputación y horas evaluadas.* Las horas sin medición quedan como nulos, y las muestras con valor observado ausente o sin persistencia se excluyen de la evaluación (16.786 y 16.798 de 17.520 horas por horizonte, 95,8 % y 95,9 %; 692 y 691 de 730 días). Esto pudo sesgar el conjunto evaluado hacia las horas con registro completo.
3. *QA/QC con umbrales de 2021–2024 y tolerancia de calibración.* Los umbrales estadísticos de QA/QC incluyen años posteriores al pliegue de 2022 (Tabla 3.7), y la calibración de los primeros días de cada año incluye uno o dos errores diarios aún no conocidos a la emisión. Ninguno usa 2025 y se estima que su efecto es pequeño, pero no se cuantificó.

**Diseño**

4. *Un solo año de prueba.* Los resultados provienen de 2025, que además fue distinto de los años de validación (Tabla 4.20). El remuestreo por bloques mide la variabilidad dentro del año y no la variabilidad entre años, que en validación fue grande: el percentil 10 de la mejora frente a la climatología fue negativo en un caso de seis.
5. *Conocimiento previo de la frecuencia de excedencia de 2025.* Las frecuencias de días sobre 15 µg/m³ de 2025 forman parte de la descripción de los datos y se conocían antes de congelar la configuración. No intervinieron en el ajuste de los modelos ni en la fijación de X y Z.
6. *Sin pronósticos meteorológicos externos.* El modelo operativo solo conoce la meteorología observada hasta la emisión. La pérdida diagnóstico a operativo de 0,700 y 0,760 µg/m³ mide lo que este diseño no puede capturar.
7. *Márgenes fijados con modelos distintos.* X se fijó con HGB y Z con LightGBM, y la hipótesis se evaluó con LightGBM. Con HGB el peor percentil 10 frente a la climatología en validación fue de −1,63 %, también negativo, de modo que la conclusión sobre Z no depende del algoritmo.
8. *Modelos estáticos durante 2025.* Los modelos y la climatología no se reentrenaron durante el año de prueba, a diferencia de lo que ocurriría en una operación real.
9. *Regla de decisión puntual.* La hipótesis se evaluó con una regla puntual sin prueba estadística formal; el percentil 10 del remuestreo (bloques de 7 días, un año) es descriptivo.

**Modelo**

10. *Ruido del algoritmo y búsqueda optimista.* La búsqueda de hiperparámetros usó la misma validación que evalúa (apartado 3.5). La diferencia entre LightGBM e HGB es del mismo orden que la diferencia entre la mejor y la peor configuración de hiperparámetros explorada (0,015 µg/m³); por eso no debe interpretarse.
11. *Amplitud de los intervalos.* Los intervalos horarios miden 24 a 25 µg/m³ de ancho, frente a un nivel de 15 µg/m³ para el promedio diario. Por su amplitud ofrecen poca información para decidir, y no se calculó la cobertura condicional a los días con concentraciones altas.
12. *Probabilidades sobrestimadas en 2025.* La corrección de las probabilidades se calibró con 2024, y la curva de fiabilidad de 2025 muestra sobrestimación. La frecuencia climatológica de referencia del BSS se calculó con 2021–2024 y probablemente sobreestima la excedencia de 2025. En una operación real se necesitaría recalibrar con regularidad.

**Evaluación**

13. *Pocos eventos en 25 µg/m³.* Con 6 eventos por horizonte, el nivel de 25 µg/m³ no permite conclusiones.
14. *MAE absoluto no comparable con validación.* El MAE de todos los métodos baja en 2025, un año con menor frecuencia de excedencia; la medida comparable entre períodos es la mejora relativa, no el MAE.
15. *Explicaciones no contrastadas.* Las explicaciones de la diferencia de 2025 y de la sobrecobertura son hipótesis coherentes con los datos y no se contrastaron.

---

## Apéndice de trabajo: Trazabilidad de cifras (Capítulo 4) — no va al documento final

| Cifra en el texto | Archivo de origen | Columna o clave |
|---|---|---|
| Tabla 4.1 (importancia, promedio, mínimo y máximo; redondeo a 3 decimales; 0,3195 se escribe 0,320) | `reports/auditoria/importancia_permutacion_lightgbm_validacion.csv` | `AUMENTO_MAE_PROMEDIO`, `AUMENTO_MAE_MINIMO`, `AUMENTO_MAE_MAXIMO`, `FAMILIA` |
| Variables restantes menores que 0,015 (D+1) y 0,014 (D+2); siete meteorológicas negativas en D+2 (de −0,00024 a −0,00699) | ídem | `AUMENTO_MAE_PROMEDIO` (D+2: LLU_ULT_DIA, DIR_COS_ULT_DIA, DIR_SEN_ULT_DIA, VEL_ULT_DIA, DIR_SEN_MEDIA_ULT_DIA, HUM_MEDIA_ULT_DIA, VEL_MEDIA_ULT_DIA) |
| Seis modelos, tres repeticiones, promedio entre años | Notebook, sección 21.4 (markdown y código) | `permutation_importance`; `AUMENTO_MAE_PROMEDIO` = media de tres años |
| 738 de 1.077 invalidaciones de RS, entre las 8 y las 16 horas | `reports/auditoria/resumen_qaqc_alcance.csv`; Figura 3.6 | `INVALIDADAS`, `SALTO` (RS); distribución horaria de la Figura 3.6 (g03) |
| Tabla 4.2 (mejora frente a la persistencia, validación) | `umbral_mejora_persistencia.json`; `resumen_validacion_por_horizonte_anio.csv` | `resumen_mejora[].MAE_PERSISTENCIA`, `MAE_MODELO`, `MEJORA_PCT`, `MEJORA_P10_PCT`; `MEJORA_PUNTUAL_LGBM_VS_PERSISTENCIA_PCT`, `MEJORA_P10_LGBM_VS_PERSISTENCIA_PCT` |
| Tabla 4.3; candidato −0,5901; Z = 0 | `umbral_mejora_climatologia.json` | `resumen_mejora_vs_climatologia[]`; `candidato_antes_de_redondear_pct`; `margen_z_pct` |
| Tabla 4.4 (MAE: 7,031; 7,225; 7,077; 9,093 promedio de seis casos; diferencias con HGB < 0,08; LightGBM mayor que el lineal en 2024 por 0,05 y 0,04) | `resumen_validacion_por_horizonte_anio.csv`; `errores_mae_rmse_todos_los_metodos_2022_2024.csv`; `configuracion_etapa2_congelada.json` | `MAE_*`; `MAE`, `RMSE` (filas PROMEDIO); `cifras_citables_validacion.*` |
| Tabla 4.5; 0,738; rango 0,631 a 0,836; máximo 13,65 % | `perdida_diagnostico_a_operativo_2022_2024.csv`; `configuracion_etapa2_congelada.json` | `MAE_OPERATIVO`, `MAE_DIAGNOSTICO`, `PERDIDA_MAE`, `PERDIDA_PCT_SOBRE_DIAGNOSTICO`; `perdida_diagnostico_operativo_mae_promedio` |
| Tabla 4.6; coberturas 90,4 y 90,3 %; amplitud ~27 µg/m³ | `cobertura_amplitud_intervalos_90_2023_2024.csv` | `COBERTURA`, `AMPLITUD_MEDIA` |
| Tabla 4.7 | `bss_f1_excedencia_2023_2024_agrupados.csv`; `bss_excedencia_25_descriptivo_2023_2024.csv` | `DIAS_VALIDOS`, `EVENTOS`, `ALERTAS_MODELO`, `BRIER_*`, `BSS_*`, `F1_*`, `PRECISION_MODELO`, `EXHAUSTIVIDAD_MODELO` |
| Peor percentil 10 frente a la climatología −0,59 % (D+2 2022); −1,63 % (HGB) | `umbral_mejora_climatologia.json`; `comparacion_mejora_p10_modelos_vs_referencias.csv` | `candidato_antes_de_redondear_pct`; `PEOR_P10_PCT` |
| Tablas 4.9 y 4.10 (MAE, RMSE, horas) | `reports/auditoria/errores_mae_rmse_todos_los_metodos_prueba_2025.csv` | `MAE`, `RMSE`, `HORAS` por `HORIZONTE`, `ESTACION`, `METODO` |
| Tabla 4.11, C1 y C2, percentiles 10, veredicto | `reports/auditoria/contraste_hipotesis_prueba_2025.csv`; `resultado_evaluacion_2025.json` | `MEJORA_VS_PERSISTENCIA_PCT`, `MEJORA_VS_CLIMATOLOGIA_PCT`, `P10_VS_*`, `VEREDICTO_HIPOTESIS`; `veredictos.hipotesis_global` |
| Tabla 4.12 (mejora por estación) | `reports/auditoria/mejora_lightgbm_por_estacion_prueba_2025.csv` | `MEJORA_PCT`, `REFERENCIA` |
| Tabla 4.13 (HGB y modelo estadístico) | `reports/auditoria/mejora_p10_modelos_vs_referencias_prueba_2025.csv` | `MEJORA_PCT`, `MEJORA_P10_PCT` por `MODELO` y `REFERENCIA` |
| Tabla 4.14 (pérdida 2025) | `reports/auditoria/perdida_diagnostico_a_operativo_prueba_2025.csv` | `MAE_OPERATIVO`, `MAE_DIAGNOSTICO`, `PERDIDA_MAE`, `PERDIDA_PCT_SOBRE_DIAGNOSTICO` |
| Pérdida en validación (0,722; 0,690 a 0,757; 0,753; 0,631 a 0,836) | `comparacion_validacion_vs_prueba_prueba_2025.csv` | fila «Pérdida del diagnóstico al operativo»: `VALIDACION`, `VALIDACION_MINIMO`, `VALIDACION_MAXIMO` |
| Tabla 4.15 (intervalos 2025); coberturas 92,45 y 92,55 %; amplitudes 24,54 y 24,91; rango 91,87 a 93,23 % | `reports/auditoria/cobertura_amplitud_intervalos_90_prueba_2025.csv` | `COBERTURA`, `AMPLITUD_MEDIA`, `DENTRO_DE_85_95` |
| Cobertura y amplitud en validación (90,4; 90,3; 27,12; 27,34) | `comparacion_validacion_vs_prueba_prueba_2025.csv` | filas «Cobertura del ACI al 90 %» y «Amplitud media del ACI» |
| Tabla 4.16 (excedencia agrupada) | `reports/auditoria/bss_f1_excedencia_15_y_25_agrupado_prueba_2025.csv` | todas las columnas; proporción 1,000 y 0,999: `F1_PROPORCION_REMUESTRAS_MODELO_MAYOR_QUE_PERSISTENCIA` |
| Tablas 4.17 y 4.19 (por estación) | `reports/auditoria/metricas_excedencia_15_y_25_por_estacion_horizonte_prueba_2025.csv` | `PRECISION_MODELO`, `EXHAUSTIVIDAD_MODELO`, `F1_*`, `BRIER_*`, `BSS_VS_CLIMATOLOGIA`, `ACIERTOS_MODELO`, `FALSAS_ALARMAS_MODELO`, `OMISIONES_MODELO` |
| Exhaustividad de la climatología de 0,703 a 0,721 | ídem | `EXHAUSTIVIDAD_CLIMATOLOGIA` (0,72143; 0,70652; 0,72143; 0,7033) |
| **F1 de la alerta climatológica, 15 µg/m³:** 0,555 (D+1) y 0,556 (D+2) en 2025; 0,459 y 0,457 en validación 2023–2024; diferencias +0,026 y −0,014 | `reports/auditoria/f1_alerta_climatologica_15ugm3_derivado.csv` | F1 agrupado de la alerta climatológica por período y horizonte (días `VALIDO`; `O_15`, `ALERTA_CLIM_15`); las diferencias resultan de restar a los F1 del modelo (0,581 y 0,542) |
| Nivel de 25 µg/m³: D+1, 0 aciertos y 1 falsa alarma; D+2, 1 acierto; omisiones 5 + 1 (D+1) y 4 + 1 (D+2) | `metricas_excedencia_15_y_25_por_estacion_horizonte_prueba_2025.csv` | `ACIERTOS_MODELO`, `FALSAS_ALARMAS_MODELO`, `OMISIONES_MODELO` (UMBRAL = 25) |
| Tabla 4.18 (fiabilidad); probabilidad media 0,591 / 0,396 y 0,551 / 0,403 | `reports/auditoria/curva_fiabilidad_15_prueba_2025.csv`; `bss_f1_excedencia_15_y_25_agrupado_prueba_2025.csv` | `DIAS`, `PROBABILIDAD_MEDIA`, `FRECUENCIA_OBSERVADA`; `P_MEDIA_DIAS_EVENTO`, `P_MEDIA_DIAS_SIN_EVENTO` |
| Validación: F1 0,668 y 0,649; exhaustividad 0,779 y 0,765; precisión 0,585 y 0,564; F1 persistencia 0,610 y 0,567; BSS 0,078, 0,037, −0,025, −0,058 | `comparacion_validacion_vs_prueba_prueba_2025.csv` | filas «F1», «Precisión», «Exhaustividad», «BSS» (`VALIDACION`) |
| Tabla 4.20 (frecuencia de excedencia) y días válidos 356/353, 143/96, 5/1 | `reports/auditoria/regimen_dias_sobre_15_y_25_por_anio_estacion_prueba_2025.csv` | `PCT_SOBRE_15`, `PCT_SOBRE_25`, `DIAS_VALIDOS`, `DIAS_SOBRE_15`, `DIAS_SOBRE_25` |
| Tabla 4.21 (validación frente a prueba); máximos de validación 23,59 y 24,17 % (persistencia), 5,46 y 3,32 % (climatología) | `comparacion_validacion_vs_prueba_prueba_2025.csv` | `VALIDACION`, `VALIDACION_MINIMO`, `VALIDACION_MAXIMO`, `PRUEBA_2025`, `FUERA_DEL_RANGO_VALIDACION` |
| Tabla 4.8 (resumen y veredictos); C4 de 91,87 a 93,23 %, amplitud de 23,54 a 25,78 | `resultado_evaluacion_2025.json`; `cobertura_amplitud_intervalos_90_prueba_2025.csv` | `veredictos.*`; `COBERTURA`, `AMPLITUD_MEDIA` (ACI, por estación) |
| Horas pareadas 16.786 y 16.798 de 17.520 (95,8 % y 95,9 %); 692 y 691 de 730 días | `errores_mae_rmse_todos_los_metodos_prueba_2025.csv`; `bss_f1_excedencia_15_y_25_agrupado_prueba_2025.csv` | `HORAS`; `DIAS_VALIDOS`. Porcentajes: 16.786/17.520 = 95,81 %; 16.798/17.520 = 95,88 % |
| Literatura: Galárraga (5,438; 52.578; 2020–2025); Chaves (99,37; 99,71; 99,70 %); Chintalapudi; Rybarczyk (2004–2005 y 2022–2024); OMS (3–4 días) | `reports/informes/documents/borrador/referencias_verificadas.md` | secciones A2, C (filas 2, 3, 4, 8) y D |

**Cifras del texto que se derivan por lectura y no figuran como columna.** (a) «Entre 1,9 y 3,2 puntos por encima del nivel nominal»: diferencia entre la cobertura de cada estación y horizonte (91,87 a 93,23 %) y 90 %. (b) «La pérdida (0,700) es mayor que la diferencia entre la climatología y el modelo operativo (6,385 frente a 5,901)»: comparación de valores de la Tabla 4.9. (c) «Ninguno de los 6 eventos detectado» (D+1) y «uno detectado y cinco omitidos» (D+2): suma por estación de `ACIERTOS_MODELO` y `OMISIONES_MODELO`. (d) «Alrededor de la mitad de las alertas fueron falsas»: 1 − precisión (0,528 y 0,534). (e) «Las diferencias entre HGB y LightGBM son inferiores a 0,01 µg/m³»: diferencia de los MAE promedio (5,89971 y 5,90084; 6,00568 y 6,01154). (f) Lectura visual de la Figura 3.6 (horas 8 a 16 de los saltos de RS) y de la Figura 4.10 (picos sobre el límite superior): descripción de la imagen. (g) «Mayor que el máximo de validación frente a ambas referencias»: 25,36 > 23,59 y 25,55 > 24,17 (persistencia); 7,58 > 5,46 y 5,62 > 3,32 (climatología). (h) Frecuencia 2025 de Centro (27,2 %) cercana a 2021 (30,0 %): Tabla 4.20.
