# Plan de respuesta a las observaciones del anteproyecto (2da. versión)

**Proyecto:** Pronóstico probabilístico de PM2.5 a 24 y 48 horas en Quito mediante aprendizaje automático **Fecha del análisis:** 23 de octubre de 2026 **Documentos base:** Anteproyecto (2da. versión), Observaciones (2da. versión), Observaciones (1ra. versión) y `notebooks/Project_CalidadAire_final.ipynb`

**Cómo leer este documento.** Cada observación tiene tres partes: qué dice el anteproyecto hoy, qué se hace y el texto propuesto. Los textos propuestos van en bloques de cita. Lo que está entre corchetes `[...]` es un dato que el grupo debe confirmar antes de entregar. Las cifras salen del notebook, salvo las que se indican como calculadas aparte (ver sección 10).

---

## Resumen

| \# | Observación | Dónde cambia | Acción principal | Estado |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Retirar Open-Meteo | Págs. 1, 2, 3, 11 y 12 | Quitar restos de "pronósticos meteorológicos", "experimento pareado" y "72 horas" | Texto listo, 1 dato por confirmar |
| 2 | Marco teórico | Cap. 2 | Añadir apartado 2.2 con los conceptos que usa el proyecto | Texto listo |
| 3 | Hipótesis | Cap. 1 | Nombrar línea base y margen mínimo, en ambos horizontes | Texto listo, margen provisional |
| 4 | Objetivos y alertas | Cap. 1 | Un verbo, un indicador y un plazo por objetivo | Texto listo |
| 5 | Datos efectivos y días sobre el umbral | Cap. 3 (Dataset) | Incluir faltantes, variables y porcentaje de días | Texto listo con cifras |
| 6 | Fuentes del estado del arte | Cap. 2 y referencias | Corregir conteo, reducir Valencia, borrar referencia sin cita | Texto listo |
| 7 | Viabilidad | Cap. 1 (justificación) | Semanas por fase y bibliotecas | Texto listo |
| 8 | Forma | Portada, numeración, referencias | Renumerar, unificar 2.2, añadir URL de Mora González | Portada pendiente |

---

## Observación 1\. Retiro de Open-Meteo

**Qué dice el anteproyecto hoy.** La decisión ya está tomada en el Alcance (p. 3): "No se utilizarán pronósticos meteorológicos provenientes de Open-Meteo". Pero cuatro pasajes siguen hablando del proyecto anterior:

| Lugar | Texto que queda |
| :---- | :---- |
| Definición, último párrafo | "…que integre registros históricos… y pronósticos meteorológicos…" |
| Justificación, párrafo de la brecha | "…modelos alimentados por pronósticos meteorológicos…" |
| Vacío 1 (Estado del arte) | "…un experimento pareado que entrena un mismo algoritmo bajo ambos escenarios…" |
| Vacío 4 (Estado del arte) | "…veinticuatro, cuarenta y ocho o setenta y dos horas…" |

**Qué se hace.**

1. Añadir una frase en el Alcance que explique por qué se descartó Open-Meteo.  
2. Reescribir los cuatro pasajes para que describan lo que el proyecto sí hace.  
3. Conservar el primer vacío comparando el escenario diagnóstico (meteorología observada en la hora objetivo, como hace la literatura local) con el operativo (solo datos disponibles al emitir).  
4. Corregir el notebook, que todavía dice "24, 48 y 72 horas" en el título y en la sección 14\.

**Textos propuestos.**

*Frase para el Alcance:*

> Se descartaron los pronósticos meteorológicos de Open-Meteo porque \[CONFIRMAR: su archivo histórico no conserva pronósticos emitidos con 24 y 48 horas de antelación para Quito, y sin ese registro no se puede reconstruir un escenario operativo real\].

*Definición del proyecto, último párrafo:*

> Para abordar esta problemática se propone desarrollar un modelo de aprendizaje automático supervisado que integre registros históricos de contaminación y variables meteorológicas observadas hasta el momento de emitir el pronóstico. El modelo estimará la concentración de PM2.5 a 24 y 48 horas, junto con la probabilidad de superar el nivel guía diario.

*Justificación, párrafo de la brecha (reemplaza las dos últimas oraciones):*

