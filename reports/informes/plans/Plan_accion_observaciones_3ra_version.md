# Plan de acción: observaciones del anteproyecto (3ra. versión)

**Proyecto:** Pronóstico probabilístico de PM2.5 a 24 y 48 horas en Quito mediante aprendizaje automático
**Fecha del análisis:** 27 de octubre de 2026
**Insumos:** `Observaciones anteproyecto (3ra. version).pdf`, `Anteproyecto_Titulo_Maestria_UIDE (2da. version).docx`, `notebooks/Project_CalidadAire_final_v3.ipynb`, plan previo `Plan_respuesta_observaciones_anteproyecto.md`.

**Aviso sobre el documento base.** Las observaciones revisaron la *tercera versión* del anteproyecto (numeración 1.4/1.5/1.6, cita de Gibbs y Candès, nuevo marco teórico). El archivo de este repositorio es la *2da versión*: todavía habla de pronósticos meteorológicos, "setenta y dos horas" y numeración 1.1–1.4 con un 2.2 duplicado, y no contiene Gibbs y Candès. Por eso cada acción dice **dónde** aplicarla por nombre de apartado y con la numeración que usa el tutor. **Actualización (6-nov):** la 3ra versión real ya está en `Anteproyecto_Titulo_Maestria_UIDE (3ra version).pdf`; el estado real por actividad está en la sección 1b de `Correcciones_por_actividad_plan_3ra_version.md`. Los textos propuestos van en bloques de cita; lo que está entre corchetes `[...]` es un dato por confirmar.

---

## 1. Qué hay que decidir y qué cambia

El tutor valora el trabajo ("muy cuidadoso") y sugiere seis cambios. Dos tocan el diseño (1 y 2), dos el contenido (3 y 4) y dos son de forma (5 y 6). La decisión final es del grupo, pero lo que se mantenga distinto debe justificarse por escrito en el documento o en el mensaje de entrega.

| # | Observación | Tipo | Esfuerzo | Riesgo | Acción principal |
|---|---|---|---|---|---|
| 1 | Línea base climatológica | Diseño | Alto | **Alto** | Calcular en el cuaderno, fijar un segundo margen y reescribir hipótesis y objetivo 3 |
| 2 | Umbral de 25 µg/m³ | Diseño | Medio | Medio | Definir su evaluación (descriptiva y con Brier) e integrarla al objetivo 5 |
| 3 | Referencias faltantes | Contenido | Bajo | Bajo | Añadir 4 entradas y quitar una frase repetida |
| 4 | Alcance de los vacíos | Contenido | Bajo | Bajo | Matizar con "en los estudios revisados" y hacer una búsqueda ampliada |
| 5 | Bosquejo y numeración | Forma | Bajo | Bajo | Alinear bosquejo, capítulo 1 y ubicación del dataset |
| 6 | Oración sin verbo (1.3) | Forma | Mínimo | Bajo | Completar la oración |

---

## 2. Lo que dicen los datos hoy (verificado el 27-oct-2026)

Recalculé con la base depurada (`calidad_aire_centro_belisario_2021_2025_horaria_validada.csv`) los dos hechos que sustentan las observaciones 1 y 2. La climatología es el promedio de PM2.5 por estación, mes y hora, con los años anteriores al evaluado (ventana expansiva). La persistencia es la misma hora del último día completo (lag 48 h para D+1, 72 h para D+2).

**Climatología frente a persistencia, MAE en µg/m³ (D+1):**

| Estación | Año | Persistencia | Climatología | Mejora de la climatología sobre la persistencia |
|---|---|---|---|---|
| Belisario | 2022 | 9,14 | 7,32 | 19,9 % |
| Belisario | 2023 | 9,42 | 7,68 | 18,4 % |
| Belisario | 2024 | 9,06 | 7,68 | 15,3 % |
| Centro | 2022 | 9,01 | 7,03 | 22,0 % |
| Centro | 2023 | 8,41 | 6,73 | 20,0 % |
| Centro | 2024 | 8,51 | 6,91 | 18,8 % |

