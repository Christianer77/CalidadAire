# 11. Preguntas probables del tribunal

**Aviso:** las preguntas son una **anticipación mía** (el documento no trae preguntas del tribunal). Las **respuestas base** sí están construidas solo con el documento; la sección entre paréntesis indica dónde comprobarlas. Practica cada una en voz alta en menos de 90 segundos.

## A. Problema y alcance
**1. ¿Por qué PM2.5 y por qué 15 µg/m³?**
Es el nivel OMS para 24 h (WHO, 2021) y en Quito se superó en el 46,5 % (Belisario) y 44,5 % (Centro) de los días válidos 2021–2024. La norma ecuatoriana de 50 µg/m³ no sirve: el máximo diario fue 34,1 y 43,1 µg/m³ (§1.2, §2.2, §3.2).

**2. ¿Por qué 25 µg/m³ como segundo nivel?**
Porque la frecuencia de superar 15 µg/m³ es alta; se añade 25 µg/m³, que se superó en 3,5 % y 2,8 % de los días. Se evalúa solo de forma descriptiva (§3.2, §3.5).

**3. ¿Por qué solo dos estaciones y por qué Centro y Belisario?**
Son las que cuentan con PM2.5 y variables auxiliares durante todo el periodo de estudio (§3.3). La validación en una estación no usada en el entrenamiento estaba prevista como opcional y no se realizó; es limitación y trabajo futuro (§1.3, §4.2).

**4. ¿Por qué no usaron pronósticos meteorológicos externos (Open-Meteo, etc.)?**
No existe un registro homogéneo de pronósticos emitidos con 24 y 48 h de antelación que cubra 2021–2025 para las variables relevantes (§1.3). La pérdida de 0,700 y 0,760 µg/m³ indica lo que ese diseño no capta; incorporarlos es trabajo futuro, como hipótesis (§4.2, §5.2).

**5. ¿Qué aporta la tesis frente a Galárraga Salinas (2026) o Mora González (2023)?**
Sus resúmenes no aclaran el horizonte ni si la meteorología es de la misma hora que la concentración estimada; aquí el problema se formula en términos operativos, con líneas base exigentes y midiendo la pérdida diagnóstico→operativo (§1.2, §2.1). El documento aclara que no es un defecto de esos trabajos, pues pueden ser adecuados con fines explicativos (§2.1).

## B. Datos
**6. ¿Cómo trataron los datos faltantes?** No se imputó nada; las horas sin medición quedan como nulos con motivo «sin medición» (§3.3). Las muestras con faltantes o sin persistencia se excluyen de la evaluación (95,8 % y 95,9 % de las horas evaluadas; §4.2, limitación 2).

**7. ¿Qué es un día válido?** Un día con al menos 18 de 24 horas con dato; es criterio propio porque el marco de la REMMAQ no fija completitud diaria (§3.2).

**8. ¿Cómo hicieron el QA/QC y por qué no eliminaron filas?** Reglas del marco REMMAQ y decisiones propias; un valor de contaminante se invalida solo si cumple dos o más criterios. Se conserva dato original, validado, indicador y motivo para auditar cualquier decisión (§3.3). Se invalidaron 104 observaciones de PM2.5 (0,12 %).

**9. ¿Por qué RS tiene 738 invalidaciones?** La regla de salto (> 300 W/m² por hora) puede coincidir con nubosidad real; se marcan para revisión antes de descartarlas (§3.3).

## C. Variables y fuga de información
**10. ¿Cómo garantizan que no hay fuga de información?**
(1) Diseño: emisión a las 00:00 con datos hasta D−1. (2) Prueba automática: altera todos los datos desde la emisión y reconstruye; 70 casos, 0 fugas, con controles positivos. (3) Las tablas de modelado nunca contienen 2025 y una función detiene la ejecución si aparece (§3.1, §3.4, Tabla 3.9).

**11. ¿Por qué validación cronológica y no aleatoria?** Mezclar al azar filtraría información futura porque las horas cercanas se parecen mucho (§2.2).

**12. ¿Para qué el hueco de 48 horas?** Evita que una muestra de entrenamiento use información posterior a la emisión más temprana del año evaluado (§3.4).

**13. ¿Qué variables pesan más?** Calendario (hora, día de la semana, mes), luego radiación solar de la víspera y PM2.5 rezagado. Es importancia por permutación: no es causalidad ni ablación (§4.1).

## D. Modelos
**14. ¿Por qué LightGBM y por qué pérdida L1?** Datos tabulares con rezagos y calendario, entrenamiento viable en equipo convencional; la pérdida L1 es coherente con el MAE de la hipótesis (§2.2, §3.5). HGB queda como contraste.

**15. Si HGB da lo mismo, ¿para qué LightGBM?** Es cierto: la diferencia es < 0,01 µg/m³ y similar a la que hay entre configuraciones (0,015). El documento lo declara y no la interpreta (§4.2, limitación 10).

**16. ¿Por qué no usaron ARIMA?** Con emisión a las 00:00 y horizontes de 24–71 h, un ARIMA horario solo reproduciría el ciclo diario medio, equivalente a la climatología (§3.5).

**17. ¿Cómo eligieron los hiperparámetros?** 12 configuraciones; menor MAE promedio de 6 casos en validación; configuración 8. La búsqueda es optimista pero la diferencia mejor–peor es 0,015 µg/m³; no se ajustó nada con 2025 (§3.5, Tabla 3.12).

**18. ¿Qué es el escenario diagnóstico y para qué sirve?** Mismo algoritmo con la meteorología de la hora pronosticada; no es operativo. Se usa para medir cuánto se pierde al pasar a lo operativo (§2.2, §4.2).

