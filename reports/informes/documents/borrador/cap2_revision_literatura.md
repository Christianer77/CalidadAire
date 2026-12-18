<!-- BORRADOR 4ta versión. Capítulo 2. La lista de referencias está en referencias_bibliograficas.md y el registro de búsqueda en anexo_a_busqueda_bibliografica.md. El apéndice "Trazabilidad de cifras" no va al documento final. -->

# CAPÍTULO 2: REVISIÓN DE LITERATURA

## 2.1 Estado del arte

La revisión reúne diez trabajos publicados entre 2021 y 2026: siete sobre Quito, dos de ciudades latinoamericanas (Curitiba, Brasil, y Huachac, Junín, Perú) y uno de India (Chintalapudi et al., 2026), incorporado por su aporte metodológico en predicción conforme. Se suman seis estudios incluidos por su relevancia regional: Valencia et al. (2020), como antecedente de modelación en Quito; cuatro estudios de pronóstico de PM2.5 en Bogotá y en el Valle de Aburrá (Medellín), publicados entre 2018 y 2023; y un estudio sobre Cuenca (Buestán Andrade et al., 2025). De ellos, Valencia et al. (2020), Franceschi et al. (2018) y Baena Salazar et al. (2019) son anteriores a 2021. Los estudios de ciudades andinas se incorporaron a partir de una búsqueda ampliada cuyo registro consta en el Anexo A. La revisión no es sistemática. Las afirmaciones de ausencia que siguen se refieren a los estudios revisados y a las búsquedas realizadas, y no excluyen que existan trabajos no indexados, en particular en repositorios institucionales ecuatorianos.

### La línea determinista: modelación y pronóstico por simulación

Valencia et al. (2020) aplicaron el Urban Background Model a datos de Quito de 2008 a 2010. Según el resumen consultado, el modelo reprodujo de forma aceptable casi todos los contaminantes, con la excepción del dióxido de azufre, y los autores indican que los datos de emisión necesitan revisión. Se trata de un ejercicio de modelación evaluado contra observaciones pasadas, no de un pronóstico con antelación. Su hallazgo muestra que la calidad del inventario de emisiones condiciona su ejercicio de modelización.

Parra (2025) aplicó WRF-Chem a los episodios de combustión y pirotecnia de fin de año. Según el resumen del artículo, los registros de calidad del aire de comienzos de 2020 a 2025 oscilaron entre 13,4 y 217,8 µg/m³ (niveles máximos medios de 24 horas), la mayoría por encima de 15,0 µg/m³. El trabajo elaboró mapas de emisión de alta resolución y los propuso como insumo para pronósticos preventivos, lo que lo convierte, entre los estudios revisados, en el antecedente local que plantea de forma explícita un uso anticipatorio. La ejecución de modelos de transporte químico como WRF-Chem puede demandar recursos de cómputo y de calibración considerables, y el estudio se centra en un tipo de evento específico.

### La línea empírica en Quito

Zalakeviciute et al. (2021) emplearon *gradient boosting* para estimar el efecto del paro nacional de octubre de 2019 sobre la calidad del aire de Quito, con reducciones de entre 31,5 % y 32,4 % en dióxido de nitrógeno y de entre 15,6 % y 19,9 % en monóxido de carbono. Chau et al. (2022) compararon seis arquitecturas (redes convolucionales, redes de memoria de corto y largo plazo [LSTM, por sus siglas en inglés], redes recurrentes simples, recurrentes bidireccionales, unidades recurrentes con compuertas y *gradient boosting*) sobre cinco contaminantes durante el confinamiento por COVID-19, con ventaja para las arquitecturas LSTM y bidireccionales. Ambos estudios tenían como propósito reconstruir escenarios pasados para aislar el efecto de una intervención, no anticipar concentraciones futuras.

