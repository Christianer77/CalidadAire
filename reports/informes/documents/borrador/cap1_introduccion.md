<!-- BORRADOR 4ta versión. Capítulo 1. El apéndice final "Trazabilidad de cifras" no va al documento final. Los anexos A y B y la lista de referencias están en archivos aparte. -->

# Bosquejo de la estructura del trabajo

*(Sección sin numerar; se ubica después del índice y antes del CAPÍTULO 1. La numeración corresponde a la plantilla UIDE y coincide con la del cuerpo del documento.)*

**CAPÍTULO 1: INTRODUCCIÓN**

- 1.1 Definición del proyecto
- 1.2 Justificación e importancia del trabajo de investigación
- 1.3 Alcance
- 1.4 Objetivo general
- 1.5 Hipótesis
- 1.6 Objetivos específicos

**CAPÍTULO 2: REVISIÓN DE LITERATURA**

- 2.1 Estado del arte
- 2.2 Marco teórico
- 2.3 Terminología

**CAPÍTULO 3: DESARROLLO**

- 3.1 Desarrollo del trabajo
- 3.2 Descripción del dataset
- 3.3 Preparación y procesamiento de datos
- 3.4 Ingeniería de características y línea base
- 3.5 Implementación y optimización de modelos
- 3.6 Predicción y evaluación

**CAPÍTULO 4: ANÁLISIS DE RESULTADOS**

- 4.1 Interpretación de variables
- 4.2 Análisis de resultados

**CAPÍTULO 5: CONCLUSIONES Y RECOMENDACIONES**

- 5.1 Conclusiones
- 5.2 Recomendaciones

**Referencias bibliográficas**

**Anexo A. Registro de la búsqueda bibliográfica**

**Anexo B. Reproducibilidad**

---

# CAPÍTULO 1: INTRODUCCIÓN

## 1.1 Definición del proyecto

En Quito, el promedio diario de material particulado fino (PM2.5) supera con frecuencia el nivel de 15 µg/m³ que la Organización Mundial de la Salud (OMS) establece como referencia para 24 horas (World Health Organization [WHO], 2021); la frecuencia se cuantifica en el apartado 1.2. En este documento, OMS designa a la organización en español, y las citas conservan la sigla WHO porque se consultó la edición en inglés de la guía. El PM2.5 recibe ese nombre porque sus partículas miden menos de 2,5 micrómetros. Quito es una ciudad andina de altura. Entre los episodios de alta emisión, Parra (2025) estudia los de combustión y pirotecnia de fin de año y informa que los niveles máximos medios de 24 horas registrados al inicio de cada año entre 2020 y 2025 variaron entre 13,4 y 217,8 µg/m³, y que la mayoría superó los 15 µg/m³.

La Red Metropolitana de Monitoreo Atmosférico de Quito (REMMAQ) opera estaciones automáticas que registran cada hora las concentraciones de los principales contaminantes y variables meteorológicas. Esos registros constituyen una fuente histórica de acceso público, cuyo aprovechamiento predictivo exige verificar antes su calidad, continuidad y disponibilidad. El problema consiste en utilizar estos registros para anticipar días con altas concentraciones de PM2.5 con tiempo suficiente para apoyar la adopción de medidas preventivas.

Para abordarlo, el proyecto desarrolla un modelo de aprendizaje automático supervisado basado en *gradient boosting* (árboles de decisión entrenados en secuencia, donde cada árbol corrige los errores del anterior), con el algoritmo LightGBM. El modelo integra registros históricos de PM2.5 y variables meteorológicas observadas hasta el momento de emitir el pronóstico para estimar las concentraciones de PM2.5 a 24 y 48 horas. El propósito es generar información anticipada que contribuya al desarrollo de sistemas de alerta preventiva y a la toma de decisiones ambientales en el Distrito Metropolitano de Quito.

## 1.2 Justificación e importancia del trabajo de investigación

El proyecto se justifica por la necesidad de anticipar los días con altas concentraciones de PM2.5 en Quito. En este documento, un día con excedencia es aquel cuyo promedio de 24 horas supera un nivel de referencia. En las estaciones Centro y Belisario, el promedio diario superó 15 µg/m³ en 44,5 % y 46,5 % de los días válidos del período 2021–2024, respectivamente (Tabla 3.5 del apartado 3.2). La guía de la OMS para el promedio de 24 horas corresponde al percentil 99 de la distribución anual, de modo que admite tres o cuatro días de superación por año (WHO, 2021). El nivel de 15 µg/m³ se supera, por tanto, con una frecuencia muy superior a la admitida, mientras que el nivel de 25 µg/m³, que se usa como análisis complementario, se supera en pocos días. Aunque la ciudad conoce la calidad del aire que ocurre, no cuenta todavía con un pronóstico probabilístico que describa cómo evolucionará en los días siguientes.

