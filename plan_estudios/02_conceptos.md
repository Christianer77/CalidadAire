# 02. Conceptos que debes dominar

*Las definiciones salen del Marco teórico (§2.2) y del Glosario (Tabla 2.1). Las "Notas didácticas" son mías y no vienen del documento.*

## Bloque A. El problema ambiental

**PM2.5.** Material particulado fino: partículas de menos de 2,5 micrómetros; se mide en µg/m³ (Tabla 2.1).

**Niveles de referencia.** La OMS recomienda no superar 15 µg/m³ en el promedio de 24 h ni 5 µg/m³ en el promedio anual (WHO, 2021; §2.2). Ese nivel de 24 h corresponde al percentil 99 de la distribución anual, es decir, admite 3 o 4 días de superación al año (§2.2).
- La norma ecuatoriana (MAE, 2015) fija 50 µg/m³ para 24 h y 15 µg/m³ anual (§2.2). Ninguna estación superó 50 en promedio diario en el periodo (máximo 34,1 en Belisario y 43,1 en Centro), por eso **la norma no sirve como umbral de evaluación** (§3.2).
- Por eso el trabajo usa **15 µg/m³ como umbral principal** y **25 µg/m³ como complementario** (§2.2).

**Día con excedencia / día válido.** Día cuyo promedio de 24 h supera el nivel; un día es válido si tiene al menos 18 de 24 horas con dato (criterio propio del proyecto) (Tabla 2.1; §3.2).

**REMMAQ.** Red Metropolitana de Monitoreo Atmosférico de Quito; fuente de todos los datos (Tabla 2.1).

## Bloque B. El diseño del pronóstico

**Emisión y horizontes.** El pronóstico se emite a las 00:00 del día D con datos hasta las 23:00 del día D−1. D+1 cubre de 24 a 47 h después de la emisión; D+2, de 48 a 71 h. Se entrena un modelo por horizonte (§1.3, §2.2).

**Pronóstico probabilístico.** En vez de un solo número, se entrega un intervalo y una probabilidad de superar un umbral, porque una falsa alarma tiene costo y la decisión depende de la confianza en la estimación (§2.2).

**Regla horaria a diaria.** El modelo predice las 24 horas; el promedio diario pronosticado es el promedio de esas 24 predicciones (§2.2, §3.5).

**Unidad de análisis.** Hora-estación: una estación durante una hora (Tabla 2.1).

## Bloque C. Evitar trampas (muy preguntado en defensas)

**Fuga de información (leakage).** Usar al entrenar o evaluar un dato que no existiría al emitir el pronóstico; produce resultados mejores que los reales (Tabla 2.1). El trabajo lo controla con una **prueba automática** que altera los datos desde la hora de emisión y reconstruye las muestras: si algún predictor cambia, hay fuga. Incluye controles positivos. Resultado: 70 casos, 0 fugas (§3.4, Tabla 3.9).

**Validación cronológica con ventana expansiva.** Los datos se ordenan en el tiempo y el modelo solo aprende de lo anterior. Pliegues: entrena 2021 → valida 2022; entrena 2021–2022 → valida 2023; entrena 2021–2023 → valida 2024. Entre entrenamiento y validación hay un **hueco de 48 h**. 2025 queda reservado como prueba (§2.2, §3.4, Tabla 3.10).
> Nota didáctica: mezclar al azar filtraría información futura porque horas vecinas se parecen mucho; el documento lo dice así en §2.2.

**Evaluación única.** 2025 se evalúa una sola vez, con la configuración congelada. Reglas: una sola ejecución, sin reentrenar tras ver resultados, sin ajustar hiperparámetros/variables/márgenes/cortes, y reportar cualquier resultado (§3.6).

**Sello de congelación.** Huella SHA-256 de los archivos que fijan la evaluación (márgenes, configuración, residuos de calibración, dependencias, base y cuaderno), generada antes de leer 2025 (§3.1, Anexo B, Tabla B.1).

## Bloque D. Modelos y referencias