Rybarczyk et al. (2025a) aplicaron *convergent cross mapping* a datos de cuatro distritos de Quito (Belisario, Cotocollao, Carapungo y El Camal) en dos ventanas de tiempo, 2004–2005 y 2022–2024. Encontraron una relación bidireccional entre el PM2.5 y la humedad relativa que cambió entre ambas ventanas: en la primera predominaba el efecto de la humedad sobre el PM2.5 y en la segunda el inverso. Rybarczyk et al. (2025b) aplicaron el mismo enfoque al efecto del PM2.5 sobre la isla de calor urbana; la relación causal se confirmó en las zonas más urbanizadas, lo que los autores interpretan como un posible efecto umbral no lineal. Estos trabajos aportan fundamento para seleccionar variables en un modelo predictivo local, pero no construyen uno.

### Estudios predictivos en repositorios institucionales ecuatorianos

Mora González (2023) desarrolló en la Pontificia Universidad Católica del Ecuador un modelo para predecir el nivel de contaminación del aire en Quito, y comparó regresión lineal, máquinas de soporte vectorial, árboles de decisión, vecinos más cercanos y redes neuronales. Galárraga Salinas (2026), en la Universidad Politécnica Salesiana, trabajó con 52.578 observaciones horarias de la estación El Camal del período 2020–2025; su mejor modelo, XGBoost, alcanzó un error absoluto medio de 5,438 µg/m³ y un coeficiente de determinación de 0,402. El desempeño informado es moderado; el estudio no permite determinar si se debe al algoritmo, a la formulación del problema o a las variables.

### Formulación diagnóstica y operativa en los estudios empíricos locales

Los resúmenes consultados de los estudios predictivos locales (Mora González, 2023; Galárraga Salinas, 2026) no precisan si las covariables meteorológicas corresponden a la misma hora que la concentración estimada o a un instante anterior a la emisión del pronóstico, ni el horizonte de pronóstico. Si correspondieran a la misma hora, el horizonte efectivo de esos modelos sería nulo, porque las mediciones meteorológicas de un instante no están disponibles antes de que ese instante ocurra.

Esto no constituiría un defecto de los trabajos citados: sus formulaciones pueden ser adecuadas para objetivos explicativos. El problema aparece cuando los resultados se leen como evidencia de capacidad de pronóstico operativo. En la literatura revisada no se halló un estudio sobre Quito que haya planteado el problema en esos términos.

### Evidencia desde otras ciudades andinas y latinoamericanas

Dado que la literatura local revisada no cubre el escenario operativo, resulta pertinente examinar estudios de ciudades con condiciones parecidas. En Colombia existen pronósticos de PM2.5 a un día o más. Según los resúmenes consultados, Franceschi et al. (2018) pronosticaron el promedio de las próximas 24 horas de PM10 y PM2.5 en estaciones de Bogotá con redes neuronales, análisis de componentes principales y agrupamiento k-means, con datos de 2010 a 2015. Casallas et al. (2022) entrenaron una red LSTM con siete años de la red de monitoreo de Bogotá para pronosticar variables meteorológicas y PM2.5 a 24 horas, y la proponen como insumo de alerta temprana, según el resumen consultado. En el Valle de Aburrá, Baena Salazar et al. (2019) pronosticaron con una red neuronal la concentración diaria de PM2.5 con un día de anticipación, con datos de tres estaciones y orientada a eventos críticos, y Pérez-Carrasquilla et al. (2023) pronosticaron el promedio de 24 horas de PM2.5 hasta cuatro días antes en 19 estaciones, con bosques aleatorios (*Random Forest*) y *gradient boosting* frente a una regresión lineal. Estos últimos autores usan además observaciones en tiempo real, pronósticos meteorológicos globales, profundidad óptica de aerosoles y focos de incendio, esto es, información externa que este proyecto descarta.

Buestán Andrade et al. (2025) compararon redes LSTM, de unidades recurrentes con compuertas y transformadores para predecir el índice de calidad del aire de Cuenca, con datos de una estación de 2022; la red LSTM alcanzó un coeficiente de determinación de 0,701. La fuente consultada no especifica el horizonte, de modo que no es posible afirmar que se trate de un pronóstico a 24 o 48 horas. En los resúmenes consultados de los cinco estudios no se describe una comparación pareada entre un escenario diagnóstico y uno operativo.