En D+2 la ventaja es mayor (entre 19,9 % y 25,3 %). Es decir, **la climatología por sí sola ya supera a la persistencia en un 15 a 25 %**, que es justo el margen de la hipótesis. El tutor tiene razón: un modelo que apenas aprenda el ciclo mes-hora cumpliría el 15 % sin aportar nada. Mis valores coinciden con los del tutor (persistencia 8,5–9,5; climatología 6,7–7,0) con una pequeña diferencia por usar la base depurada.

**Días con promedio diario sobre cada umbral** (día válido = al menos 18 horas con dato):

| Estación | Año | Días válidos | > 15 µg/m³ | > 25 µg/m³ |
|---|---|---|---|---|
| Belisario | 2022 | 348 | 202 | 16 |
| Belisario | 2023 | 351 | 168 | 5 |
| Belisario | 2024 | 332 | 175 | 27 |
| Belisario | 2025 | 356 | 143 | **5** |
| Centro | 2022 | 346 | 193 | 16 |
| Centro | 2023 | 357 | 167 | 6 |
| Centro | 2024 | 341 | 156 | 17 |
| Centro | 2025 | 353 | 96 | **1** |

En 2025 el umbral de 25 se superó solo 5 días en Belisario y 1 en Centro (el tutor dice "alrededor de diez": es una cota gruesa, la cifra real es menor). En 2022–2024 juntos hay 48 días en Belisario y 39 en Centro. Con 1 a 5 eventos, un F1 en la prueba no sirve; con los años de validación sí hay material descriptivo.

> **Cuidado metodológico.** Para esta verificación calculé también la climatología con el año 2025 como contraste. Es solo para dimensionar el problema. El margen de la hipótesis **no debe fijarse mirando 2025**; se fija con 2022–2024, igual que el 15 %.

**Estado del cuaderno v3.** Ya está bien resuelto: la sección 17 define la emisión a las 00:00, horizontes k = 2 y 3, `HistGradientBoostingRegressor`, prueba automática de no fuga (20 casos, 0 fugas, con control positivo), validación expansiva 2022–2024 con hueco de 48 h, bootstrap por bloques y X = 15 % congelado en `umbral_mejora_persistencia.json` con huella SHA-256. **No existe** climatología, probabilidades ni Brier. Hay que ampliarlo (actividades A1 a A5).

---

## 3. Observación 1. Línea base climatológica

**Qué dice el anteproyecto.** La hipótesis y el objetivo 3 comparan solo con persistencia (y con un modelo estadístico y uno diagnóstico). No hay climatología.

**Por qué importa.** Ver sección 2: la climatología ya gana a la persistencia en 15–25 %. Si el modelo solo iguala a la climatología, la hipótesis se cumpliría "casi con seguridad" y no demostraría que el modelo aprende algo más que el ciclo habitual.

**Qué se hace.**
1. Añadir en el cuaderno (nueva sección 17.7, o bloque antes de 17.5) la climatología por estación, mes y hora con los años de entrenamiento de cada pliegue. Mismo gap, mismos pliegues, misma comparación pareada.
2. Calcular la mejora del modelo sobre la climatología por año y horizonte, con el mismo bootstrap por bloques de días, y obtener un segundo margen **Z** con la misma regla que X (percentil 10, descuento y redondeo hacia abajo), congelado en un archivo propio antes de ver 2025.
3. Decidir con el resultado cómo queda la hipótesis (ver decisión D1).
4. Reescribir hipótesis, objetivo 3, definición de líneas base en el marco teórico (2.2) y la tabla de comparación.
5. Usar la frecuencia climatológica de excedencia como referencia del Brier skill score (se conecta con la observación 2).

**Detalles de diseño de la climatología.**
- La clave es (estación, mes, hora del día) sobre PM2.5 horario. Con 2 a 4 años de entrenamiento cada celda tiene entre unas 60 y 120 observaciones: alcanza.
- Es información conocida al emitir (solo usa calendario), así que no introduce fuga. Se verifica con la misma prueba automática.
- Es la misma para D+1 y D+2 (depende del mes y la hora objetivo), pero se evalúa por horizonte sobre las horas pareadas.
- Sensibilidad opcional: variante con día de la semana, o suavizada con meses vecinos. No es obligatoria.
- El modelo ya recibe mes y hora como variables de calendario, así que puede aprender la climatología. Conviene comprobar que **no la empeora**.