> Comparar esos resultados con un modelo que solo usa información disponible al emitir el pronóstico permitirá establecer si la predicción operativa es viable con los datos existentes. El resultado mostrará si los enfoques actuales tienen limitaciones importantes o si la ciudad puede avanzar hacia un sistema de alerta.

*Vacío 1:*

> El primero y principal es que ningún estudio sobre Quito ha formulado el problema en términos operativos. Los trabajos locales explican la concentración con la meteorología observada en la misma hora, un dato que no existe antes de que esa hora ocurra (escenario diagnóstico). Este proyecto entrena el mismo algoritmo en ese escenario y en el operativo, donde solo entran datos disponibles al emitir el pronóstico, y mide cuánto desempeño se pierde al pasar de uno a otro. Esa magnitud decide si los resultados publicados sirven para un sistema de alerta, y hoy se desconoce.

*Vacío 4 (última oración):*

> No existe evidencia publicada sobre el desempeño alcanzable a veinticuatro y cuarenta y ocho horas en un contexto andino de altura, que es el rango temporal en que una medida preventiva puede organizarse. Este proyecto aborda ese rango de forma explícita.

**Resuelto (ver sección 9, punto 2).** Se incluye un modelo diagnóstico de referencia: el mismo algoritmo, las mismas particiones y el mismo presupuesto de ajuste, con la meteorología observada en la hora objetivo como variable adicional. Se evalúa solo con error puntual (MAE y RMSE), sin intervalos ni alertas, y se suma al objetivo 3\. No cambia la hipótesis.

---

## Observación 2\. Marco teórico

**Qué dice el anteproyecto hoy.** El Capítulo 2 pasa del estado del arte (numerado 2.2) directamente a la descripción de los datos (también 2.2). Conceptos como probabilidad de excedencia, predicción conforme o Brier skill score aparecen sin haberse definido.

**Qué se hace.**

1. Crear el apartado **2.2 Marco teórico**, breve, con ocho conceptos.  
2. Mover la descripción de los datos al Capítulo 3.2, donde el bosquejo ya la ubica.  
3. Citar fuentes de teoría. Las que siguen son candidatas conocidas, pero deben verificarse antes de incluirlas:  
   - Friedman (2001), *Greedy function approximation: a gradient boosting machine*, Annals of Statistics.  
   - Vovk, Gammerman y Shafer (2005), *Algorithmic Learning in a Random World*.  
   - Brier (1950), *Verification of forecasts expressed in terms of probability*, Monthly Weather Review.  
   - Gneiting y Raftery (2007), *Strictly proper scoring rules, prediction, and estimation*, JASA.  
   - OMS (2021), *Directrices mundiales de la OMS sobre la calidad del aire*.

La regla de los últimos 5 años que aplicó el tutor se refirió al estado del arte. Conviene preguntarle si también rige para fuentes teóricas clásicas.

**Texto propuesto.**

> ### 2.2 Marco teórico

