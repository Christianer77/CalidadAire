# 06. Estado del arte (literatura revisada)

*Fuente: Doc. §2.1 y Anexo A. La revisión **no es sistemática**; las afirmaciones de ausencia se refieren a los estudios revisados y las búsquedas realizadas, no excluyen trabajos no indexados (especialmente en repositorios ecuatorianos).*

**Composición:** diez trabajos 2021–2026 (siete sobre Quito; dos de otras ciudades latinoamericanas: Curitiba y Huachac; uno de India por su aporte conforme) más seis por relevancia regional (Valencia et al. 2020; cuatro de Bogotá y Valle de Aburrá; uno de Cuenca).

## Mapa de estudios

| Línea | Estudio | Qué hizo (según el documento) | Por qué no resuelve nuestro problema |
|---|---|---|---|
| Determinista | Valencia et al. (2020) | Urban Background Model con datos de Quito 2008–2010 | Modelación evaluada con observaciones pasadas, no pronóstico previo |
| Determinista | Parra (2025) | WRF-Chem para episodios de combustión y pirotecnia de fin de año; propone uso preventivo | En el resumen no hay evaluación de desempeño predictivo a 24 y 48 h; requiere mucho cómputo y calibración |
| Empírica Quito | Zalakeviciute et al. (2021) | Gradient boosting para el impacto del paro de oct-2019 (NO2 −31,5 % a −32,4 %; CO −15,6 % a −19,9 %) | Reconstruye escenarios pasados, no predice |
| Empírica Quito | Chau et al. (2022) | Seis arquitecturas durante el confinamiento COVID-19; mejores LSTM y recurrentes bidireccionales | Ídem |
| Empírica Quito | Rybarczyk et al. (2025a, 2025b) | Mapeo cruzado convergente: relación PM2.5–humedad cambiante entre 2004–2005 y 2022–2024; efecto sobre la isla de calor | Ayudan a elegir variables; no desarrollan un predictor |
| Predictiva local | Mora González (2023) | Compara regresión lineal, SVM, árboles, vecinos, redes | Resumen no aclara horizonte ni si la meteorología es de la misma hora |
| Predictiva local | Galárraga Salinas (2026) | XGBoost en El Camal, 52.578 horas (2020–2025): MAE 5,438 µg/m³, R² 0,402 | Ídem; no aclara si el desempeño moderado se debe al algoritmo, la formulación o las variables |
| Andinas | Franceschi et al. (2018) Bogotá | MLP + PCA + k-means, promedio de 24 h siguientes (PM10 y PM2.5), 2010–2015 | Horizonte tomado de resúmenes; sin comparación diagnóstico/operativo |
| Andinas | Casallas et al. (2022) Bogotá | LSTM, 7 años de datos, meteorología y PM2.5 a 24 h | Idem |
| Andinas | Baena Salazar et al. (2019) Aburrá | Red neuronal, PM2.5 diario a 1 día, tres estaciones, eventos críticos | Idem |
| Andinas | Pérez-Carrasquilla et al. (2023) Aburrá | RF y gradient boosting, promedio 24 h hasta 4 días, 19 estaciones | Usa pronósticos meteorológicos globales, AOD y focos de incendio: información externa que aquí no se usa |
| Andinas | Buestán Andrade et al. (2025) Cuenca | LSTM, GRU, transformers sobre el AQI, una estación 2022; R² 0,701 (LSTM) | **Horizonte no especificado**: no se afirma que sea pronóstico a 24–48 h |
| Latam | Chaves et al. (2024) Curitiba | RF diario y LSTM horario (1 h); exactitud 99,37 % y 99,71 % (MAPE) vs línea ingenua 99,70 % | Enseña que una alta exactitud puede no distinguir al modelo de una referencia simple |
| Latam | Olarte et al. (2025) Huachac | Lasso/ridge/elastic net para AQI de PM2.5 con humedad y temperatura; R² ajustado 0,1483 | Capacidad explicativa limitada de esas dos variables |
| Incertidumbre | Chintalapudi et al. (2026) India | Regresión dinámica bayesiana + calibración conforme para emisiones anuales; IC 95 % cubrió las 35 evaluaciones | Datos anuales de inventario, no horarios de monitoreo urbano; sirve de precedente |

## Los cuatro vacíos (Doc. §2.1, "Vacíos identificados")
1. **Operativo vs diagnóstico:** ningún estudio revisado sobre Quito formula el problema en términos operativos ni mide cuánto desempeño se pierde al quitar la meteorología de la hora pronosticada. *Este proyecto lo cuantifica con un experimento pareado.*
2. **Incertidumbre:** en los trabajos locales revisados las predicciones no llevan intervalo ni probabilidad. *Aquí se adapta la ACI a series horarias de Quito.*
3. **Evaluación:** los estudios reportan sobre todo MAE, R² o exactitud; el valor de una alerta está en acertar los días con excedencia. *Se añaden F1, Brier y BSS y se comparan contra la climatología.*
4. **Horizonte:** no se encontró evidencia publicada del desempeño a 24 y 48 h con series de monitoreo para Quito (Anexo A).

## Anexo A, para defender la búsqueda (Doc. Anexo A)
- Dos consultas registradas: (1) pronóstico anticipado a 24–48 h en Quito: no se encontró ningún estudio; (2) otras ciudades andinas: cuatro estudios a un día o más y uno de Cuenca sin horizonte.
- **Límites:** el registro no conserva las cadenas de búsqueda literales ni el número de resultados revisados; el buscador tiene cobertura limitada a EE. UU. y los repositorios ecuatorianos están poco indexados; no se pudo abrir el texto completo de varios artículos (MDPI, Springer, ScienceDirect) y se usaron resúmenes o metadatos; el horizonte de Casallas y Franceschi viene de resúmenes.
- Pistas no incorporadas por no verificarse: tesis de la UMSA (La Paz, predice PM10), estudio de Cusco (2025), comparación de 44 algoritmos en Arequipa (2026), Coyhaique (Chile, no es ciudad andina de altura).

## Cómo contestar "¿por qué no hay comparación de cifras con otros estudios?"
El documento lo explica en §4.2: las estaciones, periodos, promedios y métricas difieren, y los resúmenes no dicen si usaron climatología como referencia. Con Galárraga Salinas (2026) las escalas de MAE son similares (5,438 frente a 5,901 y 6,012 operativo; 5,201 y 5,252 diagnóstico), pero **no son comparables**.