**Texto propuesto para la hipótesis (1.5).**

> Los modelos de gradient boosting, entrenados con registros históricos de PM2.5, covariables meteorológicas observadas hasta el instante de emisión y variables de calendario de la REMMAQ, reducen el error absoluto medio (MAE) al menos en 15 % respecto de la persistencia (la misma hora del último día completo observado al emitir a las 00:00) y al menos en *Z* % respecto de la climatología (el promedio de PM2.5 de cada estación por mes y hora, calculado con los años de entrenamiento), en promedio de las estaciones Centro y Belisario y en cada uno de los dos horizontes de pronóstico, en la evaluación cronológica fuera de muestra de 2025. Los márgenes de 15 % y *Z* % se fijan con la validación cronológica de 2022 a 2024, antes de evaluar 2025. [*Z* provisional hasta correr A2]

**Texto propuesto para las líneas base (2.2).**

> La climatología usa como pronóstico el promedio histórico de PM2.5 de la estación para el mismo mes y la misma hora del día, calculado solo con los años de entrenamiento. Representa el ciclo habitual de la contaminación y permite saber si el modelo aprende algo más allá de él.

**Cambio en el objetivo 3.** Añadir "la climatología" a la lista de líneas base y al indicador: "ninguna estación peor que la persistencia ni que la climatología".

**Riesgo principal (alto).** Si el modelo apenas mejora a la climatología, *Z* saldrá cercano a 0 o negativo. En ese caso hay que decidir la redacción (D1) y decirlo con honestidad: el propio anteproyecto declara que su contribución es producir la evidencia "con independencia de si el resultado es favorable o desfavorable".

---

## 4. Observación 2. Umbral de 25 µg/m³

**Qué dice el anteproyecto.** El segundo nivel aparece solo en la descripción de los datos (porcentaje de días). No está en el diseño: el objetivo 5 evalúa solo 15.

**Por qué importa.** Con 1 a 5 días en 2025, un F1 en prueba varía muchísimo por azar (un solo acierto cambia la métrica).

**Propuesta (a validar con el tutor).** Evaluar el nivel de 25 como **análisis secundario, descriptivo y probabilístico**:
- Medida: puntaje de Brier y Brier skill score de la probabilidad de superar 25, con referencia a la frecuencia climatológica (la misma de la observación 1).
- Datos: validación 2022–2024 agrupada (48 días en Belisario y 39 en Centro) **más** 2025 reportado por separado, con el número de eventos siempre visible.
- Incertidumbre: intervalo bootstrap por bloques de días para el Brier skill score. Si el intervalo incluye 0, se declara que no hay evidencia de mejora.
- Sin F1 ni criterio de aprobación: se informa la curva de confiabilidad solo si hay eventos suficientes y se aclara que es exploratorio.
- El umbral de 15 sigue siendo el principal y es el que condiciona el criterio del objetivo 5.

**Texto propuesto para el objetivo 5.**

> **Evaluar** la capacidad de anticipar días sobre 15 µg/m³ y sobre 25 µg/m³.
> Indicador: para 15 µg/m³, F1 mayor que el de la persistencia y Brier skill score mayor que cero frente a la climatología, en 2025. Para 25 µg/m³, Brier skill score con intervalo de confianza, en 2022–2024 agrupados y en 2025, con el número de eventos informado, sin criterio de aprobación por la baja frecuencia (5 y 1 días en 2025).

**Texto propuesto para el marco teórico y la descripción de datos.**

> El nivel de 25 µg/m³ se superó en 3,0 % y 2,3 % de los días (solo 5 y 1 días en 2025). Con tan pocos eventos, un F1 de la prueba sería inestable. Por eso se evalúa con el Brier skill score, que usa la probabilidad completa, sobre los años de validación y la prueba, y se interpreta de forma descriptiva.

---

## 5. Observación 3. Referencias

