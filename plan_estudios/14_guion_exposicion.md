# 14. Guion de exposición por diapositiva

**Base:** estructura de `PLANTILLA SUSTENTACIONES V2.pptx` (reports/informes/documents/). La plantilla tiene 5 diseños: **portada**, **agenda**, **tema** (título + texto), **tema con gráfica** (con línea de créditos) y **conclusiones**. No la modifiqué; este guion dice qué diseño usar en cada diapositiva.

**Datos:** todo sale del documento de tesis (cita entre paréntesis). Lo escrito en "Qué decir" es una redacción mía a partir de esas secciones.

**Pendientes:** el tiempo de exposición y el reparto entre Christian, Kevin y Rodrigo no están definidos; por eso no hay minutos y el campo "Presentador" queda por definir. Ajusta la cantidad de diapositivas al tiempo que te den (la versión corta está al final).

---

### 1. Portada · diseño *portada*
- **Título:** Pronóstico probabilístico de PM2.5 a 24 y 48 horas en Quito mediante Aprendizaje Automático
- **Integrantes:** Kevin Yitzhak Ambuludi Patiño, Rodrigo Eduardo Soria Villafuerte, Christian Eduardo Ruiz Zapata. Maestría en Ciencia de Datos y Máquinas de Aprendizaje con mención en Inteligencia Artificial, UIDE. (Sin nombre del tutor, por regla del proyecto.)
- **Presentador:** por definir.

### 2. Agenda · diseño *agenda*
Problema → Objetivos e hipótesis → Datos y método → Resultados → Prototipo → Límites y conclusiones.

### 3. El problema · diseño *tema*
- **En pantalla:** En Quito el PM2.5 diario supera con frecuencia los 15 µg/m³ de la OMS: 46,5 % de los días válidos en Belisario y 44,5 % en Centro (2021–2024). No hay un pronóstico probabilístico anticipado a 24 y 48 h evaluado de forma operativa en los estudios revisados.
- **Qué decir:** La ciudad conoce la calidad del aire registrada, pero no cómo evolucionará en los próximos días. Un pronóstico con un día de anticipación permitiría avisos y medidas preventivas. (§1.1, §1.2, Tabla 3.5.)

### 4. Objetivo e hipótesis · diseño *tema*
- **En pantalla:** Objetivo general (resumido): modelo probabilístico de PM2.5 a 24 y 48 h solo con datos REMMAQ. Hipótesis: LightGBM reduce el MAE ≥ 15 % frente a la persistencia (X) y no es peor que la climatología (Z = 0 %), en 2025, promedio de dos estaciones y en cada horizonte.
- **Qué decir:** Los márgenes se fijaron con 2022–2024 antes de mirar 2025. Z = 0 % porque en validación el peor caso fue −0,59 %. (§1.4, §1.5, Tabla 3.11.)

### 5. Qué hay y qué falta · diseño *tema*
- **En pantalla:** Cuatro vacíos: (1) operativo vs diagnóstico, (2) incertidumbre, (3) evaluación orientada a decisiones, (4) horizonte 24–48 h en Quito.
- **Qué decir:** Estudios de Bogotá y Valle de Aburrá muestran viabilidad en ciudades de altura; en Quito, los estudios revisados son explicativos o no precisan horizonte. La revisión no es sistemática. (§2.1, Anexo A.)

### 6. Datos · diseño *tema con gráfica*
- **En pantalla:** REMMAQ, Centro y Belisario, 2021–2025: 87.648 horas-estación, 97,13 % de horas válidas de PM2.5; sin imputación.
- **Gráfica sugerida:** Figura 3.3 (promedio diario con partición temporal) o Figura 3.4.
- **Qué decir:** Entrenamiento 2021–2024 (70.128 filas) y prueba 2025 (17.520). QA/QC invalidó 104 observaciones de PM2.5 (0,12 %) y conserva dato original y motivo. (§3.2, §3.3.)

### 7. Cómo evitamos trampas · diseño *tema con gráfica*
- **En pantalla:** Emisión a las 00:00; 27 predictores; validación cronológica 2021→2022, 2021–22→2023, 2021–23→2024 con hueco de 48 h; prueba de no fuga: 70 casos, 0 fugas.
- **Gráfica sugerida:** esquema de la línea de tiempo (el mini-esquema del archivo 07, §7.12).
- **Qué decir:** Nada posterior a la emisión entra al modelo; lo comprobamos con una prueba automática con controles positivos. (§3.4, Tablas 3.8 a 3.10.)

### 8. Modelos y referencias · diseño *tema*
- **En pantalla:** LightGBM (principal, pérdida L1, configuración 8) y HGB (contraste). Referencias: persistencia, climatología, modelo estadístico, escenario diagnóstico (no operativo).
- **Qué decir:** La climatología es la referencia exigente; el diagnóstico mide cuánto se pierde al no conocer la meteorología de la hora pronosticada. (§2.2, §3.5.)