Chaves et al. (2024) desarrollaron para Curitiba, Brasil, un sistema con bosques aleatorios para el pronóstico diario y redes LSTM para el pronóstico horario a una hora, con datos de 2020 a 2022. La altura de la capa límite planetaria, procedente del reanálisis atmosférico ERA5, resultó la variable de mayor peso. Los autores reportan exactitudes de 99,37 % para el modelo diario y de 99,71 % para el horario, derivadas del error porcentual absoluto medio; en el mismo estudio, una línea base ingenua horaria alcanza 99,70 %. Esa cercanía muestra que una exactitud elevada expresada en porcentaje puede no distinguir al modelo de una referencia simple, y ayuda a justificar el uso de líneas base exigentes en este proyecto.

Olarte et al. (2025) estudiaron el distrito de Huachac (Junín, Perú). Con 16.543 registros y regresión lineal regularizada (*lasso*, *ridge* y *elastic net*) para el índice PM2.5 AQI, y con humedad y temperatura como únicos regresores, obtuvieron un coeficiente de determinación ajustado de 0,1483. El resultado indica una capacidad explicativa reducida con esas dos variables, sin que el estudio permita extrapolarlo a otros conjuntos de predictores.

Respecto de la cuantificación de la incertidumbre, la predicción conforme comienza a aparecer en la producción reciente sobre contaminantes atmosféricos. Chintalapudi et al. (2026) combinaron regresión dinámica bayesiana con calibración conforme para pronosticar emisiones anuales de CH4, CO2, N2O, NOx y PM2.5 en India, con datos de inventario de 1970 a 2024. Los intervalos al 95 % cubrieron las 35 evaluaciones con origen móvil de cada contaminante, y los autores los califican de conservadores. Al operar sobre datos anuales de inventario y no sobre series horarias de monitoreo urbano, su transferencia al problema aquí planteado no es directa. Sirve como precedente de que el enfoque es aplicable al dominio.

### Vacíos identificados y contribución de este proyecto

La síntesis anterior permite delimitar cuatro vacíos, todos referidos a los estudios revisados.

El primero es que, en los estudios revisados sobre Quito, no se encontró uno que formule el problema en términos operativos ni que mida cuánto desempeño se pierde al sustituir la meteorología observada en la hora pronosticada por la información disponible hasta la emisión. Parra (2025) plantea un uso anticipatorio con un modelo de transporte químico, pero en el resumen consultado no se informa una evaluación del desempeño predictivo a 24 y 48 horas. En la literatura revisada no se halló una cuantificación de esa magnitud para Quito. Esa magnitud determina si los resultados de tipo diagnóstico son trasladables a un sistema de alerta. Este proyecto la cuantifica mediante un experimento pareado que entrena un mismo algoritmo bajo ambos escenarios, con idénticas particiones temporales.

El segundo vacío es la cuantificación de la incertidumbre. Según los resúmenes consultados, en los trabajos locales revisados las predicciones no se acompañan de un intervalo o de una probabilidad, aunque la decisión de emitir una alerta pública depende de la confiabilidad de la estimación. Chintalapudi et al. (2026) muestran que la predicción conforme es aplicable a contaminantes atmosféricos, y este proyecto adapta la inferencia conforme adaptativa a series horarias de monitoreo urbano de Quito; en los estudios revisados no se halló una aplicación equivalente en este entorno.

El tercer vacío se refiere a la evaluación. Los estudios revisados informan sobre todo métricas de error promedio o de ajuste (error absoluto medio, coeficiente de determinación, exactitud), que describen el comportamiento del modelo en el conjunto de las horas. El valor operativo de un sistema de alerta reside también en acertar los días con excedencia de un nivel de referencia. El nivel de 15 µg/m³ se supera con frecuencia, de modo que lo relevante es la calidad de la alerta y de la probabilidad, y el de 25 µg/m³ se supera en pocos días. El proyecto incorpora métricas orientadas a la decisión y compara con líneas base exigentes, entre ellas la climatología, que en los estudios revisados no se encontró aplicada al caso de Quito.