Las cuatro fuentes que se citan y no figuran en la lista final. En la 2da versión del repositorio, Valencia sí está en la lista; hay que ver si en la 3ra se perdió.

| Fuente | Entrada propuesta (APA) | Estado |
|---|---|---|
| Valencia et al. (2020) | Valencia, V. H., Hertel, O., Ketzel, M., & Levin, G. (2020). Modeling urban background air pollution in Quito, Ecuador. *Atmospheric Pollution Research, 11*(4), 646-666. https://doi.org/10.1016/j.apr.2019.12.014 | Tomada de la 2da versión; comprobar el DOI |
| OMS (2021) | World Health Organization. (2021). *WHO global air quality guidelines: Particulate matter (PM2.5 and PM10), ozone, nitrogen dioxide, sulfur dioxide and carbon monoxide*. WHO. [URL del repositorio IRIS] | Por verificar la URL |
| Gibbs y Candès (2021) | Gibbs, I., & Candès, E. (2021). Adaptive conformal inference under distribution shift. *Advances in Neural Information Processing Systems, 34*. [páginas y URL] | Por verificar páginas y URL |
| Acuerdo Ministerial 097-A (2015) | Ministerio del Ambiente del Ecuador. (2015). *Acuerdo Ministerial 097-A: Reforma al Texto Unificado de Legislación Secundaria, Libro VI, Anexo 4*. Registro Oficial, Edición Especial 387, 4 de noviembre de 2015. | Texto leído en el análisis previo; falta descartar una reforma posterior |

**Qué se hace.**
1. Añadir las cuatro entradas en orden alfabético y verificar cada DOI o URL abriéndolo.
2. Revisar que **toda** cita del texto tenga entrada y que toda entrada tenga cita (cruce con una búsqueda de "(Autor, año)" en el texto).
3. Eliminar la frase repetida en el párrafo de Valencia et al. ("...el inventario de emisiones de la ciudad necesita revisión" aparece dos veces).
4. Si la regla de 5 años del tutor se aplica a fuentes teóricas, avisarle de que Gibbs y Candès (2021), OMS (2021) y el Acuerdo 097-A son teoría o normativa, no estado del arte.

**Nota sobre Gibbs y Candès.** Su inferencia conforme adaptativa se diseñó para series con cambio de distribución. Respalda la frase del marco teórico "en series temporales ese ajuste no está garantizado" y puede ser una variante opcional del objetivo 4 si la cobertura de 2025 se desvía.

---

## 6. Observación 4. Alcance de los vacíos

**Qué dice el anteproyecto.** "Ningún estudio sobre Quito ha formulado el problema en términos operativos" y "no existe evidencia publicada a 24 y 48 horas en un contexto andino de altura" son afirmaciones absolutas. El propio estado del arte presenta a Parra (2025) como antecedente de uso anticipatorio, y puede haber trabajos en otras ciudades de altura.

**Qué se hace.**
1. Matizar los dos pasajes (1.2 y cierre del 2.2) con "en los estudios revisados".
2. Hacer una búsqueda ampliada y documentarla en un anexo breve (cadena, bases, fecha, resultados). Ciudades de altura a cubrir: Bogotá, Medellín, La Paz, El Alto, Cusco, Ciudad de México, Addis Abeba, Katmandú, Lhasa. Bases: Scopus, Web of Science, Google Scholar. Cadena base: `("PM2.5" OR "particulate matter") AND ("forecast*" OR "prediction") AND ("24 h" OR "48 h" OR "day-ahead") AND ("high altitude" OR "Andean")`.
3. Si aparecen trabajos relevantes, incluirlos en el estado del arte; si no, el anexo respalda la afirmación.
4. Eliminar la mención residual de "setenta y dos horas" (2da versión).

**Textos propuestos.**

> *1.2, brecha científica:* En los estudios revisados no se encontró ninguno sobre Quito que formule el problema en términos operativos. Los trabajos locales explican la concentración con la meteorología observada en la misma hora, un dato que no existe antes de que esa hora ocurra (escenario diagnóstico). Parra (2025) plantea un uso anticipatorio de sus resultados, pero con un modelo de transporte químico y sin medir el desempeño predictivo.

