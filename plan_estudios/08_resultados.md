# 08. Resultados

*Fuente: Doc. capítulo 4 (§4.1 y §4.2). Todas las cifras de 2025 salen de una única ejecución.*

## 8.1 Qué variables importan (Doc. §4.1, Tabla 4.1, importancia por permutación en validación)
| Variable | D+1 (aumento de MAE, µg/m³) | D+2 |
|---|---|---|
| HORA_DIA | 0,260 | 0,320 |
| RS (radiación) del último día a la misma hora | 0,177 | 0,141 |
| DIA_SEMANA | 0,140 | 0,148 |
| MES | 0,122 | 0,126 |
| PM_MEDIA_7D | 0,102 | 0,163 |
| PM_MEDIA_ULT_DIA | 0,086 | 0,026 |
| PM_ULT_DIA_MISMA_HORA | 0,073 | 0,041 |

Tres lecturas del documento: (1) el **calendario pesa más**, coherente con que la climatología (mes y hora) sea tan exigente; (2) la memoria reciente del PM2.5 pesa menos al alejarse el horizonte, salvo el promedio de 7 días, cuyo rango entre años es amplio y llega a ser ligeramente negativo (inestable); (3) la meteorología rezagada aporta poco, salvo la radiación solar.

**Cuidado con la lectura física:** la importancia por permutación describe dependencia del modelo, no causa. La radiación a una hora fija se confunde con hora y estación del año, y fue la variable con más invalidaciones QA/QC (738 de 1.077), lo que podría contribuir a su importancia; **esto no se examinó**. No se hizo ablación por familias ni importancia del modelo diagnóstico (§4.1).

## 8.2 Validación 2022–2024 (Doc. §4.2)
- **Mejora vs persistencia (LightGBM):** de 20,09 % a 24,17 % (Tabla 4.2); peor P10 17,86 % → X = 15 %.
- **Mejora vs climatología (LightGBM):** de 0,44 % a 5,46 % (Tabla 4.3); P10 negativo (−0,59 %) en D+2 de 2022 → Z = 0 %.
- **MAE promedio de los 6 casos:** LightGBM 7,031; climatología 7,225; modelo estadístico 7,077; persistencia 9,093. LightGBM supera a persistencia y climatología en los seis pares; frente al modelo estadístico gana en cuatro y pierde en los de 2024 (por 0,05 en D+1 y 0,04 en D+2). Frente a HGB, diferencias ≤ 0,08 (Tabla 4.4).
- **Pérdida diagnóstico → operativo:** promedio 0,738 µg/m³, rango 0,631 a 0,836 (Tabla 4.5).
- **Intervalos ACI 90 % (2023–2024 agrupados):** cobertura 90,4 % (D+1) y 90,3 % (D+2), amplitud ~27 µg/m³; el método estático da coberturas casi iguales (Tabla 4.6).
- **Excedencia 15 µg/m³ (2023–2024):** BSS vs climatología 0,078 [0,010; 0,144] en D+1 (IC excluye 0) y 0,037 [−0,036; 0,105] en D+2 (IC incluye 0). F1 del modelo 0,668 y 0,649 frente a 0,610 y 0,567 de la persistencia (Tabla 4.7).
- **Excedencia 25 µg/m³ (2023–2024):** 50 y 51 eventos; una alerta en D+1 y ninguna en D+2 → precisión, exhaustividad y F1 **no definidos**; BSS vs climatología −0,025 y −0,058 con IC que incluyen 0.

## 8.3 Veredicto de 2025 por criterio (Doc. Tabla 4.8)
| Criterio | Resultado | Veredicto |
|---|---|---|
| C1 hipótesis (a) | 25,36 % (D+1), 25,55 % (D+2) | Se cumple |
| C2 hipótesis (b) | 7,58 % y 5,62 % de mejora | Se cumple, efecto pequeño |
| C3 estaciones | 25,06 % a 25,95 % vs persistencia; 2,66 % a 9,96 % vs climatología | Se cumple |
| C4 cobertura | 91,87 % a 93,23 %; amplitud 23,54 a 25,78 µg/m³ | Se cumple |
| C5 excedencia 15 | F1 > persistencia en las 4 combinaciones, sin ventaja clara frente a alerta climatológica; BSS con IC sin 0 solo en D+1 | Parcial |
| C6 excedencia 25 | 6 eventos por horizonte; BSS negativo con IC que incluye 0 | No concluyente |