### 9. Incertidumbre y probabilidad · diseño *tema*
- **En pantalla:** Intervalos del 90 % con inferencia conforme adaptativa (ACI); probabilidad de superar 15 µg/m³; alerta si p ≥ 0,5; 25 µg/m³ descriptivo.
- **Qué decir:** La cobertura no se garantiza; se verifica fuera de muestra. El corte de 0,5 no se optimiza para evitar sobreajuste. (§2.2, §3.5.)

### 10. Evaluación única de 2025 · diseño *tema*
- **En pantalla:** Configuración congelada y sellada (SHA-256); una sola lectura de 2025; ningún ajuste posterior.
- **Qué decir:** Se verificaron 7 huellas antes de leer 2025 y el registro consigna una sola lectura. (§3.6, Anexo B.)

### 11. Resultado principal · diseño *tema con gráfica*
- **En pantalla:** MAE 5,901 (D+1) y 6,012 µg/m³ (D+2). Mejora vs persistencia 25,36 % y 25,55 %; vs climatología 7,58 % y 5,62 %. Hipótesis: se cumple, con efecto modesto frente a la climatología.
- **Gráfica sugerida:** Figura 4.8 (MAE por método, horizonte y estación) y Tabla 4.11.
- **Qué decir:** En validación la mejora media frente a la climatología fue 3,55 % y 1,84 %; el efecto de 2025 no es el típico. (§4.2.)

### 12. Qué cuesta operar sin la meteorología de la hora · diseño *tema con gráfica*
- **En pantalla:** Pérdida diagnóstico → operativo: 0,700 µg/m³ (D+1) y 0,760 (D+2) en 2025; 0,738 en validación.
- **Gráfica sugerida:** Figura 4.4 (validación) y Tabla 4.14.
- **Qué decir:** Es la medición que no encontramos en los estudios revisados para Quito. (§4.2, §2.1.)

### 13. Intervalos y alertas · diseño *tema con gráfica*
- **En pantalla:** Cobertura 92,45 % y 92,55 % (amplitud ~24–25 µg/m³). Alerta 15 µg/m³: F1 0,581 y 0,542 vs persistencia 0,464 y 0,409, sin ventaja clara frente a la alerta climatológica (0,555 y 0,556). Probabilidades sobrestimadas. 25 µg/m³: no concluyente (6 eventos).
- **Gráfica sugerida:** Figura 4.11 (fiabilidad) o Figura 4.10 (ejemplo de intervalo).
- **Qué decir:** Cerca de la mitad de las alertas serían falsas alarmas; necesitan recalibrarse antes de usarse. (§4.2.)

### 14. Prototipo · diseño *tema con gráfica*
- **En pantalla:** App Streamlit en modo repetición con resultados de 2025 ya guardados; muestra pronóstico, intervalo y probabilidad; 1.383 combinaciones válidas; no emite pronósticos en vivo.
- **Gráfica sugerida:** Figura 3.7 (captura de la pantalla principal). Hay capturas en el proyecto: `capturas/prototipo_pantalla_principal.png`.
- **Qué decir:** Reproducimos las 96 predicciones del 15-ene-2025 sin diferencia. No debe usarse para decisiones de salud pública. (§3.6.)
- **Enlaces:** app `https://tesiscalidadairedmq-zecttazyvmkrjtxwgos4cq.streamlit.app/`; código `https://github.com/christianeruiza1977/tesis_calidad_aire_DMQ`.

### 15. Limitaciones · diseño *tema*
- **En pantalla:** Dos estaciones; un año de prueba con menos excedencias (40,2 % y 27,2 % de días sobre 15); sin pronósticos meteorológicos externos; intervalos anchos; probabilidades sobrestimadas; pocos eventos en 25 µg/m³.
- **Qué decir:** Las declaramos nosotros primero; el documento detalla 15 (§4.2).

### 16. Conclusiones y recomendaciones · diseño *conclusiones*
- **En pantalla:** Objetivos 1, 2, 3, 4 y 6 cumplidos; objetivo 5 y general parcialmente. Hipótesis: se cumple la regla, con efecto modesto. Recomendaciones: reportar climatología, evaluar lo operativo, sellar criterios, recalibrar, ampliar estaciones y años, usar el sistema solo como apoyo experimental.
- **Qué decir:** Ver guion de cierre en `09_conclusiones_recomendaciones.md` (§9.3). (§5.1, §5.2.)

### 17. Preguntas · diseño *portada* o *conclusiones*
Dejar visible el repositorio y el enlace del prototipo.

---

## Versión corta (si el tiempo es limitado)
Diapositivas 1, 3, 4, 7, 11, 12, 13, 15 y 16 (9 diapositivas). Quita agenda, estado del arte, datos, modelos, incertidumbre, evaluación única y prototipo, y deja el prototipo y el estado del arte como respuesta de reserva a las preguntas.

## Reparto sugerido (propuesta mía, por definir)
Un bloque por persona para que cada quien domine sus preguntas: **Problema y literatura** (3 a 5), **Datos y método** (6 a 10), **Resultados y cierre** (11 a 16). El documento no dice quién desarrolló cada parte, así que no asigné nombres.