> **PM2.5 y niveles de referencia.** El PM2.5 reúne las partículas suspendidas de menos de 2,5 micrómetros. La OMS (2021) recomienda no superar 15 µg/m³ en el promedio de 24 horas ni 5 µg/m³ en el promedio anual. La norma ecuatoriana (Acuerdo Ministerial 097-A de 2015, Anexo 4 del Libro VI del TULSMA) fija 50 µg/m³ para el promedio de 24 horas y 15 µg/m³ para el promedio anual. Este trabajo usa 15 µg/m³ como umbral principal porque, entre 2021 y 2025, se superó en 45,2 % de los días válidos de Belisario y en 41,0 % de los de Centro. Esa frecuencia deja eventos suficientes para evaluar.  
>   
> **Pronóstico a uno y dos días.** El pronóstico se emite una vez al día, a las 00:00 hora local, con los datos observados hasta las 23:00 del día anterior. El horizonte de 24 horas corresponde al día siguiente completo (de 24 a 47 horas después de la emisión) y el de 48 horas al día subsiguiente (de 48 a 71 horas). Así, todas las horas pronosticadas tienen al menos 24 o 48 horas de antelación. Se entrena un modelo distinto para cada horizonte y la hora del día objetivo entra como variable.  
>   
> **Pronóstico probabilístico.** En lugar de entregar un único valor, el modelo informa un intervalo y la probabilidad de superar un umbral. Para una alerta eso importa, porque una falsa alarma tiene costo y la decisión depende de qué tan confiable es la estimación.  
>   
> **Gradient boosting.** Es un conjunto de árboles de decisión pequeños que se entrenan uno tras otro, y cada árbol corrige los errores del anterior (Friedman, 2001). Funciona bien con datos tabulares, rezagos y variables de calendario, y se entrena en un computador convencional.  
>   
> **Validación cronológica.** Los datos se ordenan en el tiempo y el modelo solo aprende de lo que ocurrió antes de lo que predice. Mezclar los datos al azar filtraría información futura, porque las horas vecinas se parecen mucho. Se reserva 2025 como prueba y, dentro de 2021–2024, se separan tramos finales para validación y calibración \[DEFINIR fechas\].  
>   
> **Predicción conforme.** Usa una muestra de calibración para ajustar el ancho del intervalo hasta que cubra el nivel nominal (por ejemplo 90 %) sin suponer una distribución de los errores (Vovk et al., 2005). En series temporales ese ajuste no está garantizado del todo, por lo que la cobertura se verifica fuera de muestra.  
>   
> **Escenario diagnóstico y operativo.** En el escenario diagnóstico el modelo recibe la meteorología observada en la misma hora que pronostica, un dato que no existe al emitir. En el operativo solo recibe lo disponible hasta la emisión. Este trabajo entrena el mismo algoritmo en ambos escenarios, con las mismas particiones, para medir cuánto desempeño se pierde al pasar de uno a otro.  
>   
> **Líneas base y métricas.** La persistencia usa como pronóstico el valor observado a la misma hora del último día completo disponible al emitir (el día anterior a la emisión), y la persistencia estacional el valor observado a la misma hora una semana (168 horas) antes de la hora objetivo. El error se mide con MAE y RMSE. Los intervalos se evalúan por cobertura y amplitud. Las alertas se evalúan con precisión, exhaustividad y F1, y con el Brier score y el Brier skill score (Brier, 1950), que compara el Brier score del modelo con el de una referencia: un valor mayor que cero indica mejora.

---

## Observación 3\. Hipótesis

**Qué dice el anteproyecto hoy (p. 5).** La hipótesis pide un MAE "inferior al de una línea base temporal de referencia predefinida en al menos uno de los horizontes". Es fácil de cumplir: basta ganar en un horizonte por cualquier diferencia.

**Qué se hace.**

1. Nombrar la línea base: **persistencia**, con su definición exacta: la misma hora del último día completo observado al emitir a las 00:00.  
2. Pedir mejora en **ambos** horizontes con un **margen mínimo**.  
3. Fijar el margen con la validación cronológica sobre varios años (2022, 2023 y 2024), nunca con 2025\. Si se eligiera mirando la prueba, ya no sería independiente.  
4. Dejar un valor provisional para que la hipótesis sea concreta hoy.

**Por qué persistencia y no estacional.** Con la emisión a las 00:00, la persistencia repite la misma hora del día anterior (el último día completo conocido), así que captura el ciclo diario. En 2021–2024 las dos líneas base tienen un error casi igual (la diferencia es menor a 0,5 µg/m³), así que elegir la persistencia es una cuestión de claridad en la definición y no de dificultad. Quedarse con una sola evita ambigüedad en la hipótesis. Todavía no calculé ninguna línea base: el notebook actual solo cubre la Etapa 1 (datos). Hay que confirmarlo en validación.

**Texto propuesto.**

> Los modelos de gradient boosting, entrenados con registros históricos de PM2.5, covariables meteorológicas observadas hasta el instante de emisión y variables de calendario de la REMMAQ, reducen el error absoluto medio (MAE) al menos en *X* % respecto de la persistencia (la misma hora del último día completo observado al emitir a las 00:00) en promedio de las estaciones Centro y Belisario y en cada uno de los dos horizontes de pronóstico (día siguiente y día subsiguiente), en la evaluación cronológica fuera de muestra de 2025\. El valor de *X* se fija con la validación cronológica de 2022 a 2024, antes de evaluar 2025\. \[Valor provisional: *X* \= 10 %.\]

**Resuelto (ver sección 9, punto 10).** La hipótesis se evalúa con el promedio de la mejora relativa (1 − MAE del modelo / MAE de la persistencia) de las dos estaciones, una vez por horizonte. Los resultados de cada estación se reportan por separado, y el objetivo 3 exige que ninguna estación empeore frente a la persistencia.