> *Cierre del 2.2, vacío 4:* En los estudios revisados no se encontró evidencia publicada sobre el desempeño alcanzable a veinticuatro y cuarenta y ocho horas en un contexto andino de altura, que es el rango temporal en que una medida preventiva puede organizarse. [Ajustar si la búsqueda ampliada halla trabajos.]

**Último párrafo del 2.2.** Cambiar "...hoy se desconoce" por "en la literatura revisada no se halló una cuantificación de esa magnitud".

---

## 7. Observación 5. Bosquejo y numeración

**Qué dice el documento.** El bosquejo anuncia 1.4.1 y 1.4.2, pero el texto usa 1.4, 1.5 y 1.6; y ubica el estado del arte, el marco teórico y el dataset con una numeración distinta de la del capítulo 2.

**Numeración propuesta (única fuente de verdad).**

| Capítulo | Apartado |
|---|---|
| 1 Introducción | 1.1 Definición del proyecto · 1.2 Justificación e importancia · 1.3 Alcance · 1.4 Objetivo general · 1.5 Hipótesis · 1.6 Objetivos específicos |
| 2 Revisión de literatura | 2.1 Estado del arte · 2.2 Marco teórico · 2.3 Terminología |
| 3 Desarrollo | 3.1 Descripción del dataset · 3.2 Preparación y procesamiento · 3.3 Ingeniería de características y líneas base · 3.4 Implementación y optimización · 3.5 Predicción y evaluación |
| 4 Análisis de resultados | 4.1 Interpretación de variables · 4.2 Análisis de resultados |
| 5 Conclusiones y recomendaciones | |

**Qué se hace.**
1. Actualizar el bosquejo con esa numeración, en plural ("Objetivos específicos") y con la hipótesis.
2. Mover "Dataset o fuente de datos" y "Descripción del Dataset" al 3.1, como ya anuncia el bosquejo.
3. Actualizar las referencias internas: la observación 2 menciona "2.5" para el umbral; tras el cambio pasa al 3.1.
4. Usar estilos de título de Word con numeración automática y regenerar el índice, para que no vuelva a desalinearse.
5. Unificar "CAPÍTULO" con tilde y mayúsculas.

---

## 8. Observación 6. Redacción en 1.3

Completar la oración que empieza con "La posibilidad de generar intervalos de incertidumbre...", a la que le falta el verbo.

**Texto propuesto.**

> La posibilidad de generar intervalos de incertidumbre y probabilidades de excedencia del nivel guía diario de PM2.5 **se examinará** mediante métodos de calibración apropiados y su evaluación fuera de muestra.

Revisar el resto del párrafo del alcance con una lectura en voz alta; es una frase muy larga.

---

## 9. Actividades

**A = cuaderno, D = documento, V = verificación, E = entrega.** El orden respeta una dependencia: la observación 1 define el margen Z, y de Z dependen la hipótesis, el objetivo 3 y parte del marco teórico. Primero se calcula, después se redacta.