## 8.4 Desempeño 2025 (Doc. Tablas 4.9 y 4.10, MAE en µg/m³)
| Método | D+1 Belisario | D+1 Centro | D+1 prom. | D+2 Belisario | D+2 Centro | D+2 prom. |
|---|---|---|---|---|---|---|
| Persistencia | 8,321 | 7,490 | 7,906 | 8,557 | 7,591 | 8,074 |
| Climatología | 6,589 | 6,181 | 6,385 | 6,576 | 6,163 | 6,370 |
| Modelo estadístico | 6,415 | 5,856 | 6,136 | 6,476 | 5,907 | 6,192 |
| HGB | 6,226 | 5,573 | 5,900 | 6,400 | 5,611 | 6,006 |
| **LightGBM operativo** | 6,236 | 5,565 | **5,901** | 6,402 | 5,621 | **6,012** |
| LightGBM diagnóstico | 5,526 | 4,876 | 5,201 | 5,582 | 4,922 | 5,252 |

Orden en todo: persistencia > climatología > estadístico > HGB ≈ LightGBM > diagnóstico (de mayor a menor error). Belisario tiene más error que Centro, coherente con su mayor frecuencia de excedencia. **HGB y LightGBM operativo difieren < 0,01 µg/m³**; no se aplicó prueba de significancia, la comparación es descriptiva.

## 8.5 Lectura honesta del tamaño del efecto (Doc. §4.2)
- Mejora vs persistencia de ~25 % incluye lo que la climatología ya logra (7,906 → 6,385).
- Frente a climatología: 7,58 % y 5,62 % en 2025, pero **3,55 % y 1,84 % en validación**; 2025 supera el máximo de validación (5,46 % y 3,32 %), así que no es el efecto esperado en un año típico.
- Por estación vs climatología: Belisario 5,35 % (D+1) y 2,66 % (D+2); Centro 9,96 % y 8,79 % (Tabla 4.12).
- El modelo lineal con los mismos predictores se queda cerca (mejoras 3,91 % y 2,80 % vs climatología): la ventaja del algoritmo sobre una regresión lineal es pequeña (Tabla 4.13).
- Una posible explicación de la ventaja restante (día de la semana, memoria reciente, radiación) **no se confirmó** con ablación.

## 8.6 Costo de operar sin la meteorología de la hora (Doc. Tabla 4.14)
| | Belisario | Centro | Promedio |
|---|---|---|---|
| D+1 pérdida (µg/m³) | 0,710 | 0,689 | **0,700** (13,45 % del MAE diagnóstico) |
| D+2 pérdida | 0,820 | 0,699 | **0,760** (14,47 %) |

En validación: 0,722 (D+1) y 0,753 (D+2) en promedio. Es la **magnitud del primer vacío**: el escenario diagnóstico sobrestima lo que se puede lograr al emitir un pronóstico. Es una cota superior de lo que aportaría un pronóstico meteorológico real, que tendría error; si ayudaría es **hipótesis para trabajo futuro, no un resultado** (§4.2).

## 8.7 Intervalos 2025 (Doc. Tabla 4.15, Figuras 4.9 y 4.10)
- ACI: cobertura 92,45 % (D+1) y 92,55 % (D+2); por estación 91,87 % a 93,23 %; amplitud 24,54 y 24,91 µg/m³.
- Sobrecobertura moderada (1,9 a 3,2 puntos sobre 90 %). Posible explicación (no contrastada): calibración con 2024, año con mayor error.
- Estático: cubre más (94,05 % a 95,49 %) con intervalos más anchos (~26,5–26,8) y **sale del 85–95 % en Centro**.
- Dos cautelas: son anchos frente al nivel de 15 µg/m³ (mucha incertidumbre) y **no se calculó la cobertura solo para días de concentración alta**. Además son intervalos horarios, no del promedio diario.