**Dato de apoyo (decisión 4).** Error medio (MAE, µg/m³) de la persistencia del día siguiente en 2021–2024, calculado sin tocar 2025:

| Estación | 2021 | 2022 | 2023 | 2024 |
| :---- | :---- | :---- | :---- | :---- |
| Belisario | 7,89 | 9,14 | 9,42 | 9,06 |
| Centro | 7,70 | 9,01 | 8,41 | 8,51 |

Un 10 % de mejora equivale a unos 0,8 o 0,9 µg/m³, del mismo orden que lo que cambia el error de la línea base de un año a otro (hasta 1,5 µg/m³ en Belisario). Por eso el margen se calibra con varios años de validación y no con uno. Estas cifras se calcularon fuera del notebook y, antes de citarlas, deben salir de él.

---

## Observación 4\. Objetivos específicos y alertas

**Qué dice el anteproyecto hoy (págs. 5 y 6).**

- El objetivo 4 usa dos verbos: "Cuantificar… y evaluar su cobertura y amplitud".  
- Ningún objetivo tiene un indicador ni un plazo.  
- El objetivo 5 (excedencias) dice evaluar "cuando proceda", sin criterio medible. En la 1ra. versión existía un F1 ≥ 0,60 que el tutor pidió justificar, y desapareció.

**Qué se hace.** Reescribir los seis objetivos con un solo verbo, un indicador y una semana de cierre. Para el objetivo 5, usar un criterio relativo a la persistencia en lugar de un número absoluto, porque una regla sin modelo es la referencia natural: si el modelo no la supera, no aporta.

| \# | Objetivo específico | Indicador | Plazo |
| :---- | :---- | :---- | :---- |
| 1 | **Construir** un conjunto de datos horarios de la REMMAQ con PM2.5, meteorología y contaminantes auxiliares | Base de 87 648 horas-estación con cobertura documentada por variable y año | Semanas 1–2 (en gran parte hecho en la Etapa 1\) |
| 2 | **Diseñar** variables rezagadas y de calendario para predecir PM2.5 a 24 y 48 horas | Ninguna variable usa datos posteriores al instante de emisión, comprobado con una prueba automática | Semanas 3–4 |
| 3 | **Comparar** modelos de gradient boosting con la persistencia, la persistencia estacional, un modelo estadístico y un modelo diagnóstico de referencia | Tabla de MAE y RMSE por horizonte y estación, en validación y en 2025, con la diferencia de MAE entre el escenario diagnóstico y el operativo, y ninguna estación peor que la persistencia | Semanas 5–7 |
| 4 | **Cuantificar** la incertidumbre de los pronósticos con un método conforme | Cobertura empírica del intervalo al 90 % entre 85 % y 95 % en 2025, con la amplitud media reportada | Semanas 8–9 |
| 5 | **Evaluar** la capacidad de anticipar días sobre 15 µg/m³ | F1 mayor que el de la persistencia y Brier skill score mayor que cero frente a ella, en 2025 | Semana 10 |
| 6 | **Desarrollar** un prototipo de consulta de pronósticos | Muestra pronóstico, intervalo y probabilidad para ambas estaciones, e indica su alcance experimental | Semana 11 |

Los valores del indicador 4 (85–95 %) son provisionales.

**Texto de apoyo para el objetivo 5\.**

> El criterio compara el modelo con la persistencia porque esa es la regla que usaría quien no tiene modelo: repetir lo que ya ocurrió. Si el F1 y el Brier skill score no la superan, el modelo no añade valor a la decisión. Con 15 µg/m³ hay eventos suficientes para que ambas métricas sean estables: en 2025 se superó el umbral en 143 de 356 días válidos en Belisario y en 96 de 353 en Centro.

**Resuelto (ver sección 9, punto 3).** El modelo pronostica la concentración **horaria**, pero el nivel guía de 15 µg/m³ es un promedio de **24 horas**. Se acordó que los modelos horarios pronostican las 24 horas del día objetivo y que la alerta se evalúa sobre el promedio de esas horas, comparado con el promedio diario observado. La incertidumbre del promedio se calibra con los errores del promedio ya agregado, no sumando los intervalos horarios. La emisión es a las 00:00 hora local.

---

## Observación 5\. Datos efectivos y días sobre el umbral

