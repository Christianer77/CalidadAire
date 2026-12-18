# Verificación bibliográfica del anteproyecto (PM2.5, Quito)

Fecha de verificación: 2026-11-12. Método: metadatos contrastados con Crossref (api.crossref.org), página del editor o repositorio institucional y, cuando fue posible, el documento primario descargado. Donde un editor bloqueó el acceso automático (HTTP 403 o redirección a login) se indica en "Límites de la verificación". No se inventó ningún DOI, página ni número de Registro Oficial; lo no confirmado figura como "NO VERIFICADO".

Leyenda de estado: VERIFICADA / NO LOCALIZADA / DATOS DISTINTOS (con detalle) / PARCIAL (existe, pero parte de lo atribuido no se pudo confirmar).

---

## A. Las cuatro fuentes citadas en el texto y ausentes de la lista

### A1. Valencia et al. (2020)

**Referencia APA 7:**

Valencia, V. H., Hertel, O., Ketzel, M., & Levin, G. (2020). Modeling urban background air pollution in Quito, Ecuador. *Atmospheric Pollution Research, 11*(4), 646–666. https://doi.org/10.1016/j.apr.2019.12.014

- URL/DOI consultado: DOI anterior (resuelto vía Crossref API y registro del repositorio de la Universidad de Surrey, https://openresearch.surrey.ac.uk/esploro/outputs/journalArticle/Modeling-urban-background-air-pollution-in/99512329802346 ; registro AGRIS-FAO https://agris.fao.org/search/es/records/65dec83a0f3e94b9e5d14988).
- Estado: **VERIFICADA**. Autores, año, volumen, número y páginas coinciden en las tres fuentes.
- Contenido (según resumen): Urban Background Model (Aarhus) aplicado a Quito para 2009; CO, NO2, NOx, O3, PM2.5 y SO2 horarios; seis estaciones; inventario escalado con factores de calibración; buen desempeño salvo SO2, "lo que sugiere revisar los datos de emisión"; aplicado también a 2008 y 2010 con desempeño similar.
- Candidatos considerados:
  1. **Valencia et al. (2020), Atmospheric Pollution Research 11(4)**: encaja con lo que el anteproyecto atribuye (modelo UBM, 2008–2010, excepción del SO2, inventario que requiere revisión, "escalar no basta"). **Es el trabajo correcto.**
  2. Valencia, Levin y Ketzel (2022), "Downscaling global anthropogenic emissions for high-resolution urban air quality studies", *Atmospheric Pollution Research, 13*, 101516, https://doi.org/10.1016/j.apr.2022.101516 (verificado en Crossref): trata de desagregar emisiones ECLIPSE-CLE para Quito (2015, 2017, escenario 2040). No encaja: el año es 2022 y no menciona el SO2 ni las simulaciones 2008–2010.
- Observación de contenido: el UBM es un modelo de dispersión evaluado contra observaciones de 2008–2010 (reconstrucción), no un pronóstico con antelación. El encabezado del anteproyecto ("La línea determinista: pronóstico con antelación real") le queda grande a Valencia et al.; conviene matizar que este trabajo es de modelación, no de pronóstico. (Inferido del resumen; no se leyó el texto completo.)

### A2. Organización Mundial de la Salud (2021)

**Referencia APA 7** (edición en inglés, la única verificada):

World Health Organization. (2021). *WHO global air quality guidelines: Particulate matter (PM2.5 and PM10), ozone, nitrogen dioxide, sulfur dioxide and carbon monoxide*. https://www.who.int/publications/i/item/9789240034228

- Cita en el texto: (World Health Organization [WHO], 2021) y luego (WHO, 2021). Si se quiere "Organización Mundial de la Salud (OMS, 2021)" hay que citar una edición en español, cuya existencia no se verificó; la lista debe usar el mismo autor que el texto.
- ISBN 978-92-4-003422-8 (electrónico), 978-92-4-003421-1 (impreso). Licencia CC BY-NC-SA 3.0 IGO. Publicado el 22-sep-2021. La página del editor no muestra DOI: **no se asigna DOI**.
- URL consultadas: página del editor (https://www.who.int/publications/i/item/9789240034228) para título, año e ISBN. El PDF de WHO IRIS devolvió 403/login; el texto se leyó en una copia alojada por otro sitio (https://www.winchester.gov.uk/assets/attach/31475/9789240034228-eng.pdf), cuyo ISBN y cita sugerida coinciden. Recomendado: confirmar la Tabla 0.1 en el PDF del propio editor antes de entregar.
- Valores confirmados en la tabla de recomendaciones (copia indicada): PM2.5 anual: nivel AQG **5 µg/m³**; PM2.5 24 h: nivel AQG **15 µg/m³**, con nota "99th percentile (i.e. 3–4 exceedance days per year)". Metas intermedias PM2.5 anual: 35, 25, 15, 10; 24 h: 75, 50, 37,5, 25.
- Estado: **VERIFICADA** (valores 5 y 15 y regla de 3–4 superaciones al año confirmados).
- Observación: el anteproyecto dice que la OMS "recomienda no superar 15 µg/m³ en el promedio de 24 horas". La guía lo expresa como percentil 99 (3–4 días de superación por año). Conviene añadir esa regla: superar 15 µg/m³ en un día aislado no equivale a incumplir la guía.

### A3. Gibbs y Candès (2021)

**Referencia APA 7:**

Gibbs, I., & Candès, E. (2021). Adaptive conformal inference under distribution shift. *Advances in Neural Information Processing Systems, 34*. https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html

- Preprint: arXiv:2106.00170 (https://arxiv.org/abs/2106.00170; v1 1-jun-2021, v3 oct-2021).
- URL consultadas: página de actas de NeurIPS 2021 (autores, título, volumen 34, año) y página virtual de NeurIPS (presentado como oral).
- Estado: **VERIFICADA**. Páginas y editores no figuran en la página de actas: **NO VERIFICADOS**, por eso se omiten. Si el formato exige editores y páginas, tomarlos del PDF de papers.nips.cc.
- Nota: la documentación de MAPIE cita este artículo para su método "aci" (ver A6).

### A4. Acuerdo Ministerial 097-A (2015), Ministerio del Ambiente

**Referencia APA 7:**

Ministerio del Ambiente del Ecuador. (2015). *Acuerdo Ministerial No. 097-A: Anexo 4 del Libro VI del Texto Unificado de Legislación Secundaria del Ministerio del Ambiente (TULSMA), Norma de calidad del aire ambiente o nivel de inmisión*. Registro Oficial, Edición Especial No. 387, 4 de noviembre de 2015, pp. 6–7 y 52–59.

- Fuente primaria leída: texto del Registro Oficial (escaneo en https://faolex.fao.org/docs/pdf/ecu155133.pdf, 10 páginas; extraído localmente). Ficha: https://www.ecolex.org/es/details/legislation/acuerdo-no-97a-norma-de-calidad-del-aire-ambiente-o-nivel-de-inmision-anexo-4-libro-vi-de-la-calidad-ambiental-del-texto-unificado-de-la-legislacion-secundaria-del-ministerio-del-ambiente-lex-faoc155133/
- Confirmado en el texto: encabezado "Registro Oficial, Edición Especial N° 387, miércoles 4 de noviembre de 2015"; "No. 097-A", firmado por la Ministra del Ambiente (Lorena Tapia Núñez), **"Dado en Quito, a 30 de julio de 2015"**.
- Límites PM2.5 (Anexo 4, 4.1.1): promedio aritmético anual **15 µg/m³**; promedio de 24 h **50 µg/m³**. Texto exacto de superación: "se considera sobrepasada la norma… cuando el percentil 98 de las concentraciones de 24 horas registradas durante un período anual en cualquier estación monitora sea mayor o igual a 50 µg/m³".
- Estado: **VERIFICADA** (número, fecha de suscripción, Registro Oficial y límites). Las páginas "6–7 y 52–59" son las impresas en el escaneo; confirmar el rango exacto si la guía de estilo lo pide.
- NO VERIFICADO: si el anexo sigue vigente en la fecha de entrega (no se buscaron reformas posteriores).
- Observación: la norma evalúa el límite diario con el percentil 98 anual, no con un día aislado. El anteproyecto dice que ninguna estación superó 50 µg/m³ en promedio diario; eso es compatible, pero la redacción debería aclarar el criterio del percentil 98.

---

## B. Referencias que el nuevo texto va a citar

### B5. Brier (1950)

Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review, 78*(1), 1–3. https://doi.org/10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2

- Consultado: Crossref API (autor, revista, vol. 78, nº 1, pp. 1–3, enero de 1950, DOI) y resolución del DOI hacia journals.ametsoc.org.
- Estado: **VERIFICADA**. (Título "Verification of forecasts expressed in terms of probability", tal como lo registra Crossref; en la lista APA se escribe en minúscula tras la primera palabra.)

### B6. LightGBM y MAPIE

**LightGBM:**

Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., Ye, Q., & Liu, T.-Y. (2017). LightGBM: A highly efficient gradient boosting decision tree. *Advances in Neural Information Processing Systems, 30*, 3146–3154. https://proceedings.neurips.cc/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html

- Consultado: página de actas de NeurIPS (ocho autores, título, volumen 30, 2017). Páginas 3146–3154: provienen del BibTeX que devolvió el buscador, **no** de la página de actas; confirmar en el PDF.
- Estado: **VERIFICADA** (metadatos); páginas **PARCIAL**.

**MAPIE (referencia citable):**

Taquet, V., Blot, V., Morzadec, T., Lacombe, L., & Brunel, N. (2022). *MAPIE: An open-source library for distribution-free uncertainty quantification* (arXiv:2207.12274). arXiv. https://doi.org/10.48550/arXiv.2207.12274

- Consultado: https://arxiv.org/abs/2207.12274. Es un preprint enviado al taller ICML 2022 "Distribution-free uncertainty quantification"; la página no lista referencia de revista. Es la única referencia primaria citable de la biblioteca.
- Estado: **VERIFICADA** como preprint. No existe (en lo hallado) artículo revisado por pares de MAPIE.
- Para el método de series temporales, la documentación de MAPIE (clase `MapieTimeSeriesRegressor` en versiones 0.x, renombrada `TimeSeriesRegressor` en 1.x; métodos "enbpi" y "aci") cita tres trabajos que sí conviene citar en el texto:
  - Gibbs, I., & Candès, E. (2021), ver A3 (método "aci").
  - Xu, C., & Xie, Y. (2021). Conformal prediction interval for dynamic time-series. En *Proceedings of the 38th International Conference on Machine Learning* (Vol. 139, pp. 11559–11569). PMLR. https://proceedings.mlr.press/v139/xu21h.html (verificado en PMLR).
  - Zaffran, M., Féron, O., Goude, Y., Josse, J., & Dieuleveut, A. (2022). Adaptive conformal predictions for time series. En *Proceedings of the 39th International Conference on Machine Learning* (Vol. 162, pp. 25834–25866). PMLR. https://proceedings.mlr.press/v162/zaffran22a.html (verificado en PMLR).
- Aviso de reproducibilidad: fijar y declarar la versión de MAPIE, porque el nombre de la clase cambió entre 0.x y 1.x. (Cambio de nombre tomado de las páginas de documentación indexadas; la página teórica de la documentación devolvió 404.)

---

## C. Las 10 referencias existentes

Metadatos contrastados con Crossref; cifras contrastadas con el resumen del editor o el repositorio.

| # | Referencia | Estado | Detalle |
|---|---|---|---|
| 1 | Chau et al. (2022), Front. Big Data 5, 842455, doi:10.3389/fdata.2022.842455 | **VERIFICADA** | Cuatro autores correctos. Resumen: cinco arquitecturas DL más GBM (seis en total), cinco contaminantes, LSTM y BiRNN superan a las demás: coincide con lo atribuido. |
| 2 | Chaves et al. (2024), Front. Big Data 7, 1412837, doi:10.3389/fdata.2024.1412837 | **VERIFICADA con matices** | Autores, revista y DOI correctos. Datos 2020–2022, altura de la capa límite como variable principal, ERA5 para esa variable: correctos. Matices: (a) el 99 % es "exactitud" derivada del MAPE (99,37 % RF diario; 99,71 % LSTM a 1 h); en la Tabla 1 la línea base ingenua horaria obtiene 99,70 %, casi igual que el LSTM; (b) el trabajo tiene también un modelo diario (RF), así que "el horizonte se limita a una hora" y "Curitiba opera con horizontes de cero a una hora" es inexacto: hay un horizonte de un día. |
| 3 | Chintalapudi et al. (2026), Emiss. Control Sci. Technol. 12(2), doi:10.1007/s40825-026-00308-8 | **DATOS DISTINTOS (formato)** | El artículo tiene **siete autores** (Chintalapudi, Reddy, Ponugoti, Raju L. B., A. Sunanda, P. Saritha, Mitikie) y número de artículo **23**; la lista omite tres autores y el número (APA 7 admite hasta 20 autores). Publicado 17-ago-2026. Contenido: CH4, CO2, N2O, NOx y PM2.5 (no "contaminantes del aire" solamente); datos anuales EDGAR 1970–2024; los intervalos conformes al 95 % cubrieron las 35 evaluaciones de origen móvil por contaminante y los autores los califican de conservadores: coincide. |
| 4 | Galárraga Salinas (2026), UPS, hdl:123456789/33328 | **VERIFICADA** | Repositorio: 52 578 observaciones horarias, XGBoost mejor (MAE 5,438 µg/m³; RMSE 6,925; R² 0,402); MLR, RF y XGBoost comparados; fecha de publicación julio de 2026; tutor Carlos Andrés Ulloa Vaca. Pendiente: el repositorio devolvió el título en inglés; verificar que el título en español de la lista sea literalmente el del documento. "Mayor volumen de datos" entre los antecedentes no se verificó. |
| 5 | Mora González (2023), PUCE, hdl:123456789/45108 | **VERIFICADA** | Tesis de la Maestría en Ciencia de Datos, Facultad de Ingeniería, PUCE, 2023 (portada del PDF). Modelos: lineal, SVR (soporte vectorial), árbol de predicción, KNN y red neuronal (índice del PDF). Nombre en portada: "Bairon Hernán" (el anteproyecto lo escribe "B. H."). El resumen del repositorio no nombra los algoritmos; se confirmaron en el PDF. |
| 6 | Olarte et al. (2025), Atmosphere 16(3), 323, doi:10.3390/atmos16030323 | **VERIFICADA (parcial en el detalle)** | Siete autores y datos bibliográficos correctos. Confirmado: 16 543 registros, regresión lineal/lasso/ridge/elastic net, R² ajustado 0,1483 (el anteproyecto dice 0,148, bien redondeado). Matices: la variable respuesta es el **índice PM2.5 AQI**, no µg/m³, y solo hay dos regresores (humedad y temperatura). **No se pudo confirmar** (MDPI bloqueó el acceso al texto) la altitud de 3 275 m ni que los autores concluyan "humedad y temperatura no bastan". |
| 7 | Parra (2025), Atmosphere 16(5), 495, doi:10.3390/atmos16050495 | **DATOS DISTINTOS** | Existe y los metadatos coinciden. Resumen: "air quality records at the beginning of 2020 to 2025 (6 years) ranged between 13.4 and 217.8 µg m⁻³ (maximum mean levels for 24 h), most of them being higher than 15.0". El anteproyecto dice "concentraciones **horarias**" entre 13,4 y 217,8: son **máximos de promedio de 24 h** al inicio de cada año, no valores horarios de un período continuo 2020-2025. El "93 %" no aparece en el resumen: **NO LOCALIZADO** (el texto completo no fue accesible). Es correcto que propone mapas de emisión como insumo de pronóstico preventivo. |
| 8 | Rybarczyk et al. (2025a), Front. Big Data 8, 1710462 | **DATOS DISTINTOS** | Metadatos correctos. El texto del artículo analiza **dos ventanas** (2004–2005 y 2022–2024; ventanas de 100 días por distrito según la sección de datos), cuatro distritos (Belisario, Cotocollao, Carapungo, El Camal). Los "veinte años" son el marco temporal comparado, no veinte años de datos horarios continuos. El resultado es una relación bidireccional y variable en el tiempo (antes RH→PM2.5, ahora PM2.5→RH), no solo "PM2.5 y humedad". |
| 9 | Rybarczyk et al. (2025b), Front. Big Data 8, 1546223 | **VERIFICADA** | CCM, Quito, relación causal confirmada en zonas más urbanizadas, hipótesis de efecto umbral no lineal: coincide. |
| 10 | Zalakeviciute et al. (2021), Appl. Sci. 11(24), 12083 | **VERIFICADA** | Siete autores correctos. Resumen: NO2 −31,5 a −32,36 %; CO −15,55 a −19,85 % (el anteproyecto redondea a 32,4 y 15,6/19,9; aceptable). |

Referencias citadas en el texto que están en la lista: las 10 aparecen. Las que se citan en el texto y no están en la lista: Valencia et al. (2020), OMS (2021), Gibbs y Candès (2021), Acuerdo Ministerial 097-A (2015); además del texto nuevo: Brier, Ke et al., Taquet et al.

---

## D. Búsqueda ampliada: pronóstico de PM2.5 a 24–48 h en Quito y ciudades andinas

Resultado para **Quito**: no se encontró ningún estudio publicado de pronóstico anticipado de PM2.5 a 24–48 h con series de monitoreo (dos búsquedas amplias). Esto no demuestra ausencia: el buscador es limitado a EE. UU. y los repositorios institucionales ecuatorianos están poco indexados.

Resultado para **otras ciudades andinas**: sí existen estudios de pronóstico a un día o más, así que el enunciado "No existe evidencia publicada sobre el desempeño alcanzable a veinticuatro y cuarenta y ocho horas en un contexto andino de altura" **debe matizarse**.

1. Pérez-Carrasquilla, J. S., Montoya, P. A., Sánchez, J. M., Hernández, K. S., & Ramírez, M. (2023). Forecasting 24 h averaged PM2.5 concentration in the Aburrá Valley using tree-based machine learning models, global forecasts, and satellite information. *Advances in Statistical Climatology, Meteorology and Oceanography, 9*(2), 121–135. https://doi.org/10.5194/ascmo-9-121-2023
   Pronostica el promedio de 24 h de PM2.5 hasta 4 días antes en 19 estaciones del Valle de Aburrá (Medellín), con bosques aleatorios y gradient boosting frente a regresión lineal; usa observaciones en tiempo real, pronósticos GFS, AOD de CAMS y focos de incendio MODIS. Verificado en Crossref y resumen. Es el contraejemplo más fuerte, y además usa pronósticos meteorológicos externos, lo que el anteproyecto descarta por falta de histórico homogéneo. Medellín está a ~1 500 m, por debajo de Quito.
2. Baena Salazar, D., Jiménez, J. F., Zapata, C. E., & Ramírez-Cardona, Á. (2019). Red neuronal artificial aplicado para el pronóstico de eventos críticos de PM2.5 en el Valle de Aburrá. *DYNA, 86*(209), 347–356. https://doi.org/10.15446/dyna.v86n209.63228
   Red neuronal que pronostica la concentración diaria de PM2.5 con un día de anticipación, con datos de tres estaciones; orientada a eventos críticos. Verificado en la página de la revista y Crossref.
3. Casallas, A., Ferro, C., Celis, N., Guevara-Luna, M. A., Mogollón-Sotelo, C., Guevara-Luna, F. A., & Merchán, M. (2022). Long short-term memory artificial neural network approach to forecast meteorology and PM2.5 local variables in Bogotá, Colombia. *Modeling Earth Systems and Environment, 8*(3), 2951–2964. https://doi.org/10.1007/s40808-021-01274-6
   LSTM entrenado con 7 años de la red de monitoreo de Bogotá (~2 600 m); pronostica variables meteorológicas y PM2.5 a 24 h y lo propone como insumo de alerta temprana. Metadatos verificados en Crossref (publicado en línea el 13-sep-2021; el volumen 8 es de 2022: confirmar el año en la página del editor). El horizonte de 24 h proviene de un fragmento del resumen que devolvió el buscador; Springer pidió autenticación y no se leyó el texto completo. Es el antecedente más cercano en altitud y en la lógica "pronosticar primero la meteorología".
4. Franceschi, F., Cobo, M., & Figueredo, M. (2018). Discovering relationships and forecasting PM10 and PM2.5 concentrations in Bogotá, Colombia, using artificial neural networks, principal component analysis, and k-means clustering. *Atmospheric Pollution Research, 9*(5), 912–922. https://doi.org/10.1016/j.apr.2018.02.006
   Perceptrón multicapa con PCA y k-means; datos 2010–2015 de 13 estaciones; pronóstico del promedio de PM10 y PM2.5 de las próximas 24 h en las estaciones Kennedy y Parque Simón Bolívar, más modelos horarios. Metadatos verificados en Crossref; el horizonte, según resúmenes secundarios (no se accedió al texto del editor).
5. Buestán Andrade, P. A., Carrión Zamora, P. E., Chamba Lara, A. E., & Pazmiño Piedra, J. P. (2025). Una evaluación integral de las técnicas de IA para predecir el índice de calidad del aire: RNN y transformers [A comprehensive evaluation of AI techniques for air quality index prediction: RNNs and Transformers]. *INGENIUS, 33*, 60–75. https://doi.org/10.17163/ings.n33.2025.06
   Cuenca (Ecuador, ~2 500 m): LSTM, GRU y Transformers sobre el índice de calidad del aire con datos de una estación de 2022 (R² 0,701 el LSTM). La página no especifica el horizonte, por lo que **no se puede afirmar** que sea un pronóstico a 24–48 h; se lista como lead cercano que hay que abrir. Título original en español según la revista; la traducción entre corchetes es mía.
6. Pista no verificada: tesis de la UMSA (La Paz), "Predicción de la calidad del aire en la ciudad de La Paz mediante el enfoque del aprendizaje automático" (https://repositorio.umsa.bo/handle/123456789/40408), predice PM10, no PM2.5; horizonte y métricas no verificados. No se cuenta como referencia confirmada. También se vio un benchmark de 44 algoritmos en Arequipa (Sensors 2026, doi:10.3390/s26134315) que, según un buscador, no evalúa horizontes de 24 h; MDPI bloqueó el acceso, no verificado.

No se localizó nada específico para Cusco que sea pronóstico a 24 h (un estudio de 2025 en *Sustainability*, doi:10.3390/su17020394, desarrolla regresiones para PM2.5/PM10 de 2017–2020; no se verificó el horizonte). Coyhaique (Chile) tiene un pronóstico de día siguiente, pero no es una ciudad andina de altura; no se cuenta.

### Afirmaciones absolutas del anteproyecto que esto contradice o exige matizar

- "No existe evidencia publicada sobre el desempeño alcanzable a 24 y 48 horas en un contexto andino de altura" (Estado del arte, cuarto vacío; Justificación): **contradicha** al menos por Casallas et al. (Bogotá, 24 h), Franceschi et al. (Bogotá, 24 h) y Pérez-Carrasquilla et al. (Medellín, hasta 4 días). Redacción sugerida: "en Quito no se halló evidencia publicada de pronóstico operativo a 24–48 h; en otras ciudades andinas existen estudios a 24 h (Bogotá, Medellín), que no usan el mismo diseño pareado diagnóstico/operativo".
- "Tanto los trabajos locales como el de Curitiba operan con horizontes de cero a una hora": Curitiba incluye un modelo diario (Chaves et al., 2024).
- "Ningún estudio sobre Quito ha formulado el problema en términos operativos": no se halló lo contrario, pero sigue siendo una afirmación de ausencia; usar "no se encontró en la revisión realizada".
- Parra (2025) y el rango 13,4–217,8: ver fila 7.
- La OMS (2021) como umbral de 15 µg/m³ sin la regla de 3–4 días al año; el límite ecuatoriano de 50 µg/m³ evaluado con percentil 98 anual.

## E. Límites de la verificación

- No se pudo abrir (403, login o PDF binario sin texto) el texto de: Atmosphere (MDPI) 16(3) y 16(5), Springer (Chintalapudi, Casallas), ScienceDirect (Franceschi), WHO IRIS. Para esos casos se usó el resumen vía Crossref o el buscador. Las cifras de Parra (93 %) y la altitud de Olarte (3 275 m) quedan sin localizar.
- Las páginas de NeurIPS no muestran editores ni (para Gibbs y Candès) páginas.
- No se verificó la vigencia actual del Acuerdo Ministerial 097-A.