| ID | Actividad | Obs. | Depende de | Entregable | Responsable |
|---|---|---|---|---|---|
| **A1** | Calcular climatología (estación × mes × hora) por pliegue, con el mismo gap | 1 | — | Función y tabla de MAE por año y horizonte | [asignar] |
| **A2** | Mejora del modelo sobre climatología, bootstrap por bloques y margen Z; congelar en `umbral_mejora_climatologia.json` | 1 | A1 | Z fijado y archivo con huella | [asignar] |
| **A3** | Probabilidad de exceder 15 y 25 y Brier skill score con referencia climatológica; validación 2022–2024 | 2 | A1 | Tabla de BSS con intervalo y conteo de eventos | [asignar] |
| **A4** | Ampliar la prueba de no fuga para cubrir la climatología | 1 | A1 | Prueba superada en el cuaderno | [asignar] |
| **A5** | Actualizar título, introducción y conclusiones del cuaderno; fijar versiones de dependencias; correrlo completo | 1, 2 | A2, A3 | Cuaderno v4 ejecutado de punta a punta | [asignar] |
| **V1** | Decidir la redacción de la hipótesis según Z (D1) y comunicarlo al tutor | 1 | A2 | Decisión escrita | Grupo |
| **D1** | Reescribir 1.5 Hipótesis y los objetivos 3 y 5 de 1.6 | 1, 2 | V1, A3 | Texto actualizado | [asignar] |
| **D2** | Añadir climatología y Brier al marco teórico (2.2) | 1, 2 | A2 | Texto actualizado | [asignar] |
| **D3** | Añadir el tratamiento del nivel de 25 al 3.1 con las cifras de la sección 2 de este plan | 2 | A3 | Texto actualizado | [asignar] |
| **V2** | Búsqueda ampliada de literatura en ciudades de altura y anexo breve | 4 | — | Anexo con cadenas, bases y resultados | [asignar] |
| **D4** | Matizar 1.2 y cierre del 2.2 con "en los estudios revisados"; quitar "72 horas" | 4 | V2 | Texto actualizado | [asignar] |
| **D5** | Añadir 4 referencias, verificar DOI y URL, cruzar citas y lista | 3 | — | Lista completa | [asignar] |
| **D6** | Quitar la frase repetida de Valencia et al. | 3 | — | Párrafo corregido | [asignar] |
| **D7** | Alinear bosquejo y capítulo 1; mover el dataset al 3.1; regenerar índice | 5 | D1 | Numeración coherente | [asignar] |
| **D8** | Completar la oración de 1.3 | 6 | — | Oración corregida | [asignar] |
| **V3** | Releer completo: coincidencia de cifras documento y cuaderno, citas, numeración | todas | A5, D1–D8 | Lista de verificación firmada | Grupo |
| **E1** | Redactar nota de justificación para lo que se mantenga distinto de lo sugerido | todas | V3 | Mensaje de entrega al tutor | Grupo |

**Orden de ejecución sugerido.**

| Bloque | Actividades | Nota |
|---|---|---|
| 1 | A1, A4, V2, D5, D6, D8 | Independientes; se pueden repartir entre los tres integrantes |
| 2 | A2, A3 | Aquí se descubre cuánto vale Z; es el punto crítico |
| 3 | V1, A5 | Decisión y cuaderno ejecutado |
| 4 | D1 a D4, D7 | Redacción con las cifras ya definidas |
| 5 | V3, E1 | Revisión cruzada y entrega |

### Cronograma en bloques relativos

No hay fecha de entrega confirmada. Se cuenta en **días hábiles desde el inicio (D0)**, con tres integrantes en paralelo. Duración total: **14 días hábiles (unas tres semanas)**. Si la fecha real llega antes, se recortan primero las tareas marcadas como opcionales.

| Días | Bloque | Actividades | Salida de control |
|---|---|---|---|
| 1–3 | **1. Base y tareas independientes** | A1 (climatología), A4 (prueba de no fuga), V2 (búsqueda ampliada), D5 (referencias), D6, D8 | Tabla de MAE de la climatología y 4 referencias verificadas |
| 4–6 | **2. Márgenes y probabilidades** | A2 (Z congelado), A3 (Brier para 15 y 25) | **Hito H1:** valor de Z conocido |
| 7 | **3. Decisión** | V1 (redacción de hipótesis según Z), consulta breve al tutor sobre D1 y D4 | Decisión escrita |
| 7–9 | **3. Cuaderno** | A5 (v4 ejecutado completo) | **Hito H2:** cuaderno v4 corre de punta a punta |
| 9–12 | **4. Redacción** | D1, D2, D3, D4, D7 | Documento con cifras tomadas del cuaderno v4 |
| 13–14 | **5. Cierre** | V3 (revisión cruzada), E1 (mensaje de entrega) | **Hito H3:** versión lista para enviar |

**Reparto sugerido** (a ajustar):

| Persona | Foco | Actividades |
|---|---|---|
| Integrante 1 | Cuaderno | A1, A4, A2, A3, A5 |
| Integrante 2 | Texto y literatura | V2, D4, D2, D3 |
| Integrante 3 | Forma y referencias | D5, D6, D8, D7, D1 |
| Los tres | Control | V1, V3, E1 |