**Qué dice el anteproyecto hoy (Dataset, págs. 11–13).** Habla de "un máximo teórico aproximadamente de 88.000 observaciones" y promete documentar la cobertura más adelante. No da faltantes, variables conservadas ni el porcentaje de días sobre el umbral. Tampoco nombra el umbral.

**Qué se hace.** Incluir en el apartado de datos (que pasa al 3.2) las cifras reales del notebook. El umbral principal queda nombrado: 15 µg/m³, la guía de 24 horas de la OMS 2021\. Se añade un segundo nivel y la norma nacional como contexto.

**Cifras del notebook.**

| Dato | Valor |
| :---- | :---- |
| Horas esperadas | 87 648 (43 824 por estación); el anteproyecto dice "aprox. 88 000" |
| Observaciones válidas de PM2.5 | 85 131 |
| PM2.5 válido, Belisario | 97,1 % |
| PM2.5 válido, Centro | 97,2 % |
| Faltantes de PM2.5 | cerca de 2,9 % |
| Huecos de 7 días o más en PM2.5 | Ninguno en ninguna estación |
| Meteorología conservada (≥ 80 % de horas válidas) | DIR, HUM, LLU, PRE, RS, TMP, VEL |
| Contaminantes auxiliares | CO, NO2, O3, SO2 |
| Excluidos | IUV y PM10 (la fuente no los publica para Centro ni Belisario) |
| Peor cobertura del año de prueba | NO2 en Centro, 2025: 68,1 % |

**Porcentaje de días sobre 15 µg/m³** (día válido \= al menos 18 horas con dato):

| Estación | 2021 | 2022 | 2023 | 2024 | 2025 | 2021–2025 |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Belisario | 28,0 % | 58,0 % | 47,9 % | 52,7 % | 40,2 % | 45,2 % |
| Centro | 30,0 % | 55,8 % | 46,8 % | 45,7 % | 27,2 % | 41,0 % |

**Texto propuesto.**

> Tras la depuración, la base consolidada tiene 87 648 horas-estación (43 824 por estación). PM2.5 cuenta con 85 131 observaciones horarias válidas: 97,1 % de las horas en Belisario y 97,2 % en Centro, es decir, faltan cerca de 2,9 % de los registros. En ninguna estación hay huecos de PM2.5 de siete días o más. Se conservan siete variables meteorológicas con al menos 80 % de horas válidas (dirección y velocidad del viento, humedad, precipitación, presión, radiación solar y temperatura) y cuatro contaminantes auxiliares (CO, NO2, O3 y SO2). El NO2 de Centro baja a 68,1 % de horas válidas en 2025, por lo que su uso se decidirá según su aporte al modelo. IUV y PM10 se excluyen porque la fuente no los publica para estas estaciones.  
>   
> Entre 2021 y 2025, el promedio diario de PM2.5 superó 15 µg/m³ en 45,2 % de los días válidos de Belisario y en 41,0 % de los de Centro. Un día es válido si tiene al menos 18 horas con dato; es un criterio propio, porque el marco de la REMMAQ no define una completitud diaria. Como esa frecuencia es alta, se añade un segundo nivel de 25 µg/m³, que se superó en 3,0 % y 2,3 % de los días. La norma ecuatoriana fija 50 µg/m³ para el promedio de 24 horas (Acuerdo Ministerial 097-A de 2015). En ninguna de las dos estaciones se superó ese valor en promedio diario, por lo que no sirve como umbral de evaluación en este período.

**Pendiente.** Los "ejemplos disponibles para cada horizonte" dependen de los rezagos que se construyan y se calculan en la Etapa 2\. No se puede citar una cifra todavía.

**Recomendación sobre el umbral.** 15 µg/m³ como principal (único con eventos suficientes para evaluar), 25 µg/m³ como análisis exploratorio con la advertencia de que en 2025 hubo solo 5 días en Belisario y 1 en Centro, y la norma nacional solo como contexto. Esto responde la sugerencia del tutor con datos en vez de ignorarla.