## 8.8 Excedencia de 15 µg/m³ en 2025 (Doc. Tablas 4.16 a 4.18)
- Días evaluados: 692 (D+1) y 691 (D+2), con 232 y 231 eventos.
- F1 del modelo 0,581 (D+1) y 0,542 (D+2) vs persistencia 0,464 y 0,409. En el 100 % y 99,9 % de las remuestras el F1 del modelo fue mayor.
- Precisión 0,528 y 0,534 (**cerca de la mitad de las alertas son falsas**); exhaustividad 0,647 y 0,550.
- BSS vs climatología: 0,086 [0,023; 0,161] en D+1 (excluye 0) y 0,038 [−0,022; 0,104] en D+2 (incluye 0 → no se afirma mejora). Por estación es positivo en 3 de 4 y negativo en Belisario D+2 (−0,028).
- BSS vs persistencia alto (0,450 y 0,476) pero la persistencia 0/1 es una referencia muy débil para Brier; no concluye nada.
- **Alerta climatológica:** F1 0,555 (D+1) y 0,556 (D+2). Modelo +0,026 en D+1 y −0,014 en D+2. En validación la climatológica era 0,459 y 0,457 contra 0,668 y 0,649 del modelo: en 2025 la referencia subió ~0,10 y la ventaja desapareció. **Sin ventaja clara.**
- **Fiabilidad (Tabla 4.18):** la frecuencia observada es menor que la probabilidad pronosticada en todas las clases; p. ej. D+1 clase 0,8–1,0: pronosticada 0,901 vs observada 0,761; D+2: 0,896 vs 0,692. **Probabilidades sobrestimadas**, coherente con calibrarlas con 2024 (más excedencias que 2025). Discriminación moderada: probabilidad media 0,591 en días con evento vs 0,396 sin evento (D+1); 0,551 vs 0,403 (D+2).
- **Caída del F1 vs validación** (0,668 → 0,581; 0,649 → 0,542): el F1 de la persistencia también cayó (0,610 → 0,464; 0,567 → 0,409), así que parte puede deberse a la menor frecuencia de eventos en 2025.

## 8.9 Nivel de 25 µg/m³ en 2025 (Doc. Tabla 4.19)
6 eventos por horizonte (5 en Belisario, 1 en Centro). Una alerta por horizonte: en D+1 falsa alarma; en D+2 un acierto. BSS agrupado vs climatología −0,024 [−0,262; 0,133] y −0,100 [−0,309; 0,031]. **No concluyente**; no permite afirmar que el modelo detecta los días de mayor concentración.

## 8.10 Validación vs prueba (Doc. Tabla 4.21 y Tabla 4.20)
- 2025 tuvo menos excedencias: sobre 15 µg/m³ fue **40,2 %** en Belisario y **27,2 %** en Centro (vs 2022–2024: 58,0/47,9/52,7 % y 55,8/46,8/45,7 %). Sobre 25: 1,4 % y 0,3 %.
- Todas las referencias bajaron su MAE en 2025; la medida comparable entre periodos es la **mejora relativa**, no el MAE absoluto.
- Se mantiene similar: la pérdida diagnóstico→operativo y el BSS 15 µg/m³ (0,078→0,086; 0,037→0,038).
- Empeora: F1 (0,668→0,581; 0,649→0,542), cobertura se aleja ~2 puntos hacia arriba, BSS 25 µg/m³ D+2 (−0,058→−0,100).
- **No se atribuye causa** sin evidencia adicional.

## 8.11 Discusión frente a otros estudios (Doc. §4.2)
- Galárraga Salinas (2026): MAE 5,438 en El Camal; misma escala pero no comparable (otra estación, partición y formulación no precisadas, sin referencias simples). Un MAE sin su referencia no permite juzgar habilidad.
- Chaves et al. (2024): una exactitud altísima no distingue de una línea ingenua; aquí pasa algo análogo con la persistencia, por eso se reporta la climatología.
- Bogotá y Aburrá: muestran que pronosticar a ≥ 1 día es viable en ciudades de altura; los resultados son coherentes con esa viabilidad para dos estaciones de Quito. No se comparan cifras.
- Chintalapudi et al. (2026): intervalos conformes conservadores, también aquí (coincidencia solo cualitativa; datos distintos).
- Rybarczyk et al. (2025a): la no estacionariedad entre décadas aconseja cautela al interpretar la diferencia de 2025.
- OMS: con 40,2 % y 27,2 % de días sobre 15 µg/m³ en 2025 se excede mucho lo permitido por la guía (3 o 4 días al año).