## E. Hipótesis y evaluación
**19. ¿Por qué Z = 0 %? ¿No es una hipótesis demasiado fácil?**
Z salió de aplicar la misma regla fijada antes de 2025: peor P10 de la mejora frente a climatología en validación = −0,59 % (LightGBM) y −1,63 % (HGB). Como no es positivo, la validación no demuestra superioridad y no se agrega tolerancia después. Por eso el documento mismo califica el resultado como efecto modesto (§1.5, §3.4).

**20. ¿Cómo evitaron sobreajustar a 2025?** Configuración congelada y sellada con SHA-256 antes de leer 2025; verificación de 7 huellas; una sola lectura registrada en bitácora; sin reentrenar ni ajustar después (§3.6, Anexo B).

**21. ¿No es un solo año de prueba muy poco?** Sí, es limitación reconocida: el bootstrap mide variabilidad dentro del año, no entre años. En validación hubo un caso con P10 negativo. Se recomienda más años de prueba (§4.2 limitación 4, §5.2).

**22. ¿Por qué mejora más en 2025 que en validación?** 2025 tuvo menos excedencias (40,2 % y 27,2 % vs 45–58 % en 2022–2024) y todas las referencias bajaron su MAE; no se atribuye causa sin evidencia, y el efecto de 2025 no debe tomarse como típico (§4.2, Tablas 4.20 y 4.21).

**23. ¿No hicieron una prueba estadística de la hipótesis?** No; la regla es puntual y el P10 es solo descriptivo. Está declarado (§4.2 limitación 9).

## F. Incertidumbre y alertas
**24. ¿Qué garantiza la cobertura de los intervalos?** Nada garantiza la cobertura en un año; la conforme exige intercambiabilidad y una serie horaria no la cumple. Por eso se usa ACI y se verifica fuera de muestra (§2.2). Cobertura 92,45 % y 92,55 % en 2025, sobrecobertura moderada; método estático 94–95 %, y en Centro sale del 85–95 % (§4.2).

**25. ¿Por qué un intervalo de 24–25 µg/m³ es útil?** Es un resultado honesto: refleja alta incertidumbre y aporta poca información para decidir frente a un nivel de 15 µg/m³; además no se calculó cobertura en días de concentración alta (§4.2, limitación 11).

**26. ¿Cómo calculan la probabilidad de excedencia?** Promedio diario pronosticado + errores diarios con signo del pliegue anterior; probabilidad = proporción que supera el nivel; alerta si p ≥ 0,5 (§3.5).

**27. ¿Por qué el corte de 0,5 y no uno que maximice el F1?** Optimizarlo con las mismas predicciones sobreajustaría el umbral (§3.5).

**28. ¿Sirve la alerta de 15 µg/m³?** Supera a la persistencia (F1 0,581 y 0,542 vs 0,464 y 0,409) pero no tiene ventaja clara frente a la alerta climatológica (0,555 y 0,556). Cerca de la mitad de las alertas son falsas y las probabilidades están sobrestimadas. No debe emitirse como alerta binaria sin recalibrar (§4.2, §5.2).

**29. ¿Por qué no F1 para 25 µg/m³?** Con 0 a 27 días por estación y año el F1 es inestable; en validación el corte 0,5 emitió una sola alerta en D+1 y ninguna en D+2, así que ni siquiera está definido. Se usa Brier y BSS (§3.5, Tabla 4.7).

## G. Interpretación y aplicación
**30. ¿La mejora del 25 % es buena?** Es contra una referencia débil. La climatología ya reduce el MAE de la persistencia de 7,906 a 6,385. Frente a ella la ganancia es 7,58 % y 5,62 % en 2025 (3,55 % y 1,84 % en validación) (§4.2).

**31. ¿Se puede usar el modelo hoy para alertas públicas?** No. El documento recomienda tratarlo como apoyo experimental, recalibrar, validar en más años y estaciones y comparar siempre con climatología. El prototipo advierte que no debe usarse para decisiones de salud pública (§3.6, §5.2).

**32. ¿El prototipo pronostica en tiempo real?** No: modo repetición con resultados de 2025 ya guardados; incluye una demostración que reproduce las 96 predicciones del 15-ene-2025 (§3.6).

**33. ¿Qué harían con más tiempo?** Más estaciones y años, reentrenamiento periódico, pronósticos meteorológicos externos si hay archivo homogéneo, contaminantes auxiliares con ablación, recalibración y cobertura condicional (§5.2).

**34. ¿Cómo se reproduce todo?** Un cuaderno con semillas fijas (42 base; 43–47), LightGBM determinista, versiones del entorno y huellas SHA-256 documentadas; el cuaderno no se modificó tras evaluar 2025 (Anexo B).

## H. Preguntas incómodas (prepáralas con el equipo)
- "Si la hipótesis se cumple con Z = 0 %, ¿qué dice eso del modelo?" → Solo que no es peor que la climatología; el efecto es modesto (§4.2).
- "¿La radiación solar es causa del PM2.5?" → No: la permutación no es causalidad; además hay un posible efecto de las invalidaciones QA/QC no examinado (§4.1).
- "¿Por qué la cobertura subió a 92–93 % si la nominal es 90 %?" → Posible calibración con 2024 (más error), no contrastada (§4.2).
- "¿El resultado vale para toda Quito?" → No; dos estaciones y un año (Resumen, §4.2).
- "¿Se cumplieron los plazos en semanas?" → El documento dice que no se evaluó (§5.1). Usa una de las tres respuestas del archivo 13 (sección B.3); no afirmes que se cumplieron, porque el documento no lo respalda.
