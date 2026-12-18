# 09. Conclusiones y recomendaciones

*Fuente: Doc. capítulo 5 (§5.1 y §5.2). Las conclusiones siguen el orden de los objetivos específicos.*

## 9.1 Conclusiones (Doc. §5.1)
1. **Obj. 1, datos. Cumplido.** 87.648 horas-estación, 97,13 % de horas válidas de PM2.5 (Tablas 3.3 y 3.4). No se imputó ningún valor.
2. **Obj. 2, variables. Cumplido.** 27 predictores operativos; prueba ampliada de 70 casos, sin fugas (Tabla 3.9).
3. **Obj. 3, comparación con 4 líneas base. Cumplido, con efecto modesto frente a la climatología.** MAE 5,901 (D+1) y 6,012 (D+2); mejoras de 25,36 % y 25,55 % vs persistencia y 7,58 % y 5,62 % vs climatología. Ninguna estación peor que la persistencia. HGB iguala o supera a LightGBM. El efecto de 2025 vs climatología fue mayor que el máximo observado en validación.
4. **Obj. 4, incertidumbre. Cumplido, con sobrecobertura moderada.** ACI cubrió 91,87 % a 93,23 % por estación (92,45 % y 92,55 % promedio); amplitudes 24,54 y 24,91 µg/m³: cobertura cercana al nominal pero intervalos amplios frente al nivel de 15 µg/m³.
5. **Obj. 5, probabilidad de excedencia. Cumplido parcialmente.** 15 µg/m³: F1 > persistencia en las 4 combinaciones (0,581 vs 0,464 y 0,542 vs 0,409) pero sin ventaja clara frente a la alerta climatológica (0,555 y 0,556); BSS 0,086 en D+1 (IC sin 0) y 0,038 en D+2 (IC con 0). 25 µg/m³: no concluyente con 6 eventos. Probabilidades de 2025 sobrestimadas.
6. **Obj. 6, prototipo. Cumplido.** App experimental con 1.383 combinaciones válidas y demostración que reproduce sin diferencia las 96 predicciones del 15-ene-2025. Modo repetición, sin pronóstico en tiempo real.
7. **Hipótesis. Se cumple la regla fijada, con efecto modesto frente a la climatología.** Limitada a dos estaciones y un año de prueba, con menor frecuencia de excedencia que en validación.
8. **Objetivo general. Cumplido parcialmente.** Se desarrolló y evaluó un modelo a 24 y 48 h para dos estaciones usando solo datos REMMAQ, con intervalos y probabilidades. Límites: ventaja pequeña sobre la climatología, alerta 15 µg/m³ sin superar claramente la climatológica, probabilidades que requieren recalibración.

**Mensajes de cierre del documento:** la climatología es la referencia más exigente; operar sin la meteorología de la hora pronosticada costó 0,700 y 0,760 µg/m³ en 2025 (0,722 y 0,753 en validación); según la importancia por permutación (no ablación), el calendario es lo más relevante.

## 9.2 Recomendaciones (Doc. §5.2)

**Metodológicas**
1. Reportar la climatología además de la persistencia.
2. Evaluar y reportar el escenario operativo; el diagnóstico solo como cota superior, con la pérdida medida.
3. Fijar y sellar los criterios antes de abrir el año de prueba y comparar las alertas también con la alerta climatológica.
4. Comparar con mejora relativa entre periodos de distinta frecuencia de excedencia y usar varios años de prueba para estimar la variabilidad del efecto.
5. Verificar la fiabilidad de las probabilidades por clase y reportar el F1 junto con la frecuencia de eventos.

**Trabajo futuro**
1. Más estaciones y validar en una estación no usada en el entrenamiento.
2. Más años de prueba y reentrenamiento periódico.
3. Incorporar pronósticos meteorológicos externos cuando exista un archivo histórico homogéneo emitido con 24 y 48 h de antelación (hipótesis por contrastar).
4. Evaluar CO, NO2, O3 y SO2 con ablación por familias.
5. Recalibrar probabilidades con datos recientes y evaluar cobertura condicional en días de concentración alta.
6. Ampliar el prototipo hacia un pronóstico con datos recientes, con indicación de su alcance experimental.

**Para un eventual uso por la autoridad ambiental, con cautela**
1. Tratarlo como apoyo experimental a la decisión, no como sustituto del monitoreo ni de los criterios oficiales.
2. Comunicar probabilidad e intervalo solo tras recalibrar con datos recientes; no emitir una alerta binaria (precisión ~0,53: cerca de la mitad serían falsas alarmas).
3. No usar el nivel de 25 µg/m³ para decisiones.
4. Antes de cualquier uso operativo: validación en más años y estaciones, protocolo de reentrenamiento y recalibración, y seguimiento frente a la climatología.

## 9.3 Cómo cerrar la defensa (guion sugerido, con base en §5.1)
"Logramos pronosticar PM2.5 a 24 y 48 horas con datos solo de la REMMAQ y con rigor para evitar fugas. El modelo supera ampliamente a la persistencia y no es peor que la climatología, con ventaja modesta. Medimos que operar sin la meteorología de la hora pronosticada cuesta unos 0,7 µg/m³ de MAE. Los intervalos cubren lo esperado pero son anchos y las probabilidades necesitan recalibrarse, por lo que lo entendemos como apoyo experimental y no como sistema de alerta."
> Guion mío, escrito solo con afirmaciones del §5.1.
