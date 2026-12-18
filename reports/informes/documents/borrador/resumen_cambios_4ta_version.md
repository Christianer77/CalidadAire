# Resumen de cambios de la 4ta versión del anteproyecto

Este resumen contrasta la 4ta versión con la 3ra y se organiza en cuatro partes: las seis observaciones del tutor, el estado de los objetivos, los demás cambios y los puntos que requieren su confirmación.

## 1. Observaciones del tutor a la 3ra versión

| N.º | Observación | Qué se cambió | Apartados |
|---|---|---|---|
| 1 | Línea base climatológica | La climatología se incorporó como cuarta línea base (junto con la persistencia, el modelo estadístico y el modelo diagnóstico) y como condición (b) de la hipótesis. El margen frente a la climatología se fijó con la misma regla que el de la persistencia, solo con la validación de 2022 a 2024 y antes de evaluar 2025. Ver la nota sobre Z = 0 % más abajo. | 1.3, 1.5, 2.2, 3.4, 3.6, 4.2 |
| 2 | Nivel de 25 µg/m³ | Se presenta como análisis descriptivo, evaluado con el puntaje de Brier y su puntaje de habilidad (BSS) sobre los años de validación con probabilidad (2023 y 2024) y no con F1; se informa el número de eventos. En 2025 hubo 5 días sobre ese nivel en Belisario y 1 en Centro (6 eventos por horizonte, con las dos estaciones agrupadas). | 1.3, 1.6, 2.2, 3.5, 4.2 |
| 3 | Cuatro referencias faltantes | Se añadieron a la lista Valencia et al. (2020), World Health Organization (2021), Gibbs y Candès (2021) y el Acuerdo Ministerial 097-A (2015), y se citan en el texto. Se eliminó la frase repetida sobre Valencia et al. y se aclaró que su trabajo es de modelación evaluada contra observaciones pasadas, no un pronóstico con antelación. En el texto, OMS designa a la organización en español y las citas usan la sigla WHO por la edición consultada. | Referencias, 1.1, 1.2, 2.1, 2.2 |
| 4 | Afirmaciones absolutas sobre vacíos | Se matizaron con «en los estudios revisados» y «en la literatura revisada no se halló». La 3ra versión afirmaba que «ningún estudio sobre Quito» había formulado el problema en términos operativos, que «hoy se desconoce» la pérdida entre escenarios y que «no existe evidencia publicada» a 24 y 48 horas en un contexto andino de altura. La 4ta versión limita estas afirmaciones a lo revisado, reconoce estudios de pronóstico a un día o más en Bogotá y el Valle de Aburrá, incluye un estudio sobre Cuenca (cuyo horizonte no se especifica) y documenta la búsqueda en el nuevo Anexo A. También corrige la caracterización de los estudios locales: Mora González (2023) y Galárraga Salinas (2026) son trabajos predictivos, y sus resúmenes no precisan el horizonte ni si las covariables meteorológicas corresponden a la misma hora. | 1.2, 2.1, 4.2, Anexo A |
| 5 | Bosquejo y numeración | El bosquejo y los encabezados del cuerpo coinciden con la plantilla UIDE; la descripción del dataset pasó de «2.4» (capítulo 2) a 3.2 y 3.3; «CAPÍTULO» lleva tilde; el capítulo 5 se numera en 5.1 (Conclusiones) y 5.2 (Recomendaciones); se añadieron los anexos A y B tras la lista de referencias. | Bosquejo, 1 a 5 |
| 6 | Oración sin verbo en 1.3 | La oración «La posibilidad de generar intervalos…» se completó: «Se evalúa la generación de intervalos de incertidumbre y de probabilidades de excedencia…», con el nivel de 15 µg/m³ y, de forma complementaria, el de 25 µg/m³ (antes, «nivel guía diario»). | 1.3 |

**Nota sobre Z = 0 %.** La regla acordada para fijar el margen frente a la climatología (peor caso, entre los seis pares año–horizonte, del percentil 10 de la mejora del MAE, redondeado hacia abajo) arrojó −0,59 % en el par D+2 de 2022. Como ese valor no es positivo, la regla no permitió exigir un margen de mejora sobre la climatología, y Z quedó en 0 %. En consecuencia, la condición (b) de la hipótesis exige que el modelo no sea peor que la climatología, y no que la supere con un margen. La condición (a) frente a la persistencia sí conserva un margen de 15 %. En 2025, el modelo mejoró a la climatología 7,58 % en D+1 y 5,62 % en D+2, un efecto pequeño que el capítulo 4 analiza con cautela.

## 2. Estado de los objetivos

| Objetivo | Estado | Comentario |
|---|---|---|
| 1. Construir el conjunto de datos | Cumplido | 87.648 horas-estación y 97,13 % de horas válidas de PM2.5 |
| 2. Diseñar variables sin fuga | Cumplido | 27 predictores; prueba de 70 casos sin fugas |
| 3. Comparar con cuatro líneas base | Cumplido, con efecto modesto frente a la climatología | Mejora de 25,36 % y 25,55 % frente a la persistencia y de 7,58 % y 5,62 % frente a la climatología |
| 4. Cuantificar la incertidumbre | Cumplido, con sobrecobertura moderada | Cobertura de 92,45 % y 92,55 % para un intervalo nominal del 90 % |
| 5. Estimar la probabilidad de excedencia | Cumplido parcialmente | F1 mayor que el de la persistencia, pero sin ventaja clara frente a la alerta climatológica; BSS con intervalo que excluye 0 solo en D+1; nivel de 25 µg/m³ no concluyente |
| 6. Desarrollar un prototipo | Cumplido | Prototipo de consulta en modo de repetición (resultados de 2025 ya guardados, sin pronóstico en tiempo real). Se declara en 1.2, 1.3, 3.1, 3.6, 5.1 y 5.2 |
| Hipótesis | Se cumple la regla fijada | Con efecto modesto frente a la climatología y acotada a dos estaciones y un año de prueba |
| Objetivo general | Cumplido parcialmente | Modelo desarrollado y evaluado, con límites declarados (capítulo 5) |

