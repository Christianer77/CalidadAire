# 03. Problema, justificación y alcance

## Definición del problema (Doc. §1.1)
- En Quito el promedio diario de PM2.5 suele superar el umbral OMS de 15 µg/m³ (WHO, 2021). Parra (2025) reporta que los niveles medios máximos de 24 h al inicio de cada año entre 2020 y 2025 oscilaron entre 13,4 y 217,8 µg/m³, y la mayoría superó 15.
- La REMMAQ registra cada hora contaminantes y meteorología. Son datos de acceso público, pero hay que revisar calidad, continuidad y disponibilidad antes de predecir.
- El reto: usar esos datos para anticipar los días de altas concentraciones y apoyar medidas preventivas.

## Justificación (Doc. §1.2)
1. **Frecuencia de excedencia:** 44,5 % (Centro) y 46,5 % (Belisario) de los días válidos 2021–2024 sobre 15 µg/m³ (Tabla 3.5).
2. **Utilidad:** con un día de anticipación, personas sensibles podrían reducir exposición y las autoridades dar avisos. El producto por estación y horizonte es pronóstico + intervalo + probabilidad de superar 15 µg/m³. Las alertas innecesarias pueden debilitar la confianza pública.
3. **Vacío de literatura:** en los estudios revisados sobre Quito no se encontró un pronóstico a 24 y 48 h evaluado en escenario operativo con líneas base de persistencia y climatología. Los estudios predictivos locales revisados (Mora González, 2023; Galárraga Salinas, 2026) no aclaran horizonte ni si la meteorología es de la misma hora que la concentración estimada.
4. **Aporte central:** entrenar el mismo algoritmo en escenario diagnóstico y operativo con las mismas particiones y medir cuánto desempeño se pierde. No se encontró esa medición para Quito.
5. **Otras ciudades andinas:** hay pronósticos a 1 día o más en Bogotá y Valle de Aburrá; para Cuenca el horizonte no se especifica en la fuente consultada.
6. **Viabilidad técnica:** Python, pandas, numpy, scikit-learn, LightGBM, statsmodels, matplotlib; equipos convencionales; ACI implementado directamente en el código.
7. **Viabilidad temporal:** plan de 12 semanas (2 cierre de datos, 2 variables y líneas base, 3 gradient boosting, 2 incertidumbre, 1 evaluación final, 1 prototipo, 1 redacción y sustentación).

## Alcance (Doc. §1.3)
**Dentro**
- Solo datos REMMAQ: PM2.5, meteorología y, como auxiliares, CO, NO2, O3 y SO2 (los auxiliares no entran al modelo que fijó X y Z).
- Estaciones **Centro y Belisario**; periodo **1-ene-2021 a 31-dic-2025**.
- Emisión a las 00:00, horizontes D+1 y D+2, un modelo por horizonte.
- Validación cronológica 2022–2024; 2025 como prueba única.
- Intervalos del 90 % y probabilidad de superar 15 µg/m³ (y 25 µg/m³ complementario).
- Prototipo de consulta sin pretensión de operación permanente.

**Fuera**
- Pronósticos meteorológicos externos (Open-Meteo u otros): no existe un registro homogéneo de pronósticos emitidos con 24 y 48 h de antelación para 2021–2025.
- Predicción de otros contaminantes, modelos de transporte químico (WRF-Chem), inventarios de emisiones, análisis epidemiológicos, sensores, satélite.
- Despliegue en infraestructura municipal o integración con sistemas oficiales de alerta.
- Validación en una estación no usada en el entrenamiento (estaba prevista como opcional y **no se realizó**).

**Tres limitaciones principales anticipadas en el alcance:** sin pronósticos meteorológicos externos; pocos días sobre 25 µg/m³; el año de prueba tiene menos excedencias que los de validación.