**Gradient boosting / LightGBM.** Conjunto de árboles pequeños entrenados en secuencia; cada uno corrige los errores del anterior. LightGBM es el algoritmo principal (versión 4.7.0, pérdida L1 para coincidir con el MAE) (§2.2, §3.5). **HGB** (HistGradientBoosting de scikit-learn) se usa solo como contraste y fijó el margen X (§3.4, §3.5).

**Las cuatro líneas base (§2.2).**
| Línea base | Qué hace |
|---|---|
| Persistencia | Usa el valor de la misma hora del último día completo observado |
| Climatología | Promedio histórico de la estación por mes y hora del día, solo con años de entrenamiento |
| Modelo estadístico | Regresión lineal (MCO) con los mismos predictores operativos + indicadores de hora y mes |
| Modelo diagnóstico | Mismo algoritmo e hiperparámetros, más la meteorología de la hora objetivo; **no es operativo** |

**Escenario operativo vs diagnóstico.** Operativo: solo lo disponible hasta la emisión. Diagnóstico: además usa la meteorología observada de la hora pronosticada, que no existe al emitir. Sirve como cota superior; equivale a un pronóstico meteorológico perfecto (§2.2, §4.1).

**Importancia por permutación.** Cuánto sube el MAE al barajar una variable en validación. Mide dependencia del modelo, **no causa física**, y no es lo mismo que una ablación (§3.5, §4.1).

## Bloque E. Incertidumbre y probabilidad

**Predicción conforme.** Usa errores de calibración para ajustar el ancho del intervalo hasta cubrir el nivel nominal (90 %) sin asumir una distribución del error. Su garantía exige datos intercambiables, algo que una serie horaria de PM2.5 no cumple (autocorrelación, estacionalidad, cambios de distribución) (§2.2).

**ACI (inferencia conforme adaptativa; Gibbs y Candès, 2021).** Corrige el nivel de error α a medida que se observan errores: α(t+1) = α(t) + γ (α − err(t)), con γ = 0,005 y α = 0,10. Para respetar lo que se conoce al emitir, usa solo errores hasta T−k, con k = 2 (D+1) y k = 3 (D+2). Se calibra con los residuos del año de validación anterior (§3.5).
> Nota didáctica: "adaptativa" significa que el intervalo se ensancha o estrecha según cómo le fue en los días recientes.

**Cobertura y amplitud.** Proporción de observados dentro del intervalo y ancho medio (Tabla 2.1). La cobertura se verifica fuera de muestra y **no se garantiza** (§2.2).

**Probabilidad de excedencia.** Se obtiene del promedio pronosticado más los errores diarios con signo del año de validación anterior; es la proporción de esos valores que superan el nivel. Se emite alerta si p ≥ 0,5; el corte **no se optimiza** (§3.5).

## Bloque F. Métricas

| Métrica | Definición en el documento |
|---|---|
| MAE | Promedio de las diferencias absolutas |
| RMSE | Raíz del error cuadrático medio; penaliza más los errores grandes |
| Mejora % | 1 − MAE_modelo / MAE_referencia |
| Precisión, exhaustividad, F1 | De los días en alerta, proporción que superó el nivel; de los días que superaron, proporción detectada; media armónica |
| Brier (BS) | Error cuadrático medio entre probabilidad y resultado 0/1 (menor es mejor) |
| BSS | 1 − BS/BS_ref; positivo si mejora a la referencia. Referencias: frecuencia climatológica por estación y mes, y persistencia diaria como probabilidad 0/1 |
| Bootstrap por bloques | Remuestrea bloques de 7 días (1.000 remuestras) para medir variabilidad respetando la dependencia temporal |
| Percentil 10 | Medida prudente de la mejora; se usa para fijar X y Z |

(Fuente: Tabla 2.1 y §2.2, §3.4.)

**Márgenes X y Z.** X = mejora mínima frente a la persistencia; Z = frente a la climatología. Regla: se toma el percentil 10 de la mejora por remuestreo en bloques, el peor entre los 6 pares año–horizonte, y se redondea hacia abajo (X a múltiplos de 5 puntos; Z a 1 punto). Si el valor antes de redondear no es positivo, no se demuestra superioridad y no se agrega tolerancia (§2.2, §3.4).
