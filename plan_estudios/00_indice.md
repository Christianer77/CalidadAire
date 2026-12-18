# Plan de estudios para la defensa de la tesis

**Tema:** Pronóstico probabilístico de PM2.5 a 24 y 48 horas en Quito mediante aprendizaje automático (estaciones Centro y Belisario, datos REMMAQ 2021–2025).

**Fuente única de este plan:** el documento `TESIS - Pronóstico probabilístico Quito PM2-5 (24-48 horas) mediante ML.docx` (carpeta `reports/informes/documents/`). Cada cifra o afirmación lleva entre paréntesis la sección o tabla del documento de donde sale, por ejemplo *(Doc. §4.2, Tabla 4.11)*. Si algo no está en el documento, se marca como **PENDIENTE**.

**Convenciones**
- `§` = apartado del documento de tesis. `Tabla`/`Figura` = numeración del documento.
- "Nota didáctica" = explicación mía para entender mejor; **no viene del documento**. Todo lo demás sí.
- D+1 = día siguiente completo (24 h); D+2 = día subsiguiente completo (48 h).
- Este plan no incluye el nombre del tutor, según la regla del proyecto.

## Archivos

| # | Archivo | Para qué sirve |
|---|---------|----------------|
| 01 | [01_resumen_una_pagina.md](01_resumen_una_pagina.md) | Explicar toda la tesis en 2 minutos |
| 02 | [02_conceptos.md](02_conceptos.md) | Conceptos que debes dominar (qué es y cómo se usa aquí) |
| 03 | [03_problema_justificacion_alcance.md](03_problema_justificacion_alcance.md) | Por qué se hizo y hasta dónde llega |
| 04 | [04_objetivos.md](04_objetivos.md) | Objetivo general y 6 específicos con indicador |
| 05 | [05_hipotesis.md](05_hipotesis.md) | La hipótesis, los márgenes X y Z y cómo se contrastó |
| 06 | [06_estado_del_arte.md](06_estado_del_arte.md) | Literatura revisada y los 4 vacíos |
| 07 | [07_metodologia_desarrollo.md](07_metodologia_desarrollo.md) | Datos, QA/QC, variables, validación, modelos, incertidumbre |
| 08 | [08_resultados.md](08_resultados.md) | Resultados de validación y de 2025, con su lectura honesta |
| 09 | [09_conclusiones_recomendaciones.md](09_conclusiones_recomendaciones.md) | Conclusiones por objetivo y recomendaciones |
| 10 | [10_limitaciones.md](10_limitaciones.md) | Las 15 limitaciones y cómo defenderlas |
| 11 | [11_preguntas_tribunal.md](11_preguntas_tribunal.md) | Preguntas probables con respuesta base y sección |
| 12 | [12_cifras_clave.md](12_cifras_clave.md) | Tarjeta de cifras para memorizar |
| 13 | [13_pendientes_y_preguntas.md](13_pendientes_y_preguntas.md) | Lo que falta confirmar contigo y respuestas sobre los plazos |
| 14 | [14_guion_exposicion.md](14_guion_exposicion.md) | Guion por diapositiva con la plantilla de sustentación |

## Ruta de estudio sugerida

La defensa está prevista **del 25 de enero al 11 de febrero de 2027** (dato dado por Christian; la fecha exacta dentro de esa ventana sigue pendiente). Con fecha de actualización **18-dic-2026** faltan 38 días para el 25-ene y 55 para el 11-feb. El plan termina los estudios **antes del 25-ene** para cubrir el peor caso. Cada sesión es de 1,5 a 2 horas.

| Sesión | Qué estudiar | Meta al terminar |
|--------|--------------|------------------|
| 1 | 01 resumen + 02 conceptos (bloques A y B) | Poder explicar PM2.5, OMS 15 µg/m³, horizontes D+1/D+2, emisión 00:00 |
| 2 | 02 conceptos (C a E) + 03 problema | Poder explicar fuga de información, escenario diagnóstico vs operativo, conforme/ACI |
| 3 | 04 objetivos + 05 hipótesis | Decir de memoria los 6 objetivos y la hipótesis con X = 15 % y Z = 0 % |
| 4 | 06 estado del arte | Citar los 4 vacíos y 3 o 4 estudios clave |
| 5 | 07 metodología (datos, QA/QC, variables, validación) | Dibujar en una hoja el flujo y la partición 2021–2024 / 2025 |
| 6 | 07 metodología (modelos, intervalos, probabilidad, protocolo 2025) | Explicar la evaluación única y el sello de congelación |
| 7 | 08 resultados + 12 cifras | Decir las cifras de 2025 sin mirar y su lectura honesta |
| 8 | 09 conclusiones + 10 limitaciones | Ser el primero en nombrar las limitaciones |
| 9 | 11 preguntas del tribunal (en voz alta) | Responder cada pregunta en menos de 90 segundos |
| 10 | Simulacro completo con el equipo (Kevin y Rodrigo) | Cronometrar y repartir quién responde qué |

### Calendario sugerido (actualizado el 18-dic-2026; ajústalo a tu agenda)
| Semana | Fechas | Sesiones |
|---|---|---|
| 1 | 18–23 dic 2026 | 1 y 2 |
| 2 | 24–30 dic | 3 (semana ligera por fin de año) |
| 3 | 31 dic – 6 ene 2027 | 4 y 5 |
| 4 | 7–13 ene | 6 y 7 |
| 5 | 14–20 ene | 8 y 9 |
| 6 | 21–24 ene | 10 (simulacro con Kevin y Rodrigo) y repaso de `12_cifras_clave.md` y `13` |
| Ventana de defensa | 25 ene – 11 feb | 20 minutos diarios de `12` y de las preguntas incómodas de `11` hasta conocer tu fecha exacta |

Además: `14_guion_exposicion.md` es la guía de diapositivas para la exposición.

## Reglas de oro para la defensa (todas salen del propio documento)

1. La hipótesis **se cumple**, pero el efecto frente a la climatología es **modesto**. No exageres (Doc. §4.2, Tabla 4.8).
2. El resultado se limita a **dos estaciones y un año de prueba** (Doc. Resumen, §4.2).
3. El nivel de 25 µg/m³ es **no concluyente** (6 eventos por horizonte).
4. Las probabilidades de 2025 estaban **sobrestimadas** y necesitan recalibración antes de usarse.
5. El prototipo funciona en **modo de repetición**; no emite pronósticos en vivo.