El cuarto vacío es el horizonte del pronóstico. En los estudios revisados sobre Quito no se encontró evidencia publicada sobre el desempeño alcanzable a 24 y 48 horas con series de monitoreo (registro de búsqueda en el Anexo A). En otras ciudades andinas existen estudios a un día o más (Bogotá y Valle de Aburrá), que según los resúmenes consultados no describen el diseño pareado entre escenarios; para Cuenca no se precisa el horizonte. Entre los trabajos locales revisados, unos son explicativos o contrafactuales (Zalakeviciute et al., 2021; Chau et al., 2022; Rybarczyk et al., 2025a, 2025b) y otros son predictivos sin horizonte operativo declarado en los resúmenes consultados (Mora González, 2023; Galárraga Salinas, 2026). El trabajo de Curitiba incluye un horizonte diario y otro horario a una hora.

En conjunto, la literatura revisada sobre Quito aporta evidencia sobre asociaciones entre PM2.5 y meteorología y sobre la aplicación de algoritmos de aprendizaje automático a las series de monitoreo. No ofrece, en lo revisado, evidencia sobre si esa base sostiene un pronóstico utilizable. Este trabajo mide, para dos estaciones de Quito, si esa base sostiene un pronóstico utilizable y cuánto desempeño se pierde al operar sin la meteorología de la hora pronosticada.

## 2.2 Marco teórico

**PM2.5 y niveles de referencia.** El PM2.5 reúne las partículas suspendidas de menos de 2,5 micrómetros. La OMS recomienda no superar 15 µg/m³ en el promedio de 24 horas ni 5 µg/m³ en el promedio anual (WHO, 2021). El nivel de 24 horas corresponde al percentil 99 de la distribución anual, esto es, admite tres o cuatro días de superación por año (WHO, 2021); un día aislado por encima de 15 µg/m³ no equivale a incumplir la guía, pero una frecuencia de más de 40 % de los días (Tabla 3.5) la excede ampliamente. Según el texto del Registro Oficial consultado, la norma ecuatoriana (Ministerio del Ambiente del Ecuador, 2015) fija 50 µg/m³ para el promedio de 24 horas y 15 µg/m³ para el promedio anual, y considera sobrepasada la norma cuando el percentil 98 de las concentraciones de 24 horas de un año en una estación es mayor o igual que 50 µg/m³; no se verificaron reformas posteriores a ese texto. Este trabajo usa 15 µg/m³ como umbral principal porque se superó en 46,5 % de los días válidos de Belisario y en 44,5 % de los de Centro entre 2021 y 2024. Usa 25 µg/m³ como nivel secundario, que se superó en 3,5 % y 2,8 % de los días.

**Pronóstico a uno y dos días.** El pronóstico se emite una vez al día, a las 00:00 hora local, con los datos observados hasta las 23:00 del día anterior. El horizonte de 24 horas corresponde al día siguiente completo (D+1, de 24 a 47 horas después de la emisión) y el de 48 horas al día subsiguiente (D+2, de 48 a 71 horas). Todas las horas pronosticadas tienen, por tanto, al menos 24 o 48 horas de antelación. Se entrena un modelo distinto para cada horizonte, y la hora del día objetivo entra como variable.

**Pronóstico probabilístico.** En lugar de entregar un único valor, el modelo informa un intervalo y la probabilidad de superar un umbral. Para una alerta esto importa, porque una falsa alarma tiene costo y la decisión depende de qué tan confiable es la estimación.

**Regla horaria a diaria.** La excedencia se define sobre el promedio diario: para cada día pronosticado se promedian las 24 predicciones horarias y se compara el resultado con el nivel de interés. Un día observado es válido si tiene al menos 18 de 24 horas con dato. La probabilidad de excedencia se obtiene a partir del promedio pronosticado y de los errores diarios del año de validación anterior, y se emite alerta cuando es mayor o igual que 0,5. El procedimiento se describe en el apartado 3.5.

***Gradient boosting*.** Es un conjunto de árboles de decisión pequeños que se entrenan uno tras otro, de modo que cada árbol corrige los errores del anterior. Se aplica a datos tabulares con rezagos y variables de calendario, y su entrenamiento es viable en un computador convencional. El algoritmo utilizado es LightGBM (Ke et al., 2017); la implementación HistGradientBoosting (HGB) de scikit-learn se emplea solo como contraste.

