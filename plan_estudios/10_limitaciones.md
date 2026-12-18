# 10. Limitaciones y amenazas a la validez

*Fuente: Doc. §4.2 "Limitaciones y amenazas a la validez" (15 puntos) y §1.3. **Recomendación de defensa:** nombrarlas tú primero; el documento las declara todas.*

| # | Categoría | Limitación | Cómo defenderla (con lo que dice el documento) |
|---|---|---|---|
| 1 | Datos | Solo dos estaciones; no se validó en una estación no usada en el entrenamiento | Estaba prevista como opcional y no se realizó (§1.3). No hay evidencia de generalización; se recomienda ampliar |
| 2 | Datos | Sin imputación; se evaluaron 16.786 y 16.798 de 17.520 horas (95,8 % y 95,9 %) y 692 y 691 de 730 días | Pudo sesgar hacia horas con registros completos; es el costo de no imputar |
| 3 | Datos | Umbrales QA/QC con datos 2021–2024 (afecta pliegue 2022) y tolerancia de 1–2 errores diarios en calibración | Ninguno usa 2025; efecto estimado pequeño, no cuantificado |
| 4 | Diseño | **Un solo año de prueba**, distinto a los de validación | El bootstrap mide variabilidad dentro del año, no entre años; en validación hubo un P10 negativo en 1 de 6 casos |
| 5 | Diseño | Se conocía la frecuencia de excedencia de 2025 antes de congelar | Es parte de la descripción de los datos; no influyó en el ajuste ni en X y Z |
| 6 | Diseño | Sin pronósticos meteorológicos externos | Diferencia diagnóstico–operativo (0,700 y 0,760) muestra lo que este diseño no capta; no existe archivo homogéneo de pronósticos 2021–2025 |
| 7 | Diseño | X con HGB, Z con LightGBM; hipótesis con LightGBM | Con HGB, el peor P10 vs climatología fue −1,63 %: la conclusión sobre Z no depende del algoritmo; X se verificó con LightGBM (17,86 %) |
| 8 | Diseño | Modelos estáticos durante 2025 | En operación real se actualizarían; se recomienda reentrenamiento periódico |
| 9 | Diseño | Regla de decisión puntual, sin prueba estadística formal | El P10 es solo descriptivo |
| 10 | Modelo | Ruido del algoritmo y búsqueda optimista | Diferencia LightGBM–HGB similar a la de mejor y peor configuración (0,015 µg/m³): no debe interpretarse |
| 11 | Modelo | Intervalos horarios de ~24–25 µg/m³ vs nivel de 15; no hay cobertura condicional en días altos | Aportan poca información para decidir; se recomienda evaluarlo |
| 12 | Modelo | Probabilidades sobrestimadas en 2025 | Calibradas con 2024; se necesita recalibrar con regularidad |
| 13 | Evaluación | Solo 6 eventos > 25 µg/m³ por horizonte | Nivel descriptivo y no concluyente |
| 14 | Evaluación | MAE absoluto no comparable con validación | Comparar mejora relativa |
| 15 | Evaluación | Explicaciones de la diferencia de 2025 y de la sobrecobertura no contrastadas | Son hipótesis coherentes con los datos, no resultados |

## Otras advertencias declaradas en el documento
- Importancia por permutación ≠ causalidad ni ablación; no se hizo ablación por familias (§4.1).
- La radiación solar concentra las invalidaciones QA/QC; su importancia podría estar influida por los valores faltantes al mediodía; no se examinó (§4.1).
- Los intervalos de cobertura del ACI dependen de que se verifique fuera de muestra; la cobertura "no se garantiza" por la falta de intercambiabilidad (§2.2).
- Revisión de literatura no sistemática; resúmenes en lugar de texto completo en varios casos (§2.1, Anexo A).
- No se verificó la vigencia del Acuerdo Ministerial 097-A posterior al texto consultado del Registro Oficial (Anexo A, "Límites").
- Observación sobre CO.xlsx con tamaño distinto en disco; no afectó la huella de los datos de modelado (Anexo B).