Un pronóstico oportuno permitiría actuar antes de un día con excedencia. La población sensible podría reducir su exposición o modificar actividades al aire libre, y las autoridades ambientales y sanitarias contarían con mejores elementos para emitir avisos y aplicar medidas preventivas. El proyecto produce, para cada estación y horizonte, un pronóstico con su intervalo de incertidumbre y la probabilidad de que el promedio diario de PM2.5 supere 15 µg/m³. Esa probabilidad sirve para graduar la alerta según la confiabilidad de la estimación, porque las alertas innecesarias pueden interrumpir actividades y debilitar la confianza pública. Los resultados de 2025 indican que la probabilidad requiere recalibración antes de cualquier uso (apartado 4.2).

La investigación aborda un vacío en la literatura. En los estudios revisados sobre Quito (apartado 2.1; registro de búsqueda en el Anexo A) no se encontró un pronóstico anticipado a 24 y 48 horas evaluado en escenario operativo con líneas base de persistencia y climatología. Los trabajos locales revisados incluyen estudios explicativos o contrafactuales y estudios predictivos (Mora González, 2023; Galárraga Salinas, 2026); según los resúmenes consultados, estos últimos no precisan el horizonte de pronóstico ni si las covariables meteorológicas corresponden a la misma hora que la concentración estimada. Esa meteorología no existe antes de que la hora ocurra, por lo que un modelo que la use (escenario diagnóstico) no representa una alerta anticipada. Parra (2025) plantea un uso anticipatorio de sus resultados mediante un modelo de transporte químico, y en el resumen consultado no se informa una evaluación del desempeño predictivo a 24 y 48 horas.

Este proyecto entrena el mismo algoritmo en el escenario diagnóstico y en el operativo, sobre las mismas particiones temporales, y mide cuánto desempeño se pierde al pasar de uno a otro. Esa magnitud permite juzgar si los resultados de tipo diagnóstico son trasladables a un sistema de alerta. En la literatura revisada no se halló una cuantificación de esa magnitud para Quito.

Respecto del horizonte, en los estudios revisados sobre Quito no se encontró evidencia publicada sobre el desempeño alcanzable a 24 y 48 horas con series de monitoreo. En otras ciudades andinas existen pronósticos de PM2.5 a un día o más: según los resúmenes consultados, en Bogotá (Casallas et al., 2022; Franceschi et al., 2018) y en el Valle de Aburrá, en Medellín (Baena Salazar et al., 2019; Pérez-Carrasquilla et al., 2023). Para Cuenca se halló un estudio con modelos de aprendizaje profundo sobre el índice de calidad del aire (Buestán Andrade et al., 2025), cuyo horizonte no se precisa en la fuente consultada.

En los resúmenes consultados de esos estudios no se describe una comparación pareada entre un escenario diagnóstico y uno operativo. Pérez-Carrasquilla et al. (2023) emplean además pronósticos meteorológicos externos, que este proyecto descarta (apartado 1.3). Este proyecto aborda de forma explícita el rango de 24 y 48 horas, que es el plazo en que una medida preventiva puede organizarse.

La viabilidad técnica y computacional se sustenta en los datos históricos de la REMMAQ para las estaciones Centro y Belisario durante 2021–2025. La base consolidada reúne 87.648 horas-estación, con 97,13 % de horas válidas de PM2.5 (apartado 3.2). Se emplearon herramientas de acceso libre: Python con pandas y numpy para los datos, scikit-learn y LightGBM para los modelos, statsmodels para el modelo estadístico de referencia y matplotlib para los gráficos. El procesamiento se realizó en equipos convencionales, sin infraestructura especializada. El ajuste conforme adaptativo se implementó directamente en el código del trabajo. Para el prototipo de consulta se empleó Streamlit, que lee los resultados ya guardados sin reentrenar ningún modelo (apartado 3.6).