**Validación cronológica.** Los datos se ordenan en el tiempo y el modelo solo aprende de lo que ocurrió antes de lo que predice. Mezclar los datos al azar filtraría información futura, porque las horas vecinas se parecen mucho. Se reserva 2025 como prueba y se valida con una ventana expansiva por años completos, con un hueco de 48 horas entre el entrenamiento y la validación. El esquema se detalla en el apartado 3.4.

**Predicción conforme.** La predicción conforme usa una muestra de calibración para ajustar el ancho del intervalo hasta que cubra el nivel nominal (por ejemplo, 90 %) sin suponer una distribución de los errores. Su garantía de cobertura exige que los datos sean intercambiables, condición que una serie horaria de PM2.5 no cumple por su autocorrelación, estacionalidad y posibles cambios de distribución. Por ello se calibra con los errores del año de validación anterior y se aplica la inferencia conforme adaptativa (ACI; Gibbs y Candès, 2021), que corrige el nivel de error a medida que se observan los errores y mantiene la cobertura promedio de largo plazo aun cuando la distribución cambie. Como el resultado de un pronóstico se conoce solo 24 o 48 horas después, la corrección usa únicamente errores ya observados al emitir. La cobertura se verifica fuera de muestra y no se da por garantizada.

**Escenario diagnóstico y operativo.** En el escenario diagnóstico, el modelo recibe la meteorología observada en la misma hora que pronostica, dato que no existe al emitir. En el operativo solo recibe lo disponible hasta la emisión. Este trabajo entrena el mismo algoritmo en ambos escenarios, con las mismas particiones, para medir cuánto desempeño se pierde al pasar de uno a otro.

**Líneas base.** Se emplean cuatro referencias.

- *Persistencia:* usa como pronóstico el valor observado a la misma hora del último día completo disponible al emitir (el día anterior a la emisión).
- *Climatología:* usa el promedio histórico de PM2.5 de la estación para el mismo mes y la misma hora del día, calculado solo con los años de entrenamiento de cada pliegue. Representa el ciclo habitual de la contaminación y permite saber si el modelo aprende algo más allá de él.
- *Modelo estadístico:* regresión lineal por mínimos cuadrados ordinarios, con los mismos predictores operativos e indicadoras de hora y mes.
- *Modelo diagnóstico:* el mismo algoritmo y los mismos hiperparámetros del modelo operativo, con la meteorología de la hora objetivo como variables adicionales; no es operativo.

**Métricas.** El error se mide con el error absoluto medio (MAE) y la raíz del error cuadrático medio (RMSE). La mejora porcentual del modelo respecto de una referencia es 1 − MAE_modelo / MAE_referencia. Los intervalos se evalúan por cobertura empírica y amplitud media. Las alertas se evalúan con precisión, exhaustividad y F1. Las probabilidades se evalúan con el puntaje de Brier (Brier, 1950), BS = (1/N) Σ (p_i − o_i)², donde p_i es la probabilidad pronosticada y o_i vale 1 si el día superó el nivel y 0 si no, y con el puntaje de habilidad de Brier, BSS = 1 − BS / BS_ref, que es positivo cuando el modelo mejora a la referencia. Las referencias del BSS son la frecuencia climatológica de excedencia de cada estación y mes, calculada con los años de entrenamiento del pliegue, y la persistencia diaria expresada como probabilidad 0 o 1.

**Evaluación de los dos niveles de excedencia.** El nivel de 15 µg/m³ es el principal y se evalúa con F1 frente a la persistencia y con Brier y BSS. El nivel de 25 µg/m³ se evalúa de forma descriptiva con Brier y BSS, sin F1 y sin criterio de aprobación, porque se supera en pocos días y con tan pocos casos el F1 es inestable. El Brier usa todos los días, y no solo los eventos, y mide la calidad de la probabilidad y no la de una alerta con corte fijo. La decisión se justifica en el apartado 3.5.