**Dato de contexto sobre la norma.** El texto oficial considera sobrepasada la norma de 24 horas cuando el percentil 98 de los promedios diarios del año es mayor o igual a 50 µg/m³. Con cero días sobre 50 en las dos estaciones, ese criterio no se alcanzó en 2021–2025. La norma anual (15 µg/m³) sí se habría superado: el promedio horario válido de PM2.5 fue de 16,3 µg/m³ en Belisario y 16,1 en Centro en 2022, y de 16,5 y 15,3 en 2024\. Son promedios de las horas validadas del notebook, no una evaluación oficial de cumplimiento. El nivel de "Alerta" de la misma norma para PM2.5 a 24 horas es 150 µg/m³, y el texto prevé declarar alertas cuando se esperen condiciones desfavorables en las próximas 24 horas.

---

## Observación 6\. Fuentes del estado del arte

**Qué dice el anteproyecto hoy.**

| Problema | Evidencia | Qué se hace |
| :---- | :---- | :---- |
| Conteo contradictorio | La introducción dice "cinco trabajos… Nueve corresponden… los tres restantes provienen de contextos urbanos latinoamericanos" | Corregir a 10 trabajos de 2021 a 2026: 7 de Quito, 2 latinoamericanos y 1 de India |
| Valencia (2020) | Usa datos de 2008–2010. El texto dice "Valencia aplicó… los autores" | Reducir a una frase de antecedente, fuera del conteo, y escribir "Valencia et al." |
| Referencia sin cita | Rybarczyk y Zalakeviciute (2018) está en las referencias y no aparece en el texto | Eliminarla. El tutor ya había señalado las fuentes de 2017 y 2018 en la 1ra. versión |

**Cómo salen los 10 trabajos.**

- **Quito (7):** Parra (2025), Zalakeviciute et al. (2021), Chau et al. (2022), Rybarczyk et al. (2025a), Rybarczyk et al. (2025b), Mora González (2023), Galárraga Salinas (2026).  
- **Latinoamérica (2):** Chaves et al. (2024, Curitiba) y Olarte et al. (2025, Huachac, Perú).  
- **India (1):** Chintalapudi et al. (2026), incluido por su aporte en predicción conforme.

**Textos propuestos.**

*Introducción del estado del arte:*

> La revisión reúne diez trabajos publicados entre 2021 y 2026: siete sobre Quito, dos de ciudades latinoamericanas comparables (Curitiba y Huachac, Junín) y uno de India (Chintalapudi et al., 2026), que se incorpora por su aporte metodológico en predicción conforme. La literatura específica sobre Quito es consistente, pero escasa en el punto exacto que interesa a este proyecto. Esa limitación del corpus se declara aquí de forma explícita y constituye, en sí misma, uno de los argumentos del trabajo.

*Valencia, como antecedente (primer párrafo de la línea determinista):*

> Como antecedente previo al período revisado, Valencia et al. (2020) aplicaron el Urban Background Model danés a datos de 2008–2010 y concluyeron que el inventario de emisiones de la ciudad necesita revisión. El hallazgo muestra que la calidad de los insumos condiciona cualquier ejercicio de modelización determinista en Quito.

Los pasos siguientes ya parten de Parra (2025).

**Riesgo sin cerrar.** No verifiqué que las cifras citadas coincidan con los artículos originales. Conviene cotejar antes de entregar:

- Galárraga Salinas (2026): MAE 5,438 µg/m³, R² 0,402, 52 578 observaciones.  
- Olarte et al. (2025): R² ajustado 0,148, 16 543 registros.  
- Chaves et al. (2024): exactitud superior a 99 %, horizonte de una hora.  
- Parra (2025): rango de 13,4 a 217,8 µg/m³ y 93 % de mediciones sobre la guía de la OMS.  
- Mora González (2023): qué modelos compara. La búsqueda solo devolvió la portada y el índice de la tesis.

---

## Observación 7\. Viabilidad

**Qué dice el anteproyecto hoy (págs. 3–4).** Nombra cuatro actividades en doce semanas (depuración, modelos, incertidumbre, prototipo), pero no da duración por fase, y dice "Python y sus bibliotecas científicas" sin nombrarlas.

**Qué se hace.** Repartir las doce semanas y nombrar las bibliotecas.

**Bibliotecas.** `requirements.txt` hoy solo cubre la Etapa 1 (pandas, numpy, requests, beautifulsoup4, rarfile, openpyxl, matplotlib). Faltan las de modelado, que hay que agregar:

