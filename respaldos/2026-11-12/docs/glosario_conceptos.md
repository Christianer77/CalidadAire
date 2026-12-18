# Base de conocimientos: conceptos y términos del proyecto

Glosario de los conceptos que usan el proyecto, el notebook y el anteproyecto. Cada término tiene una definición, un ejemplo y, cuando aplica, dónde se usa.

> **Nota sobre los ejemplos.** Las cifras de los ejemplos son **ficticias**, creadas para ilustrar la idea. Las cifras reales están en las tablas de `reports/` y en los informes. Cuando un ejemplo muestra una fórmula de un umbral, es ilustrativo: la regla exacta está en la celda indicada del notebook.

## Índice

- [1. Datos y fuentes](#1-datos-y-fuentes)
- [2. Calidad del dato (QA/QC)](#2-calidad-del-dato-qaqc)
- [3. Tiempo y particiones](#3-tiempo-y-particiones)
- [4. Contaminantes y meteorología](#4-contaminantes-y-meteorología)
- [5. Pronóstico y modelado](#5-pronóstico-y-modelado)
- [6. Evaluación y métricas](#6-evaluación-y-métricas)
- [7. Incertidumbre e intervalos](#7-incertidumbre-e-intervalos)
- [8. Riesgos de validez](#8-riesgos-de-validez)
- [9. Archivos y reproducibilidad](#9-archivos-y-reproducibilidad)

---

## 1. Datos y fuentes

### REMMAQ
**Red Metropolitana de Monitoreo Atmosférico de Quito.** Red de estaciones de la Secretaría de Ambiente del DMQ que mide contaminantes y meteorología.

*Ejemplo:* la estación Belisario reporta cada hora una medición de PM2.5. Si la estación se apaga durante una tarde, esas horas quedan sin dato en la fuente.

*Dónde:* portal `datosambiente.quito.gob.ec`, fuente de los 14 archivos RAR.

### Estación
Punto de medición fijo. El proyecto usa dos: **Belisario** y **Centro**. La fuente tiene otras (Jipijapa, El Camal, Guamaní, entre otras).

*Ejemplo:* en un mismo día, `BELISARIO` a las 14:00 y `CENTRO` a las 14:00 son dos mediciones distintas, con dos filas en la base.

### Variable
Magnitud medida. Puede ser un contaminante (PM2.5, NO2, O3, SO2, CO, PM10) o meteorológica (TMP, HUM, PRE, VEL, DIR, LLU, RS).

*Ejemplo:* `TMP` es temperatura en °C; `RS` es radiación solar en W/m².

### Archivo fuente (RAR y Excel)
La fuente publica cada variable como un archivo RAR. Al extraerlo sale un Excel con hoja `LIMPIO`, en formato ancho: una fila por fecha y una columna por estación.

*Ejemplo (ficticio):*

| FECHA | BELISARIO | CENTRO | ElCamal |
|---|---|---|---|
| 2024-03-01 13:00:00 | 18.4 | 16.9 | 21.0 |

Las columnas pueden tener nombres con espacios o tildes distintos (`SanAntonio` y `San Antonio`), por eso existe la normalización de estaciones.

### Formato largo y formato ancho
- **Ancho:** una columna por estación, como el Excel de arriba.
- **Largo:** una fila por combinación de estación, hora y variable.

*Ejemplo:* la tabla de arriba, solo para TMP, en formato largo:

| ESTACION | HORA | VARIABLE | VALOR |
|---|---|---|---|
| BELISARIO | 2024-03-01 13:00 | TMP | 18.4 |
| CENTRO | 2024-03-01 13:00 | TMP | 16.9 |

El notebook pasa cada archivo a formato largo antes de consolidar (sección 8.1).

### Estación objetivo
Las estaciones que entran a la base analítica. En el proyecto son Belisario y Centro, definidas en la celda de parámetros.

### Ausencia estructural
Variable que la fuente no publica para una estación. Es distinto de un dato faltante dentro de una serie.

*Ejemplo:* PM10 no tiene datos para Centro ni Belisario en toda la historia. Eso es una ausencia estructural. Si Centro tuviera datos de PM10 solo desde 2023 y faltaran algunas horas de 2024, eso sería faltante.

*Dónde:* IUV y PM10 se excluyen por este motivo ([DM-04](decisiones_metodologicas.md)).

### Consolidación
Unir todas las variables de todas las estaciones en una sola tabla con clave `ESTACION` + `HORA`.

*Ejemplo:* dos tablas (PM2.5 y TMP) de 1.000 filas cada una se consolidan en una sola de 1.000 filas, con una columna por variable, si cada hora tiene ambas.

---

## 2. Calidad del dato (QA/QC)

**QA/QC** significa *aseguramiento y control de calidad*. Es el conjunto de reglas que decide si un valor sirve para el análisis.

### Dato crudo, dato validado y motivo
Cada variable se guarda en cuatro columnas:

| Columna | Qué guarda |
|---|---|
| `VAR_RAW` | El valor original de la fuente. |
| `VAR` | El valor validado. Nulo si falta o si una regla lo invalidó. |
| `VAR_VALIDO` | `True` si `VAR` tiene valor. |
| `VAR_MOTIVO` | La razón del estado de la fila. |

*Ejemplo (ficticio):* una hora con `PM2.5_RAW = 980` queda así, porque el valor está fuera del rango físico:

| PM2.5_RAW | PM2.5 | PM2.5_VALIDO | PM2.5_MOTIVO |
|---|---|---|---|
| 980 | (nulo) | False | (código de la regla invalidada) |

El dato original se conserva, así que cualquier decisión se puede auditar.

### Invalidar frente a eliminar
Invalidar deja la celda marcada como no utilizable, pero conserva la fila. Eliminar quita la fila completa.

*Ejemplo:* si la humedad de una hora es irreal, se invalida `HUM` y el resto de variables de esa hora se conservan.

*Dónde:* el proyecto invalida y no elimina ([DM-07](decisiones_metodologicas.md)).

### Rango físico
Intervalo de valores posibles para la variable. Fuera de ese intervalo el valor se invalida.

*Ejemplo (celda 10.1 del notebook):* `HUM` va de 0 a 100 %. Una humedad de 104 % no puede ser real, así que se invalida. `TMP` va de −5 a 40 °C.

### Salto
Cambio brusco entre una hora y la siguiente, mayor que un límite por variable.

*Ejemplo:* `RS` tiene límite de 300 W/m². Si a las 11:00 la radiación es 850 W/m² y a las 12:00 es 420 W/m², el salto es 430 W/m², que supera el límite.

> **Atención:** en radiación solar, un salto así puede deberse a nubosidad real. Por eso el código lo marca como `SALTO` para revisión antes de descartarlo en el modelado.

### Racha constante
Serie de horas seguidas con el mismo valor. Una racha larga de un valor positivo puede indicar un sensor trabado.

*Ejemplo (ficticio):* si `PM2.5` marca exactamente 12.0 durante 26 horas seguidas, es sospechoso. Según la regla del notebook, una racha de 24 h o más con valor positivo se reporta para **revisión**, pero no se invalida.

*Dónde:* sección 10.2 y `CONSTANTE_REVISION = 24`.

### Vecino
Valor de la hora inmediatamente anterior o siguiente. Si hay un hueco en la serie, no hay vecino.

*Ejemplo:* si el dato de las 10:00 existe, el de las 11:00 falta y el de las 12:00 existe, las 10:00 y 12:00 no son vecinas entre sí.

### Valor atípico estadístico (MAD)
Valor muy alejado de la mediana de la serie de su propia estación, medido con la **desviación absoluta mediana** (MAD). El notebook define factores de 7 para atípicos y de 4 para picos.

*Ejemplo (ilustrativo):* si la mediana de PM2.5 de Centro es 15 y el MAD es 3, un valor muy alejado de la mediana, como 40, se revisa contra sus vecinos. La fórmula exacta del umbral está en la sección 10.3.

*Dónde:* sección 10.3. Los umbrales se calculan solo con datos hasta 2024, para no filtrar información de 2025.

### Conflicto de duplicados
Dos o más valores distintos para la misma clave `VARIABLE` + `ESTACION` + `HORA`.

*Ejemplo (ficticio):* la fuente trae dos filas para Centro a las 08:00 de PM2.5: 14.2 y 19.7. Si son idénticas se conserva una. Si no, se registra en la tabla de conflictos y no se promedian en silencio.

*Dónde:* sección 9 y motivo `CONFLICTO_DUPLICADO`.

### Sin medición
Hora sin ningún registro en la fuente.

*Ejemplo:* si la estación no tiene fila para las 03:00 del 12 de mayo, esa hora queda con `VAR_MOTIVO = SIN_MEDICION`. Eso no es un cero.

### Cero válido frente a faltante
Un `0` real es una medición. Un faltante es ausencia de dato.

*Ejemplo:* la lluvia (`LLU`) de 0 mm en una tarde seca es un valor válido. Si la celda está vacía, es faltante. Confundirlos subiría la cobertura falsamente y bajaría los promedios de lluvia.

*Dónde:* la sección 10.6 revisa ceros y negativos por variable. Revisar la regla exacta en esa celda antes de citarla.

### Motivo
Código corto que explica por qué una fila tiene el estado que tiene. Valores principales: `OK`, `SIN_MEDICION`, `CONFLICTO_DUPLICADO`, y los códigos de las reglas (por ejemplo `SALTO`).

---

## 3. Tiempo y particiones

### Hora local (UTC−5)
Hora de Quito, `America/Guayaquil`. Ecuador no aplica horario de verano, así que es siempre UTC−5.

*Ejemplo:* 12:00 UTC corresponde a 07:00 en Quito. Mezclar UTC con hora local desplaza todos los datos cinco horas y rompe la alineación con el sol y con los picos de tráfico.

### Alineación temporal y tolerancia
La fuente trae marcas con segundos o milisegundos. La **tolerancia** es la diferencia máxima que se acepta para asignar una medición a la hora en punto más cercana.

*Ejemplo (ficticio, con tolerancia de 5 minutos):* `23:00:03.775` se asigna a las 23:00. Una marca `23:20:00` no se asigna a ninguna hora y queda en la tabla de excepciones temporales.

*Dónde:* sección 8.2 y `FUERA_DE_TOLERANCIA`.

### Cuadrícula horaria
Lista completa de horas esperadas. La base final debe tener una fila por cada combinación de estación y hora, aunque la fuente no tenga dato.

*Ejemplo:* del 1 de enero de 2021 a las 00:00 al 31 de diciembre de 2025 a las 23:00 hay 43.824 horas. Con dos estaciones, 87.648 filas. Si una hora falta en la fuente, sigue en la cuadrícula con nulos.

### Horas-estación
Unidad de conteo: una estación durante una hora. Es la unidad de análisis del proyecto.

*Ejemplo (ficticio):* 2 estaciones × 43.824 horas = 87.648 horas-estación. Si Centro tuviera 42.000 horas con PM2.5 válido, su cobertura sería 42.000 / 43.824 ≈ 95,8 %.

### Cobertura y disponibilidad
Porcentaje de horas-estación con dato válido, sobre un denominador explícito.

*Ejemplo (ficticio):* si en 2025 hay 8.760 horas esperadas y 7.650 con PM2.5 válido, la disponibilidad es 7.650 / 8.760 ≈ 87,3 %. El denominador es la cuadrícula, no el número de filas de la tabla.

### Racha de faltantes
Horas seguidas sin dato válido.

*Ejemplo (ficticio):* si Belisario no tiene PM2.5 desde las 22:00 del lunes hasta las 05:00 del miércoles, la racha dura 31 horas.

*Dónde:* la función `rachas_faltantes` de la sección de disponibilidad. El anteproyecto afirma que no hay huecos de 7 días o más en PM2.5.

### Año bisiesto
Año con 366 días (29 de febrero). 2024 tiene 8.784 horas.

*Ejemplo:* por eso el total de 2021–2024 es 35.064 horas por estación, no 35.040.

### Partición temporal
División de los datos en bloques por fecha. El proyecto usa:

- **ENTRENAMIENTO:** 2021–2024 (70.128 filas).
- **PRUEBA:** 2025 (17.520 filas).

*Ejemplo:* el modelo aprende de los datos de 2021 a 2024 y se evalúa con los de 2025, que nunca vio.

### Columna PARTICION
Etiqueta de cada fila con `ENTRENAMIENTO` o `PRUEBA`. Se deriva del año, no de un muestreo aleatorio.

*Ejemplo:* la fila de `2024-12-31 23:00` es `ENTRENAMIENTO`; la de `2025-01-01 00:00` es `PRUEBA`.

### Validación cronológica
Evaluación en la que el modelo siempre predice el futuro a partir del pasado. No se mezclan años al azar.

*Ejemplo (ficticio):* entrenar con 2021–2022 y validar con 2023; luego entrenar con 2021–2023 y validar con 2024. Eso es una validación con **ventana expansiva** y **pliegues anuales**.

*Dónde:* sección 17.4, con 2022, 2023 y 2024.

---

## 4. Contaminantes y meteorología

### PM2.5
Material particulado fino: partículas de 2,5 micras o menos. Penetran hasta los pulmones. Se mide en µg/m³.

*Ejemplo (ficticio):* un día con PM2.5 promedio de 22 µg/m³ supera la guía diaria de la OMS de 15 µg/m³.

### PM10
Material particulado de 10 micras o menos. En este proyecto no se usa porque la fuente no lo publica para las estaciones objetivo.

### NO2, O3, SO2, CO
Contaminantes gaseosos auxiliares. NO2 viene sobre todo del tráfico; O3 se forma por reacción con la luz solar; SO2 viene de combustión; CO es monóxido de carbono, en mg/m³.

*Ejemplo (ficticio):* NO2 suele subir en las horas pico de la mañana y la tarde. O3 suele subir al mediodía. Por eso no se pueden tratar como un solo bloque.

*Dónde:* en el proyecto son auxiliares; el modelo de la hipótesis usa solo PM2.5, meteorología y calendario (Informe 2, N-5).

### Variables meteorológicas
Temperatura (`TMP`), humedad (`HUM`), presión (`PRE`), viento (`VEL` y `DIR`), lluvia (`LLU`) y radiación solar (`RS`).

*Ejemplo (ficticio):* la lluvia limpia el aire: en un día lluvioso el PM2.5 suele bajar. Ese efecto es un predictor útil.

### Dirección del viento en seno y coseno
Un ángulo de 359° y uno de 1° están cerca, pero como número están lejos. Se transforma a dos columnas, seno y coseno, para que el modelo los vea cerca.

*Ejemplo:* 0° → (seno 0, coseno 1). 359° → (seno ≈ −0,02, coseno ≈ 1). Son casi iguales.

*Dónde:* sección 17, mencionado en el Informe 2 (N-5).

### Calendario
Variables derivadas de la fecha: hora del día, día de la semana, mes. Se conocen de antemano.

*Ejemplo:* los lunes a las 07:00 suele haber más tráfico. El modelo puede aprovecharlo sin tener datos del futuro.

### Rezago (lag)
Valor de la misma variable en un instante anterior.

*Ejemplo:* el rezago de 24 horas de PM2.5 a las 14:00 del jueves es el valor de las 14:00 del miércoles.

### Estadística móvil
Resumen de las últimas horas o días, como promedio de 7 días o máximo del último día.

*Ejemplo (ficticio):* si el PM2.5 de los últimos 7 días promedia 18 µg/m³, esa cifra es un predictor disponible hoy.

---

## 5. Pronóstico y modelado

### Pronóstico
Estimación de un valor futuro usando datos disponibles hasta el momento en que se emite.

*Ejemplo:* a las 00:00 del día D se emite un pronóstico con datos hasta las 23:00 del día D−1.

### Horizonte
Cuántas horas después de la emisión se pronostica.

*Ejemplo:* un pronóstico a 24 h emitido a las 00:00 del día D predice las horas del día D+1 (de 24 a 47 h después de la emisión). El horizonte de 48 h predice el día D+2.

*Dónde:* la lectura exacta de "día siguiente" está pendiente de confirmar ([DM-10](decisiones_metodologicas.md)).

### Escenario operativo y diagnóstico
- **Diagnóstico:** usa la meteorología de la **misma hora** que se predice. No es posible en tiempo real, porque esa meteorología aún no existe.
- **Operativo:** usa solo datos disponibles **al emitir**.

*Ejemplo:* para predecir el PM2.5 de las 15:00, el escenario diagnóstico usa la temperatura de las 15:00. El operativo usa la temperatura de las 00:00 o la de las 14:00 del día anterior.

*Dónde:* el anteproyecto compara ambos para medir cuánto desempeño se pierde al pasar de uno a otro.

### Fuga de información (data leakage)
Usar en el entrenamiento un dato que no existiría al momento de predecir. El resultado parece mejor de lo que será en la realidad.

*Ejemplo:* si el modelo que predice a 24 h recibe la temperatura de las 15:00 del mismo día que predice, hace trampa: esa temperatura no se conoce al emitir.

*Dónde:* la sección 17.3 del notebook incluye una prueba automática de no fuga.

### Persistencia
Línea base que predice que el valor futuro será igual al último observado, o al de la misma hora de un momento anterior.

*Ejemplo:* la persistencia a 24 h del PM2.5 de las 15:00 del jueves es el valor de las 15:00 del miércoles. Un modelo útil debe superar esta línea base.

*En el proyecto:* se usa la misma hora del último día completo (rezago de 48 h para D+1 y de 72 h para D+2). Ejemplo: para predecir las 15:00 del jueves con emisión a las 00:00, se toma el valor de las 15:00 del martes (por ejemplo, 25 µg/m³).

### Climatología
Línea base que predice el valor "habitual" para esa estación, mes y hora, usando el promedio histórico. No mira qué pasó ayer.

*Ejemplo (ficticio):* para Belisario, octubre, 15:00, el promedio de 2021 a 2023 es 18 µg/m³. Esa es la predicción para cualquier octubre a las 15:00 de 2024, sin importar el valor reciente.

*En el proyecto:* se calcula con ventana expansiva, es decir, solo con los años anteriores al evaluado. Con la base depurada, la climatología tiene un MAE de 6,7 a 7,0 µg/m³ en D+1, frente a 8,5 a 9,5 de la persistencia. Es decir, ya supera a la persistencia en 15 a 25 % (hasta 25,3 % en D+2).

*Por qué importa:* la hipótesis exige mejorar 15 % sobre la persistencia. Un modelo que solo aprenda el ciclo mes-hora ya lo cumpliría sin aportar nada más. Por eso el plan propone comparar también contra la climatología (sección 17.7 y umbral Z, aún no implementados en el notebook v3).

*Analogía:* decir "en octubre hace frío" le gana a "mañana será igual que hoy". La vara correcta del pronosticador es la climatología.

### Persistencia vs. climatología (resumen)
| | Persistencia | Climatología |
|---|---|---|
| Idea | "Mañana igual que ayer" | "Mañana como suele ser" |
| Usa | Último valor observado | Promedio histórico por estación, mes y hora |
| Ejemplo | 15:00 del martes → 25 µg/m³ | Belisario, octubre, 15:00 → 18 µg/m³ |
| MAE D+1 | 8,5 – 9,5 µg/m³ | 6,7 – 7,0 µg/m³ |
| Estado en el notebook | Implementada (sección 17) | Pendiente (17.7) |

### Mejora sobre la persistencia
Porcentaje en que el modelo reduce el error respecto de la persistencia.

*Ejemplo (ficticio):* si la persistencia tiene un error medio de 10 µg/m³ y el modelo de 8 µg/m³, la mejora es (10 − 8) / 10 = 20 %.

### Umbral X
Mejora mínima que el modelo debe alcanzar para considerarse útil. En el notebook, X se calcula con datos de validación de 2022 a 2024 y se congela antes de evaluar 2025.

*Ejemplo (ficticio):* si el peor año de validación da una mejora de 17,6 % y la hipótesis pide al menos 15 %, el criterio se cumple.

*Dónde:* sección 17.5 y 17.6.

### Gradient boosting
Familia de modelos que construye muchos árboles de decisión pequeños, cada uno corrigiendo los errores del anterior.

*Ejemplo (ficticio):* el primer árbol predice el PM2.5 con la hora del día; el segundo corrige el error que dejó el primero usando la temperatura; así sucesivamente.

*Dónde:* `HistGradientBoostingRegressor` de scikit-learn. LightGBM aparece en el anteproyecto pero no se usa aún.

### Un modelo por horizonte
Entrenar un modelo separado para cada horizonte (24 h, 48 h).

*Ejemplo:* el modelo de 24 h y el de 48 h tienen parámetros distintos, porque predicen cosas distintas.

### Días sobre el umbral
Días cuyo promedio de 24 horas de PM2.5 supera 15 µg/m³ (guía diaria de la OMS de 2021).

*Ejemplo (ficticio):* si un día tiene 23 horas válidas con promedio 16,2 µg/m³, supera el umbral. Si tiene solo 10 horas válidas, no es un día válido y no se evalúa.

*Dónde:* sección 16 y `reports/auditoria/dias_superan_15ugm3_estacion_anio.csv`.

### Día válido
Día con al menos 18 horas válidas de PM2.5. Es un supuesto propio del proyecto, no de la OMS.

*Ejemplo (ficticio):* un día con 18 horas válidas entra al cálculo. Uno con 17 no entra. La sección 16 muestra cómo cambia el resultado con otros criterios.

---

## 6. Evaluación y métricas

### Error absoluto medio (MAE)
Promedio de las diferencias absolutas entre predicción y valor real.

*Ejemplo (ficticio):* si los errores de tres horas son 2, −4 y 3 µg/m³, sus valores absolutos son 2, 4 y 3. El MAE es (2 + 4 + 3) / 3 = 3 µg/m³.

### Raíz del error cuadrático medio (RMSE)
Raíz del promedio de los errores al cuadrado. Penaliza más los errores grandes que el MAE.

*Ejemplo (con los mismos errores):* el RMSE es √((4 + 16 + 9) / 3) ≈ 3,27 µg/m³. Un error de 10 pesa mucho más en el RMSE que en el MAE.

### Precisión, recall y F1
Para clasificar días como "sobre el umbral" o no:

- **Precisión:** de los días que el modelo marcó, cuántos sí superaron el umbral.
- **Recall (sensibilidad):** de los días que superaron el umbral, cuántos detectó el modelo.
- **F1:** media armónica de ambas. Vale 1 si es perfecto.

*Ejemplo (ficticio):* hay 10 días reales sobre el umbral. El modelo marca 8, de los cuales 6 son correctos. Precisión = 6/8 = 75 %. Recall = 6/10 = 60 %. F1 = 2 × 0,75 × 0,60 / (0,75 + 0,60) ≈ 66,7 %.

*Dónde:* Objetivo 5 del anteproyecto.

### Puntaje de Brier
Mide qué tan bien calibradas están las probabilidades. Es el error cuadrático medio entre la probabilidad predicha y el resultado (0 o 1).

*Ejemplo (ficticio):* el modelo dice 80 % de probabilidad y el día sí supera el umbral. El error es (0,8 − 1)² = 0,04. Si el día no lo supera, el error es (0,8 − 0)² = 0,64. Menos es mejor.

*Dónde:* el Informe 1 (I-9) pide agregarlo, porque el anteproyecto promete probabilidades y ningún indicador las evalúa.

### Probabilidad de excedencia
Probabilidad de que el valor real supere un umbral.

*Ejemplo:* "probabilidad de 70 % de superar 15 µg/m³ mañana" es una probabilidad de excedencia.

---

## 7. Incertidumbre e intervalos

### Intervalo de predicción
Rango en el que se espera que caiga el valor real con cierta probabilidad.

*Ejemplo (ficticio):* "PM2.5 entre 12 y 20 µg/m³, con 90 % de confianza" es un intervalo de predicción.

### Predicción conforme
Método que construye intervalos de predicción con garantía de cobertura, usando errores pasados como calibración.

*Ejemplo (ficticio):* si el 90 % de los errores históricos está dentro de ±4 µg/m³, el intervalo conforme será ±4 µg/m³ para la siguiente predicción.

*Dónde:* Objetivo 4 del anteproyecto. Ver [intercambiabilidad](#intercambiabilidad) para la limitación.

### Nivel nominal de cobertura
Porcentaje que el intervalo debe contener el valor real. El proyecto fija 90 %.

*Ejemplo (ficticio):* si de 100 horas el intervalo contiene el valor real en 88, la cobertura observada es 88 %, por debajo del nominal de 90 %.

### Intercambiabilidad
Supuesto de que el orden de los datos no importa. La predicción conforme estándar lo necesita.

*Ejemplo:* en una serie de PM2.5, el valor de hoy depende del de ayer. Si se barajan las horas, el supuesto se rompe. Por eso el anteproyecto debe usar una variante para series temporales (ACI, EnbPI o calibración cronológica).

*Dónde:* Informe 1, I-10.

### Calibración cronológica
Ajustar el intervalo con datos anteriores al período que se evalúa, respetando el orden del tiempo.

*Ejemplo (ficticio):* calibrar con los errores de 2022–2024 y evaluar en 2025, sin barajar.

---

## 8. Riesgos de validez

### Sesgo de selección
Elegir solo las estaciones o años donde el resultado es favorable.

*Ejemplo:* si solo se usa 2024–2025 porque ahí hay pronósticos externos, se pierden los años con otras condiciones de emisiones.

### Cambio de régimen
Cambio del comportamiento de la serie a lo largo del tiempo.

*Ejemplo:* en 2025 los días sobre 15 µg/m³ bajaron a 27,2 % en Centro, el valor más bajo de la serie en esa estación. Un modelo entrenado en años más altos podría subestimar.

*Dónde:* Informe 2, N-10.

### Pronóstico numérico frente a reanálisis
- **Pronóstico numérico:** modelo que predice el clima hacia adelante. Se emite en un momento dado.
- **Reanálisis (ERA5):** reconstrucción del clima pasado que usa observaciones posteriores. No es un pronóstico.

*Ejemplo:* usar ERA5 para "predecir" la temperatura de mañana infla el desempeño, porque ERA5 ya incorporó la observación de mañana.

*Dónde:* [DM-01](decisiones_metodologicas.md).

---

## 9. Archivos y reproducibilidad

### SHA-256
Huella digital de un archivo. Si cambia un solo bit, la huella cambia.

*Ejemplo:* si el RAR de PM2.5 se descarga de nuevo y su SHA-256 coincide con el anterior, el archivo es idéntico. Si el portal cambió el archivo, la huella es distinta y el pipeline lo reporta.

### Idempotencia
Ejecutar un paso varias veces produce el mismo resultado que ejecutarlo una vez.

*Ejemplo:* volver a correr la extracción no crea una segunda copia del Excel de PM2.5.

*Dónde:* plan de acción, fase 3.

### Caché de extracción (`.pkl`)
Copia rápida de un Excel en formato binario de pandas. Se reutiliza si el hash no cambió. Depende de la versión de pandas.

*Ejemplo:* si cambias de pandas 2 a pandas 3, borra `data/interim/cache/` porque los `.pkl` pueden no cargar.

### Inventario de fuentes
Tabla con una fila por archivo descargado: nombre, URL, tamaño, fecha y SHA-256.

*Ejemplo:* la fila de `PM2.5.rar` registra la fecha de descarga y un hash de 64 caracteres hexadecimales.

### Notebook monolítico
Notebook que contiene toda la lógica en celdas, sin módulos reutilizables.

*Ejemplo:* la función de normalización de estaciones vive en una celda y no se puede importar desde otro script. Por eso el Informe 2 recomienda moverla a `src/calidad_aire/`.

*Dónde:* [DM-12](decisiones_metodologicas.md).

### Test de no fuga
Prueba automática que altera los datos desde el instante de emisión en adelante y verifica que los predictores no cambian.

*Ejemplo (ficticio):* si al alterar el PM2.5 de las 16:00 del día D el predictor de las 00:00 del día D sigue igual, no hay fuga.

*Dónde:* sección 17.3 del notebook `final_v3`.