**Márgenes X y Z.** La hipótesis compara el MAE del modelo con dos líneas base mediante dos márgenes: X frente a la persistencia y Z frente a la climatología. Ambos se fijan con la misma regla y solo con la validación de 2022 a 2024, antes de evaluar 2025. La regla toma el peor caso del percentil 10 de la mejora del MAE obtenida por remuestreo en bloques y redondea hacia abajo. Si el valor antes de redondear no es positivo, no se demuestra superioridad y no se agrega una tolerancia posterior. El procedimiento y su resultado se presentan en el apartado 3.4.

## 2.3 Terminología

La Tabla 2.1 reúne los términos y siglas que se usan en el documento.

**Tabla 2.1**

*Glosario de términos del proyecto*

| Término | Definición |
|---|---|
| OMS / WHO | Organización Mundial de la Salud (en inglés, World Health Organization). Las citas usan la sigla WHO por la edición consultada. |
| REMMAQ | Red Metropolitana de Monitoreo Atmosférico de Quito, de la Secretaría de Ambiente del Distrito Metropolitano de Quito. Fuente de todos los datos del proyecto. |
| PM2.5 | Material particulado fino, de partículas de menos de 2,5 micrómetros; se expresa en µg/m³. |
| Hora-estación | Unidad de análisis: una estación durante una hora. La base tiene 87.648. |
| QA/QC | Aseguramiento y control de calidad: reglas que deciden si un valor es utilizable. Un valor invalidado conserva su dato original y su motivo; no se elimina la fila. |
| Día válido | Día con al menos 18 horas de PM2.5 con dato. Criterio propio del proyecto. |
| Día con excedencia | Día cuyo promedio de 24 horas de PM2.5 supera un nivel de referencia (15 o 25 µg/m³). |
| Emisión | Momento en que se emite el pronóstico: las 00:00 del día D. |
| Horizonte D+1 (24 h) y D+2 (48 h) | Día siguiente completo (de 24 a 47 horas después de la emisión) y día subsiguiente completo (de 48 a 71 horas). |
| Rezago | Valor de una variable en un instante anterior, por ejemplo la misma hora de un día previo. |
| Fuga de información | Uso, al entrenar o evaluar, de un dato que no existiría al emitir el pronóstico. Produce resultados mejores que los reales. |
| Escenario operativo | Pronóstico con solo la información disponible al emitir. |
| Escenario diagnóstico | Pronóstico que además usa la meteorología de la hora que se estima, dato que no existe al emitir; sirve solo como referencia. |
| Persistencia | Línea base: el valor observado a la misma hora del último día completo disponible al emitir. |
| Climatología | Línea base: promedio de PM2.5 de cada estación por mes y hora del día, calculado con los años de entrenamiento. |
| *Gradient boosting* | Conjunto de árboles de decisión pequeños entrenados en secuencia; cada uno corrige los errores del anterior. LightGBM es la implementación utilizada. |
| HGB | HistGradientBoosting: implementación de *gradient boosting* de scikit-learn, usada como contraste. |
| MAE | Error absoluto medio: promedio de las diferencias absolutas entre predicción y valor observado. |
| RMSE | Raíz del error cuadrático medio; penaliza más los errores grandes que el MAE. |
| Mejora porcentual | 1 − MAE_modelo / MAE_referencia. |
| Remuestreo por bloques (*bootstrap*) | Procedimiento que remuestrea bloques de días completos para medir cuánto varía un resultado por azar, respetando la dependencia temporal. |
| Percentil 10 | Valor bajo el cual queda el 10 % de las remuestras; se usa como medida prudente de la mejora. |
| Margen X y margen Z | Mejora mínima exigida frente a la persistencia (X) y a la climatología (Z), fijada con la validación 2022–2024. |
| Ventana expansiva | Esquema en que cada pliegue entrena con todos los años anteriores al año evaluado. |
| Hueco | Intervalo de 48 horas entre el final del entrenamiento y el inicio de la validación. |
| Evaluación única | Evaluación de 2025 que se realiza una sola vez, con la configuración congelada. |
| Predicción conforme | Método que construye intervalos usando errores de calibración, sin suponer una distribución de los errores. |
| Inferencia conforme adaptativa (ACI) | Variante que ajusta el nivel de error a medida que se observan los errores, para series con cambio de distribución. |
| Cobertura y amplitud | Proporción de valores observados dentro del intervalo y ancho medio del intervalo. |
| Probabilidad de excedencia | Probabilidad de que el promedio diario de PM2.5 supere un nivel (15 o 25 µg/m³). |
| Alerta | Aviso que se emite cuando la probabilidad de excedencia es mayor o igual que 0,5. |
| Precisión, exhaustividad y F1 | De los días en alerta, proporción que superó el nivel; de los días que lo superaron, proporción detectada; y la media armónica de ambas. |
| Puntaje de Brier (BS) | Error cuadrático medio entre la probabilidad pronosticada y el resultado (0 o 1). Menor es mejor. |
| BSS | Puntaje de habilidad de Brier: 1 − BS / BS_ref. Positivo si el modelo mejora a la referencia. |