| Biblioteca | Uso |
| :---- | :---- |
| scikit-learn | Utilidades de validación y métricas |
| LightGBM | Gradient boosting y regresión por cuantiles (decidido; XGBoost queda como alternativa si falla la integración con MAPIE, que se prueba en la semana 8\) |
| statsmodels | Modelo estadístico de referencia |
| MAPIE | Predicción conforme |
| Streamlit | Prototipo de consulta |

Probé, con una instalación en seco que no instaló nada, que todas se resuelven con tu Python 3.14.3 (MAPIE 1.6.0, LightGBM 4.7.0, XGBoost 3.4.1, statsmodels 0.15.0, Streamlit 1.66.1).

**Cronograma propuesto** (a ajustar entre los tres integrantes):

| Semanas | Fase | Entregable |
| :---- | :---- | :---- |
| 1–2 | Datos: cierre de la Etapa 1 y análisis exploratorio | Base validada y reporte de cobertura |
| 3–4 | Variables rezagadas y de calendario, líneas base | Conjunto de variables y MAE de la persistencia |
| 5–7 | Gradient boosting por horizonte con validación cronológica | Tabla comparativa de modelos |
| 8–9 | Incertidumbre conforme y probabilidad de excedencia | Intervalos al 90 % y probabilidades |
| 10 | Evaluación final en 2025 y métricas de alerta | Resultados de prueba |
| 11 | Prototipo de consulta | Prototipo funcional |
| 12 | Redacción final y sustentación | Documento y presentación |

**Texto propuesto.**

> La ejecución se organiza en doce semanas: dos para cerrar los datos, dos para las variables y las líneas base, tres para el gradient boosting, dos para la incertidumbre, una para la evaluación final, una para el prototipo y una para la redacción y la sustentación. Se usará Python con pandas y numpy para los datos, scikit-learn y LightGBM para los modelos, statsmodels para la línea base estadística, MAPIE para la predicción conforme, matplotlib para los gráficos y Streamlit para el prototipo. La base consolidada pesa 24,3 MB y cabe en la memoria de un computador convencional. La Etapa 1 ya está completa, con un notebook reproducible que descarga, valida y consolida los datos, lo que respalda la viabilidad del plan.

---

## Observación 8\. Forma

| Arreglo | Hoy | Propuesta |
| :---- | :---- | :---- |
| **Numeración del Cap. 1** | Los títulos van del 1 al 6 | 1.1 Definición del proyecto, 1.2 Justificación e importancia, 1.3 Alcance, **1.4 Objetivos e hipótesis** con 1.4.1 Objetivo general, 1.4.2 Hipótesis y 1.4.3 Objetivos específicos |
| **Bosquejo (2.1)** | Dice "Objetivo específico" en singular y no incluye la hipótesis | Corregir a plural e incluir la hipótesis |
| **Choque en el Cap. 2** | Hay "2.1 Bosquejo", "2.2 Estado del Arte" y "2.2 Dataset" | Sacar el bosquejo de la numeración (va antes del Cap. 1 o como introducción). Quedan 2.1 Estado del Arte, 2.2 Marco teórico y 2.3 Terminología. El Dataset pasa al 3.2 |
| **Mora González (2023)** | Aparece en las referencias sin URL | Añadir la URL del repositorio (ver abajo) |
| **Año de la portada** | La portada dice 2026 | Pendiente, ver abajo |
| **Detalle menor** | "CAPITULO" y "CAPÍTULO" mezclados | Unificar con tilde |

**Referencia de Mora González, formato APA:**