## 3. Otros cambios respecto de la 3ra versión

- **Hipótesis.** La 3ra versión solo exigía una mejora de al menos 15 % frente a la persistencia, con modelos de *gradient boosting* y contaminantes auxiliares entre las covariables. La 4ta versión añade la condición frente a la climatología, especifica LightGBM y usa PM2.5, meteorología observada hasta la emisión y calendario; los contaminantes auxiliares permanecen en la base y no entran al modelo.
- **Objetivos específicos.** El objetivo 3 compara con cuatro líneas base (la 3ra no incluía la climatología). El objetivo 5 añade el BSS frente a la climatología y el análisis del nivel de 25 µg/m³ al indicador de F1 de la 3ra versión. Los plazos se mantienen y se presentan como plazos del plan de trabajo.
- **Esquema de validación.** La 3ra versión hablaba de «separación estricta de entrenamiento, validación, calibración y prueba». La 4ta versión usa una ventana expansiva por años completos (validación en 2022, 2023 y 2024, con hueco de 48 horas), 2025 como prueba única, y calibra intervalos y probabilidades con los errores del año de validación anterior, sin un conjunto de calibración separado.
- **Herramientas.** La 3ra versión contemplaba la biblioteca MAPIE; el ajuste conforme adaptativo se implementó directamente en el código del trabajo.
- **Prototipo.** La 3ra versión indicaba que el trabajo «concluirá con un prototipo funcional»; la 4ta declara un prototipo de consulta en modo de repetición, sin pronóstico en tiempo real.
- **Capítulos 4 y 5.** Se redactaron con los resultados de la evaluación única de 2025, ejecutada una sola vez el 12 de noviembre de 2026 con la configuración congelada. Entre los hallazgos: la alerta de 15 µg/m³ supera a la persistencia pero no de forma clara a la alerta climatológica; HGB iguala a LightGBM; las probabilidades de 2025 resultaron sobrestimadas; la pérdida de MAE entre el escenario diagnóstico y el operativo fue de 0,700 y 0,760 µg/m³.
- **Organización.** El método y la descripción de los datos están en el capítulo 3 y todos los resultados (validación 2022–2024 y 2025) en el capítulo 4; la tabla de los márgenes X y Z (Tabla 3.11) se conserva en el capítulo 3 por ser parte del procedimiento. Los datos técnicos de reproducibilidad (versiones, huellas del sello de congelación, cadena de versiones del cuaderno) pasaron al Anexo B. Las rutas de archivos se retiraron del cuerpo.
- **Lista de referencias.** Pasa de 10 a 21 entradas. Se añadieron Valencia et al. (2020), World Health Organization (2021), Gibbs y Candès (2021), el Acuerdo Ministerial 097-A y estudios de otras ciudades, entre ellos Buestán Andrade et al. (2025). Las entradas sin datos verificados omiten esos datos.
- **Cifras corregidas o retiradas respecto de la 3ra versión.**
  - Cobertura de PM2.5: 97,1 % y 97,2 % pasan a 97,11 % y 97,15 %.
  - Días sobre 15 µg/m³: 45,2 % y 41,0 % (2021–2025) pasan a 46,5 % y 44,5 % (2021–2024, período del modelado); sobre 25 µg/m³: 3,0 % y 2,3 % pasan a 3,5 % y 2,8 %.
  - Norma de 50 µg/m³: la afirmación de que no se superó se respalda ahora con el máximo diario (34,1 µg/m³ en Belisario y 43,1 µg/m³ en Centro) y el percentil 98 anual más alto (27,7 y 27,9 µg/m³).
  - Se retiraron la altitud de 2.850 m, el factor «multiplicadas por diez», «desde 2004» y el 93 % atribuido a Parra (2025); este autor informa niveles máximos medios de 24 horas, no valores horarios.
  - Rybarczyk et al. (2025a) analiza dos ventanas (2004–2005 y 2022–2024) y no veinte años de datos horarios; Chaves et al. (2024) incluye un modelo diario y no solo un horizonte de una hora; se retiraron la altitud y la conclusión atribuida a Olarte et al. (2025) y el «mayor volumen de datos» de Galárraga Salinas (2026); Chintalapudi et al. (2026) tiene siete autores.
  - «Máximo teórico aproximadamente de 88.000 observaciones» pasa a 87.648 horas-estación.
- **Redacción.** Se unificaron los tiempos verbales, se definieron las siglas en su primer uso, se redujeron los párrafos repetidos y se retiraron las afirmaciones causales no contrastadas (por ejemplo, sobre la menor frecuencia de excedencia de 2025).

## 4. Puntos que requieren su confirmación

1. Numeración 1.4 a 1.6: la plantilla indica «1.4 Objetivos: general y específicos»; el documento usa 1.4 Objetivo general, 1.5 Hipótesis y 1.6 Objetivos específicos.
2. Estudios anteriores a 2021 (Valencia et al., Franceschi et al. y Baena Salazar et al.): se incluyen por su relevancia regional.
3. Las atribuciones a algunos trabajos citados se apoyan en los resúmenes publicados, y así se declara en el texto («según el resumen consultado»); la lectura de los textos completos queda pendiente.