**Camino crítico:** A1 → A2 → V1 → D1 → V3 → E1. Cualquier retraso en A1 o A2 mueve toda la entrega; por eso arrancan el día 1.

**Si hay que acortar:** (a) dejar la sensibilidad opcional de la climatología (D5 de decisiones) fuera, (b) limitar V2 a Scopus y Google Scholar, (c) mover la curva de confiabilidad del nivel 25 a trabajo futuro.

**Cuando haya fecha:** contar hacia atrás desde la entrega, reservar los 2 últimos días hábiles para el bloque 5 y confirmar que H1 caiga antes de la mitad del plazo.

---

## 10. Decisiones pendientes

| # | Decisión | Recomendación |
|---|---|---|
| D1 | Cómo redactar la hipótesis si Z resulta pequeño o negativo | Z ≥ 3 %: exigir Z. Z entre 0 y 3 %: exigir mejora distinguible de cero (percentil 10 del bootstrap mayor que 0) en vez de un margen. Z ≤ 0: reformular a "no peor que la climatología" y declararlo como hallazgo, no como fallo. Consultar al tutor antes de reescribir |
| D2 | Forma de evaluar el umbral de 25 | Descriptivo con Brier skill score en validación y prueba, sin F1 (sección 4) |
| D3 | Dónde queda el dataset | Capítulo 3.1, como ya anuncia el bosquejo |
| D4 | Si la regla de 5 años rige para fuentes teóricas | Preguntar al tutor, o decidir y justificar en el documento |
| D5 | Si la climatología lleva día de la semana o suavizado | No: mes y hora, como sugiere el tutor. Sensibilidad en anexo si sobra tiempo |
| D6 | Verificar cifras de artículos citados (abierto del plan anterior) | Hacerlo en D5/V3: Galárraga Salinas, Olarte, Chaves, Parra, Mora González |

---

## 11. Riesgos y mitigación

| Riesgo | Probabilidad | Efecto | Mitigación |
|---|---|---|---|
| El modelo no supera a la climatología por un margen útil | Media-alta (evidencia del tutor y de este análisis) | La hipótesis puede no cumplirse | Prepararlo como resultado válido; D1 define la redacción; mantener la contribución "con independencia del resultado" |
| Mirar 2025 para elegir Z | Media | Pierde la independencia de la prueba | Congelar Z con huella antes de tocar 2025; lo calculado en la sección 2 no se usa para fijar márgenes |
| Cifras del documento no coinciden con el cuaderno | Media | Pérdida de credibilidad | V3 cruza cada cifra con la salida del cuaderno v4 |
| La 3ra versión real difiere de lo supuesto aquí | Alta (no está en el repositorio) | Retrabajo | Confirmar contra el archivo real antes de editar |
| Referencias con DOI o URL inválidos | Baja | Observación repetida | Abrir cada enlace en D5 |
| Se reintroduce desalineación de numeración | Baja | Observación repetida | Numeración automática de Word (D7) |

---

## 12. Criterios de "hecho"

- [ ] El cuaderno v4 corre completo y exporta Z congelado, BSS para 15 y 25 y la prueba de no fuga ampliada.
- [ ] La hipótesis nombra persistencia y climatología con sus márgenes, ambos fijados con 2022–2024.
- [ ] El objetivo 3 incluye la climatología y el objetivo 5 incluye el nivel de 25 con su criterio de evaluación.
- [ ] Las cuatro referencias están en la lista y toda cita tiene entrada.
- [ ] Los dos pasajes de vacíos están matizados y la búsqueda ampliada está documentada.
- [ ] Bosquejo, capítulo 1 y capítulos 2 y 3 coinciden; el dataset está en 3.1.
- [ ] La oración de 1.3 tiene verbo y la frase de Valencia no se repite.
- [ ] Toda cifra del documento aparece en la salida del cuaderno.
- [ ] Hay un mensaje de entrega que justifica lo que se mantuvo distinto de lo sugerido.