> Mora González, B. H. (2023). *Desarrollo de un modelo que prediga el nivel de contaminación del aire en la ciudad de Quito* \[Tesis de maestría, Pontificia Universidad Católica del Ecuador\]. Repositorio Institucional PUCE. [https\://repositorio.puce.edu.ec/server/api/core/bitstreams/2662f7d7-9cf7-4d75-b357-abed4c9de47f/content](https://repositorio.puce.edu.ec/server/api/core/bitstreams/2662f7d7-9cf7-4d75-b357-abed4c9de47f/content)

Ese enlace es una descarga directa. Conviene comprobar que abre y, si existe, usar la página de la tesis en el repositorio, que es más estable.

**Portada.** El PDF que analicé no incluye portada: la página 1 empieza en "TEMA". El tutor pidió "corregir el año 2026", pero hoy es octubre de 2026 y 2026 parece coherente con una entrega actual, así que no puedo saber qué consideró un error. Plan:

1. Revisar la plantilla oficial de carátula de la UIDE para ver qué fecha pide exactamente.  
2. Si 2026 coincide con la plantilla, mantenerlo y justificarlo con una nota breve. El propio tutor lo permite al final de su documento.  
3. Si la plantilla pide otra cosa (período académico, cohorte, fecha completa), corregir ese campo.

---

## 9\. Decisiones pendientes

| \# | Decisión | Recomendación |
| :---- | :---- | :---- |
| 1 | Motivo documentado para descartar Open-Meteo | Confirmar con la evidencia que se tuvo (periodo y disponibilidad del archivo) antes de escribir la frase |
| 2 | Incluir un modelo diagnóstico de referencia (meteorología de la hora objetivo) | **Resuelta:** sí, en forma limitada (solo MAE y RMSE; mismas particiones y presupuesto de ajuste; no cambia la hipótesis) |
| 3 | Unidad de evaluación de las alertas: concentración horaria vs. promedio diario | **Resuelta:** modelos horarios agregados a promedio diario; emisión a las 00:00 (día siguiente \= 24–47 h, día subsiguiente \= 48–71 h); persistencia \= misma hora del último día completo observado |
| 4 | Margen *X* de mejora sobre la persistencia | **Resuelta:** 10 % provisional, calibrado con varios años de validación (2022 a 2024\) antes de ver 2025\. El error de la persistencia varía hasta 1,5 µg/m³ entre años, comparable al margen mismo (≈ 0,8–0,9 µg/m³) |
| 5 | Valor de la norma nacional de PM2.5 a 24 horas | **Resuelta:** 50 µg/m³ a 24 horas y 15 µg/m³ anual, leídos en el texto del Acuerdo Ministerial 097-A (Registro Oficial, Edición Especial 387, 4 de noviembre de 2015). El 65 µg/m³ de una fuente secundaria no figura en ese texto. Falta descartar una reforma posterior |
| 6 | LightGBM o XGBoost | **Resuelta:** LightGBM como principal; XGBoost como alternativa si falla la integración con MAPIE, que se prueba en la semana 8\. El conjunto de calibración conforme se separa por fecha, no al azar como en el ejemplo de la documentación de MAPIE |
| 7 | Año de la portada | Verificar con la plantilla de la UIDE |
| 8 | Cotejar las cifras de los artículos citados | Hacerlo antes de entregar (lista en la observación 6\) |
| 9 | Fuentes teóricas del marco teórico | Preguntar al tutor si la regla de 5 años aplica a las clásicas |
| 10 | Hipótesis por estación o conjunta | **Resuelta:** promedio de la mejora relativa de las dos estaciones, por horizonte; resultados por estación reportados aparte; piso en el objetivo 3 (ninguna estación empeora frente a la persistencia) |

## 10\. Cambios sugeridos en el notebook

| Cambio | Dónde | Motivo |
| :---- | :---- | :---- |
| Cambiar "24, 48 Y 72 HORAS" por "24 Y 48 HORAS" | Título (celda 0\) | Alinear con el anteproyecto |
| Cambiar "24, 48 y 72 h" por "24 y 48 h" | Sección 14 (celda 47\) | Alinear con el anteproyecto |
| Añadir los umbrales 25 y 50 µg/m³ a la sección 16 (el 50 es la norma ecuatoriana a 24 horas; hecho) | Sección 16 | Esas cifras las calculé fuera del notebook, con el mismo criterio de día válido (≥ 18 horas); el 15 reprodujo exactamente los 788 y 719 días del notebook. Antes de citarlas en el anteproyecto deben salir del propio notebook, que ya declara "ninguna cifra está escrita a mano" |
| Añadir scikit-learn, LightGBM, statsmodels, MAPIE y Streamlit | `requirements.txt` | Cubrir la fase de modelado |

**Cifras calculadas aparte** (días con promedio diario de PM2.5 sobre cada umbral, 2021–2025):

| Umbral | Belisario | Centro |
| :---- | :---- | :---- |
| 15 µg/m³ | 788 días (45,2 %) | 719 días (41,0 %) |
| 25 µg/m³ | 53 días (3,0 %) | 40 días (2,3 %) |
| 35 µg/m³ | 0 | 2 |
| 50 µg/m³ (norma ecuatoriana, 24 h) | 0 | 0 |