*Nota.* Elaboración propia.

---

## Apéndice de trabajo: Trazabilidad de cifras (Capítulo 2) — no va al documento final

| Cifra en el texto | Archivo de origen | Columna o clave |
|---|---|---|
| 46,5 % (Belisario) y 44,5 % (Centro) de días sobre 15 µg/m³, 2021–2024; 3,5 % y 2,8 % sobre 25 µg/m³ | `reports/auditoria/dias_sobre_15_y_25_por_estacion_anio_2021_2024.csv` | `PCT_SOBRE_15`, `PCT_SOBRE_25` (filas `ANIO` = 2021-2024) |
| "Más de 40 % de los días" | ídem | `PCT_SOBRE_15` (44,5 y 46,5) |
| 18 horas por día válido | `reports/auditoria/configuracion_etapa2_congelada.json` | `excedencia.horas_minimas_dia_valido` |
| Corte de alerta 0,5; niveles 15 y 25; nivel 90 % | ídem | `excedencia.corte_alerta`; `excedencia.umbral_*`; `intervalos.*` |
| Hueco de 48 h; 2025 reservado | ídem | `particiones.*` |
| Literatura (cifras de artículos) | `reports/informes/documents/borrador/referencias_verificadas.md` | Parra: 13,4 y 217,8 (fila 7); Galárraga: 52.578, 5,438, 0,402 (fila 4); Olarte: 16.543, 0,1483 (fila 6); Chaves: 99,37 %, 99,71 %, 99,70 % (fila 2); Chintalapudi: 35 evaluaciones, datos hasta 2024 (fila 3); Zalakeviciute (fila 10); Pérez-Carrasquilla: 19 estaciones, hasta cuatro días (D.1); Buestán Andrade: R² 0,701, datos de 2022 (D.5) |
| Valores OMS (15 y 5 µg/m³; 3–4 días) y norma ecuatoriana (50 y 15; percentil 98) | `referencias_verificadas.md` | secciones A2 y A4 |

**Cambios de cifras respecto de la 3ra versión en este capítulo**

- Parra (2025): "concentraciones horarias de PM2.5 entre 13,4 y 217,8 µg/m³" se corrigió a "niveles máximos medios de 24 horas al inicio de cada año"; "93 % de las mediciones por encima de la guía" se retiró (no localizado en el texto verificado).
- Rybarczyk et al. (2025a): "veinte años de datos horarios de cuatro estaciones" se corrigió a dos ventanas (2004–2005 y 2022–2024) en cuatro distritos.
- Chaves et al. (2024): "horizonte limitado a una hora" se corrigió (hay un modelo diario); la "exactitud superior a 99 %" se precisó.
- Olarte et al. (2025): se retiraron la altitud de 3.275 m y la conclusión atribuida a los autores (no verificadas); R² ajustado 0,148 se precisó como 0,1483.
- Galárraga Salinas (2026): se retiraron "mayor volumen de datos" y la inferencia sobre el techo del algoritmo (no verificadas).
- Chintalapudi et al. (2026): siete autores y número de artículo 23.
- Se retiró la Tabla 2.1 de la versión de trabajo anterior (márgenes X y Z): pasa al apartado 3.4 (Tabla 3.11).