En cuanto a la viabilidad metodológica y temporal, el plan de trabajo contempló doce semanas, distribuidas así: dos para cerrar los datos, dos para las variables y las líneas base, tres para el *gradient boosting*, dos para la incertidumbre, una para la evaluación final, una para el prototipo y una para la redacción y la sustentación. Se aplicaron técnicas de validación cronológica para obtener resultados reproducibles y evitar fugas de información. Los riesgos asociados a datos faltantes, limitaciones computacionales y restricciones de tiempo se mitigaron con una evaluación inicial de calidad, la selección de modelos eficientes y la priorización de actividades esenciales.

## 1.3 Alcance

El proyecto desarrolla y evalúa un modelo de pronóstico de PM2.5 para el Distrito Metropolitano de Quito. La investigación emplea exclusivamente registros históricos de la REMMAQ: concentraciones horarias de PM2.5, mediciones meteorológicas y, como información auxiliar, CO, NO2, O3 y SO2. El modelo con el que se fijaron los márgenes de la hipótesis (apartado 1.5) usa PM2.5, meteorología observada y variables de calendario. Los contaminantes auxiliares permanecen en la base de datos y podrán evaluarse en una etapa posterior sin modificar la hipótesis. No se utilizan pronósticos meteorológicos de Open-Meteo ni de otros proveedores externos.

La investigación se delimita espacialmente a las estaciones Centro y Belisario. Con ellas se analiza el comportamiento temporal de las concentraciones de PM2.5 en dos puntos del entorno urbano de Quito y se examinan posibles diferencias en los patrones de contaminación y en el desempeño de los modelos, dado que las concentraciones pueden variar espacialmente según las condiciones meteorológicas, la dinámica urbana y las fuentes de emisión. La delimitación temporal comprende del 1 de enero de 2021 al 31 de diciembre de 2025, cinco años calendario consecutivos.

Se adopta una estrategia de pronóstico multihorizonte basada en aprendizaje automático supervisado. El pronóstico se emite a las 00:00 del día D con los datos observados hasta las 23:00 del día anterior. Los horizontes son el día siguiente completo (D+1, de 24 a 47 horas después de la emisión) y el día subsiguiente completo (D+2, de 48 a 71 horas después). Se entrena un modelo por horizonte, cuyas variables explicativas se construyen exclusivamente con mediciones anteriores a la emisión y con información de calendario conocida de antemano. Esta formulación no presupone conocer las condiciones meteorológicas futuras y, por tanto, no depende de archivos históricos de pronósticos meteorológicos. Los resultados se comparan con cuatro líneas base: la persistencia, la climatología, un modelo estadístico y un modelo diagnóstico de referencia (apartado 2.2).

La evaluación sigue un esquema cronológico retrospectivo. El período 2021–2024 se emplea para entrenar y validar con una ventana expansiva por años completos (2022, 2023 y 2024 como años de validación), con un hueco de 48 horas entre el final de cada entrenamiento y el inicio de su año de validación. El año 2025 se reserva como prueba y se evalúa una sola vez, con la configuración congelada de antemano. El esquema se detalla en el apartado 3.4. Se comprueba que los predictores, las transformaciones y los procedimientos de ajuste no usen información posterior al instante de emisión simulado.

Se evalúa la generación de intervalos de incertidumbre y de probabilidades de excedencia del nivel de 15 µg/m³ para el promedio diario de PM2.5 y, de forma complementaria, del nivel de 25 µg/m³. Para ello se parte de los pronósticos horarios y de la distribución de los errores de calibración, y la cobertura y la calidad de ambos productos se verifican fuera de muestra. El objetivo 6 prevé un prototipo de consulta, sin pretensión de operación permanente; el prototipo se construyó en modo de repetición, es decir, muestra resultados de 2025 ya calculados y no emite pronósticos en tiempo real (apartado 3.6).

Se descartan los pronósticos meteorológicos de Open-Meteo porque no se dispone de un registro homogéneo de pronósticos emitidos con 24 y 48 horas de antelación que cubra por completo el período 2021–2025 para las variables relevantes. Por ello no se emplean pronósticos externos.

Quedan fuera la predicción independiente de otros contaminantes, los modelos de transporte químico como WRF-Chem (*Weather Research and Forecasting* acoplado con química), la elaboración de inventarios de emisiones y los análisis epidemiológicos. Tampoco se instalan sensores, se calibran equipos ni se estima la contaminación de forma continua sobre toda la ciudad mediante imágenes satelitales. El proyecto no contempla su despliegue en la infraestructura municipal ni su integración con sistemas oficiales de alerta. La validación en una estación no utilizada durante el entrenamiento estaba prevista como opcional y no se realizó.

Tres limitaciones condicionan la lectura de los resultados: la ausencia de pronósticos meteorológicos externos, el número reducido de días sobre 25 µg/m³ y un año de prueba con menor frecuencia de excedencia que los años de validación. Estas y las demás limitaciones se desarrollan en el apartado 4.2.

## 1.4 Objetivo general

Desarrollar un modelo de pronóstico probabilístico de concentraciones de PM2.5 a 24 y 48 horas para el Distrito Metropolitano de Quito, mediante aprendizaje automático supervisado, utilizando exclusivamente datos históricos de la REMMAQ y técnicas de cuantificación de incertidumbre orientadas a evaluar posibles excedencias de contaminación atmosférica.

## 1.5 Hipótesis

Un modelo de *gradient boosting* (LightGBM), entrenado con registros históricos de PM2.5, covariables meteorológicas observadas hasta el instante de emisión y variables de calendario de la REMMAQ, (a) reduce el error absoluto medio (MAE) al menos en 15 % respecto de la persistencia (la misma hora del último día completo observado al emitir a las 00:00) y (b) presenta un MAE no mayor que el de la climatología (el promedio de PM2.5 de cada estación por mes y hora del día, calculado con los años de entrenamiento). Ambas condiciones se evalúan en promedio de las estaciones Centro y Belisario y en cada uno de los dos horizontes de pronóstico (día siguiente y día subsiguiente), en la evaluación cronológica fuera de muestra de 2025.

Los márgenes de la hipótesis, X = 15 % frente a la persistencia y Z = 0 % frente a la climatología, se fijaron con la validación cronológica de 2022 a 2024, antes de evaluar 2025, mediante una misma regla que se describe en el apartado 3.4. Como el valor de Z antes del redondeo no fue positivo, la validación no demuestra superioridad sobre la climatología con un margen y la hipótesis exige solamente que el modelo no sea peor que ella.

## 1.6 Objetivos específicos

Cada objetivo tiene un verbo, un indicador y un plazo expresado en semanas del plan de trabajo. Los indicadores medidos en 2025 corresponden al diseño de la prueba de evaluación (apartado 3.6); sus resultados se presentan en el capítulo 4.

1. **Construir** un conjunto de datos horarios de la REMMAQ con series de PM2.5, meteorología y contaminantes auxiliares.
   - *Indicador:* base de 87.648 horas-estación con cobertura documentada por variable y año.
   - *Plazo:* semanas 1–2.
2. **Diseñar** variables rezagadas y de calendario que permitan predecir PM2.5 a 24 y 48 horas.
   - *Indicador:* ninguna variable usa datos posteriores al instante de emisión, comprobado con una prueba automática.
   - *Plazo:* semanas 3–4.
3. **Comparar** el modelo de *gradient boosting* con cuatro líneas base: persistencia, climatología, modelo estadístico y modelo diagnóstico de referencia.
   - *Indicador:* tabla de MAE y raíz del error cuadrático medio (RMSE) por horizonte y estación, en validación 2022–2024 y en 2025, con la diferencia de MAE entre el escenario diagnóstico y el operativo; en 2025, el MAE promedio de las dos estaciones cumple las condiciones (a) y (b) de la hipótesis en cada horizonte, y ninguna estación queda peor que la persistencia. La diferencia frente a la climatología se reporta por estación, sin criterio de aprobación adicional.
   - *Plazo:* semanas 5–7.
4. **Cuantificar** la incertidumbre de los pronósticos mediante un método conforme adaptado a series temporales (inferencia conforme adaptativa, ACI por sus siglas en inglés).
   - *Indicador:* cobertura empírica del intervalo al 90 % entre 85 % y 95 % en 2025, por estación y horizonte, con la amplitud media del intervalo reportada.
   - *Plazo:* semanas 8–9.
5. **Estimar** la probabilidad de que el promedio diario de PM2.5 supere 15 µg/m³ y, como análisis complementario, 25 µg/m³.
   - *Indicador para 15 µg/m³:* con alerta cuando la probabilidad es mayor o igual que 0,5, F1 (media armónica de la precisión y la exhaustividad) mayor que el de la persistencia en 2025, para cada estación y horizonte, y puntaje de habilidad de Brier (BSS) mayor que cero frente a la frecuencia climatológica, con su intervalo de incertidumbre; si el intervalo incluye cero, no se afirma mejora.
   - *Indicador para 25 µg/m³:* Brier y BSS sobre los años de validación con probabilidad, agrupados (2023 y 2024), con el número de eventos informado, de forma descriptiva y sin F1 ni criterio de aprobación.
   - *Plazo:* semana 10.
6. **Desarrollar** un prototipo de consulta de pronósticos.
   - *Indicador:* muestra pronóstico, intervalo y probabilidad para ambas estaciones e indica su alcance experimental.
   - *Plazo:* semana 11.

La evaluación sobre 2025 se ejecutó una sola vez, con la configuración congelada, el 12 de noviembre de 2026 (apartado 3.6).

---

## Apéndice de trabajo: Trazabilidad de cifras (Capítulo 1) — no va al documento final

| Cifra en el texto | Archivo de origen | Columna o clave |
|---|---|---|
| 44,5 % y 46,5 % de días válidos sobre 15 µg/m³, 2021–2024 (Centro; Belisario) | `reports/auditoria/dias_sobre_15_y_25_por_estacion_anio_2021_2024.csv` | filas `ANIO` = 2021-2024; `PCT_SOBRE_15` |
| 87.648 horas-estación | `reports/auditoria/disponibilidad_total.csv` | `HORAS_ESPERADAS` (variable PM2.5) |
| 97,13 % de horas válidas de PM2.5 | ídem | `PCT_VALIDO` (PM2.5) |
| Fecha de la evaluación única (12-nov-2026) | `reports/auditoria/resultado_evaluacion_2025.json` | `fecha_hora_ejecucion` |
| X = 15 %; Z = 0 % | `reports/auditoria/umbral_mejora_persistencia.json`; `umbral_mejora_climatologia.json` | `umbral_x_pct`; `margen_z_pct` |
| Hueco de 48 h; validación 2022, 2023, 2024 | `reports/auditoria/configuracion_etapa2_congelada.json` | `particiones.hueco_horas`; `particiones.anios_validacion` |
| Horizontes D+1 y D+2 (24–47 h y 48–71 h tras la emisión) | ídem | `horizontes`; definición en el notebook, sección 17 (markdown) |
| Cobertura aceptable 85 %–95 %; nivel 90 % | ídem | `intervalos.cobertura_aceptable`; `intervalos.nivel` |
| Corte de alerta 0,5 | ídem | `excedencia.corte_alerta` |
| Niveles 15 y 25 µg/m³ | ídem | `excedencia.umbral_principal_ug_m3`; `excedencia.umbral_secundario_ug_m3` |
| Años de validación con probabilidad (2023 y 2024) | ídem; notebook sección 25 (markdown) | `excedencia.criterio_bss_15`; texto de la sección 25 |
| Algoritmo LightGBM; ACI implementado directamente | `configuracion_etapa2_congelada.json`; notebook sección 24 (markdown) | `modelo_principal.algoritmo`; `intervalos.metodo` |
| Doce semanas y su distribución; plazos de los objetivos | Diseño del proyecto (3ra versión del anteproyecto) | No es una medición; no tiene archivo de auditoría |
| Literatura: 13,4 y 217,8 µg/m³ (Parra, 2025); 15 µg/m³ y 3–4 días (WHO, 2021) | `reports/informes/documents/borrador/referencias_verificadas.md` | sección C fila 7 (resumen del artículo); sección A2 |

**Cifras de la 3ra versión que se modificaron o se retiraron en este capítulo**

- "45,2 % y 41,0 % de los días válidos (2021–2025)": constan en la salida del notebook (sección 36, punto 10) y se reproducen al sumar `dias_superan_15ugm3_estacion_anio.csv` (788 de 1.744 días en Belisario y 719 de 1.754 en Centro). Se sustituyeron por el total 2021–2024 (46,5 % y 44,5 %) porque el modelado usa 2021–2024 (Tabla 3.5). Si se desea citar 2021–2025, debe rotularse así.
- "3,0 % y 2,3 % de días sobre 25 µg/m³ (2021–2025)": se recalculan desde la base consolidada (53 y 40 días); no constan en un CSV. Se sustituyeron por 3,5 % y 2,8 % (2021–2024).
- "Concentraciones multiplicadas por diez respecto de un día cualquiera" y "93 % de las mediciones por encima de la guía": sin respaldo verificado; se retiraron.
- "Desde 2004": sin respaldo en los archivos consultados; se retiró.
- "2 850 metros": sin fuente verificada; se retiró y se conserva "ciudad andina de altura".
