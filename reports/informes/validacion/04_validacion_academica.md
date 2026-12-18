# Validación académica — 2026-11-12 (4ta versión, borradores markdown)

**Alcance:** `reports/informes/documents/borrador/` — `cap1_introduccion.md`, `cap2_revision_literatura.md` (incluye la lista única de referencias), `cap3_desarrollo.md`, `cap4_analisis_resultados.md`, `cap5_conclusiones_recomendaciones.md`, `resumen_cambios_4ta_version.md`. Contrastado con: la 3ra versión (texto extraído), `observaciones.md` (6 observaciones, texto literal), `referencias_verificadas.md`, `01_validacion_metodologica_pre_2025.md` y `02_validacion_metodologica_post_2025.md`. Se excluyen los apéndices «Trazabilidad de cifras». No se verificaron cifras (es tarea de `validador-cifras`) ni se comprobó ninguna URL/DOI fuera de lo ya registrado en `referencias_verificadas.md`; lo allí marcado como no verificado se mantiene como «no verificada».

**Veredicto:** APROBADO CON OBSERVACIONES. Ninguna observación del tutor queda «no atendida», no hay citas sin entrada, falta ninguna sección de la plantilla ni aparece «72 horas». **No es entregable todavía**: los marcadores A-01 a A-04 deben resolverse antes de ensamblar el documento.

## Resumen

La estructura, la numeración y la lista de referencias están en buen estado: bosquejo y cuerpo coinciden, «CAPÍTULO» lleva tilde, las 20 entradas están citadas y viceversa. Los hallazgos metodológicos H-01, H-02, H-04, M-03 y M-04 están reflejados con fidelidad, y el prototipo (objetivo 6) figura como no cumplido. Los problemas están en tres frentes: (1) soporte pendiente de los vacíos (Anexo A vacío, textos completos de Mora González y Galárraga sin leer), (2) lenguaje de proceso interno y rutas del repositorio dentro del texto académico, y (3) varias conclusiones y afirmaciones de causalidad más fuertes que la evidencia. Además hay 3 figuras/tablas citadas solo después de aparecer y 12 tablas/figuras que nunca se citan en el texto.

## Estado de las observaciones del tutor

| # | Observación (texto literal resumido) | Estado | Evidencia (apartado y frase breve) | Pendiente |
|---|---|---|---|---|
| 1 | Añadir climatología como línea base; la hipótesis debe exigir mejora frente a ella «con un margen fijado de la misma forma que el 15 %» | ATENDIDA | 1.5: «(b) presenta un MAE no mayor que el de la climatología»; 2.2 «Líneas base» (cuarta referencia en 2.2 y 3.4); Tabla 3.13; Tabla 4.6 | Se adoptó Z = 0 % (no «mejora con margen»). Está justificado en 1.5 y 3.4 («no se demuestra superioridad»), como el tutor permitía; declararlo también en el mensaje de entrega. |
| 2 | Indicar cómo se evaluará 25 µg/m³ (descriptivo o Brier) y si se usan años de validación | ATENDIDA | 1.6 obj. 5: «Brier y BSS sobre los años de validación… sin F1»; 3.5 «Decisión sobre el nivel de 25 µg/m³»; 4.2 «Nivel de 25 µg/m³» | Ninguno. Aclarar al tutor que sus «≈10 días por estación» resultaron 5 y 1 en 2025. |
| 3 | Añadir Valencia et al. (2020), OMS (2021), Gibbs y Candès (2021), Acuerdo 097-A; frase repetida en Valencia | ATENDIDA | Lista de referencias (cap. 2): las cuatro entradas presentes; 2.1 «Valencia»: una sola mención del inventario | Marcadores abiertos dentro de las entradas (Gibbs, Acuerdo) y mezcla OMS/WHO (A-09). |
| 4 | Matizar «ningún estudio sobre Quito…» y «no existe evidencia… a 24 y 48 h en contextos andinos» | PARCIAL | 1.2: «En los estudios revisados no se encontró ninguno»; 2.1 «La revisión no es sistemática» | El soporte citado («dos búsquedas ampliadas… Anexo A») no existe (Anexo A `[POR COMPLETAR]`); persisten «el vacío es específico de Quito… no de los Andes» (1.2, 2.1) y «los trabajos locales revisados operan con modelos explicativos o contrafactuales» (2.1), que contradice a Mora González y Galárraga (A-01, A-10, A-14). |
| 5 | Bosquejo y numeración coherentes con el documento | ATENDIDA | Bosquejo: 1.1–1.6, 2.1–2.3, 3.1–3.6, 4.1–4.2, 5; coinciden con los encabezados del cuerpo; «CAPÍTULO» con tilde en los 5 capítulos | Menores: el bosquejo conserva un marcador `[POR COMPLETAR]`; cap. 5 usa `###` sin numerar bajo `#`; la plantilla dice «1.4 Objetivos: general y específicos» y aquí son 1.4–1.6 con la Hipótesis en medio (el tutor aceptó 1.4–1.6; confirmarlo) (A-20). |
| 6 | Completar la oración de 1.3 «La posibilidad de generar intervalos…» | ATENDIDA | 1.3: «Se evaluó la generación de intervalos de incertidumbre y de probabilidades de excedencia» | Verbo presente, pero en pretérito dentro de un apartado de alcance; «nivel guía diario» es ambiguo con dos niveles (A-16). |

## Hallazgos

### CRÍTICO

Ninguno. (Los marcadores abiertos que bloquean la entrega están clasificados como ADVERTENCIA con «Bloquea: Sí» porque son placeholders declarados por el autor, no errores del texto.)

### ADVERTENCIA

- **[A-01] Anexo A inexistente, pero citado como respaldo.** `cap1`, bosquejo: «Anexo A… [POR COMPLETAR: tabla con fecha, base o buscador, cadena…]»; `cap2` 2.1: «dos búsquedas ampliadas no hallaron estudios de ese tipo (Anexo A)» y «se incorporaron a partir de una búsqueda ampliada… (Anexo A)». Corrección: completar el anexo con las búsquedas registradas en `referencias_verificadas.md` §D (incluir la limitación: buscador restringido y repositorios ecuatorianos poco indexados) o, si no se completa, eliminar la remisión y dejar solo «en los estudios revisados». **Bloquea: Sí.**
- **[A-02] El primer vacío descansa en textos no leídos.** `cap1` 1.2, `cap2` 2.1 («Formulación diagnóstica y operativa…») y `cap4` 4.2 («Discusión frente a los estudios revisados», 3 marcadores): `[POR VERIFICAR: contrastar con el texto completo de Mora González (2023) y Galárraga Salinas (2026)]`. Corrección: leer ambos textos (Mora ya fue abierto en PDF según `referencias_verificadas.md`, Galárraga solo en resumen) y decir con certeza si las covariables meteorológicas son de la misma hora; si no se puede, mantener el condicional actual y quitar los marcadores. **Bloquea: Sí.**
- **[A-03] Afirmación sin cifra: 50 µg/m³.** `cap3` 3.2: «En ninguna de las dos estaciones se superó ese valor en promedio diario [CIFRA PENDIENTE…]». Además la norma se evalúa con el percentil 98 anual (lo dice la frase anterior), no con el máximo. Corrección: calcular el percentil 98 anual de los promedios diarios por estación y año, y escribir «el percentil 98 anual fue X en Belisario y Y en Centro, inferior a 50 µg/m³». **Bloquea: Sí.**
- **[A-04] Altitud sin fuente y afirmaciones sanitarias sin cita.** `cap1` 1.1: «a 2.850 m de altitud [CIFRA PENDIENTE]»; «configuración geográfica que puede favorecer el estancamiento del aire» y «quemas y pirotecnia» sin cita; 1.2: «afecta con mayor intensidad a niños, adultos mayores…» sin cita. Corrección: citar fuente de la altitud o retirar la cifra; apoyar lo sanitario en WHO (2021). **Bloquea: Sí (la cifra); no (el resto).**
- **[A-05] Lenguaje de proceso interno en el texto académico.** `cap4` 4.2: «(hallazgo M-03)», «Estas cifras provienen del recálculo del validador metodológico posterior a 2025»; `cap5` conclusión 2: «Una prueba independiente posterior a 2025 no halló fugas»; `cap3` 3.5: «Una auditoría independiente previa a 2025 constató…»; `cap1` 1.2 y `cap2` 2.2: «la biblioteca MAPIE que contemplaba la versión anterior»; `cap4` 4.1 y `cap5`: «archivos de auditoría»; `cap2` apéndice: «DEC-4». Corrección: redactar como análisis propio («un recálculo propio a partir de las probabilidades diarias…») y eliminar toda alusión a versiones, IDs de hallazgos y agentes. **Bloquea: Sí (al ensamblar).**
- **[A-06] El hallazgo central del F1 climatológico no tiene artefacto reproducible; la cadena de hashes del cuaderno omite H-03.** `cap4` 4.2: «no figuran en un CSV agregado» (F1 climatológico 0,555 y 0,556; 0,459 y 0,457). `cap3` 3.1: «Quien repita la evaluación puede verificar…», pero el cuaderno vivo ya no pasa la comprobación 29.1 (H-03 del informe 02) y su hash final (`596b6445…`) no está en el texto. Corrección: generar el CSV agregado desde el cuaderno (o declarar el cálculo en un anexo con la fórmula) y documentar la cadena sellado → ejecutado → final con la indicación de usar la copia `post_evaluacion`. **Bloquea: Sí (para citar el F1).**
- **[A-07] Tablas y figuras sin cita en el texto, o citadas después de aparecer.** Nunca citadas: Tabla 2.2, Tabla 3.5, Tabla 3.11; Figuras 3.1, 3.2, 3.3, 3.4, 3.5, 3.7, 3.9, 3.10, 3.11, 3.12. Citadas solo en el cap. 4 (después de aparecer en el cap. 3): Figuras 3.6, 3.8 (aparece en 3.5, se cita en 4.1) y 3.13 (se cita en 4.2). Corrección: añadir «(Figura 3.x)» / «(Tabla 3.x)» en el párrafo previo a cada una. Numeración sin saltos ni duplicados (Tablas 2.1–2.2, 3.1–3.20, 4.1–4.16; Figuras 3.1–3.13, 4.1–4.5) y todas las referencias cruzadas apuntan a elementos existentes. **Bloquea: No.**
- **[A-08] Rutas del repositorio, hashes y bitácora dentro del cuerpo.** ~60 notas «Elaboración propia a partir de `reports/auditoria/….csv`» y rótulos «Archivo: `reports/figures/g…png`» (cap. 3 y 4); Tabla 3.2 con ocho SHA-256 completos; 3.6 «Ejecución de la evaluación única» con horas de bitácora (19:01:42), números de celda y hashes parciales. Corrección: sustituir por «Elaboración propia a partir de la base consolidada» o «del cuaderno, sección N», y mover hashes, bitácora y lista de archivos a un anexo de reproducibilidad. **Bloquea: No.**
- **[A-09] Citas y lista de referencias (APA 7).** (a) `cap1` 1.1 define «OMS» pero las citas dicen «(World Health Organization [WHO], 2021)», y el desarrollo «[WHO]» se repite en 1.2, 2.2 y 4.2; APA lo define una sola vez. Corrección: primera cita «(World Health Organization [WHO], 2021)» en 1.1 (donde hoy no hay cita), después «(WHO, 2021)», y una frase que aclare que OMS es la denominación en español. (b) Acuerdo 097-A: la cita «(Ministerio del Ambiente del Ecuador, 2015, Anexo 4 del Libro VI del TULSMA)» arrastra texto ajeno; dejar «(Ministerio del Ambiente del Ecuador, 2015)». La entrada conserva `[POR VERIFICAR: vigencia… y rango de páginas]` aunque `referencias_verificadas.md` ya confirma «pp. 6–7 y 52–59»; incorporar las páginas y la URL del texto (ecolex/faolex) y declarar la vigencia como no verificada. (c) Taquet et al. (2022) se cita solo para decir que no se usó MAPIE; eliminar la frase y la entrada, o usarla de verdad. (d) Entradas con marcador: Casallas (año), Chintalapudi (3 nombres), Galárraga (título), Gibbs (páginas/editores), Ke (páginas): resolver con `referencias_verificadas.md` o quitar el marcador. (e) La lista está dentro de `cap2`; en el documento final va después del cap. 5. **Bloquea: Sí (marcadores).**
- **[A-10] Contradicción en el cuarto vacío.** `cap2` 2.1: «Los trabajos locales revisados operan con modelos explicativos o contrafactuales», pero Mora González (2023) y Galárraga Salinas (2026) son modelos predictivos (este último «predicción horaria»). Corrección: «Entre los trabajos locales revisados, unos son explicativos o contrafactuales (Zalakeviciute et al., 2021; Chau et al., 2022; Rybarczyk et al., 2025a, 2025b) y otros son predictivos sin horizonte operativo declarado (Mora González, 2023; Galárraga Salinas, 2026)».
- **[A-11] «Episodios críticos, poco frecuentes» frente a un nivel superado en 44–47 % de los días.** `cap2` 2.1 tercer vacío: «acierto durante los episodios críticos, que son poco frecuentes»; `cap1` 1.2 «episodio crítico». El nivel principal (15 µg/m³) se supera casi la mitad de los días (Tabla 3.6); lo raro es el de 25 µg/m³, que se evalúa solo de forma descriptiva. Corrección: definir «episodio» operativamente y distinguir «día sobre 15 µg/m³ (frecuente)» de «día sobre 25 µg/m³ (raro)»; ajustar el argumento del tercer vacío.
- **[A-12] «Cambio de régimen de 2025» sobreafirmado; causalidad no contrastada.** `cap4` 4.2 título «Validación frente a prueba y cambio de régimen de 2025»; `cap3` 3.6; `cap4`: «parte del descenso se debe al régimen de 2025». Con la Tabla 4.15, 2021 tuvo frecuencias parecidas (28,0 % y 30,0 %), de modo que 2025 es variación interanual, no un cambio demostrado. Corrección: «año con menor frecuencia de días sobre 15 µg/m³» y «el descenso puede deberse en parte a la menor frecuencia de eventos».
- **[A-13] Conclusiones más fuertes que los resultados.** (i) `cap5` concl. 8: «la información útil proviene sobre todo del calendario, de la memoria reciente… y de la radiación solar de la víspera»; 4.2 admite que no hubo ablación → «según la importancia por permutación, que no equivale a una ablación». (ii) `cap5` concl. 8 «está medido y es estable» y `cap4` 4.2 «la medición es estable entre años»: son 4 años con rango 0,631–0,836 en validación → «similar». (iii) `cap4` 4.2: «un modelo evaluado en escenario diagnóstico sobrestima de forma sistemática» → «en este estudio, el escenario diagnóstico sobrestimó». (iv) `cap3` 3.5: «sin posibilidad de cambiar las conclusiones sobre X ni Z» → «sin que se espere cambiar…, aunque no se cuantificó». (v) `cap2` 2.1 Valencia: «condiciona cualquier ejercicio de modelización determinista en Quito» → «condiciona su ejercicio de modelización». (vi) `cap2` cierre de 2.1: «una base sólida sobre los mecanismos que gobiernan la contaminación local» → «aporta evidencia sobre asociaciones entre PM2.5 y meteorología».
- **[A-14] Vacío «específico de Quito» aún absoluto.** `cap1` 1.2 y `cap2` 2.1: «el vacío es específico de Quito y del diseño pareado…, no de los Andes en general», apoyado en resúmenes no leídos (marcadores `[POR VERIFICAR]` de Franceschi y Casallas) y sin considerar el hallazgo de Cuenca (Buestán Andrade et al., 2025, en `referencias_verificadas.md` §D.5). Corrección: «en los resúmenes consultados de los estudios de Bogotá y del Valle de Aburrá no se describe…». Cerrar el marcador de horizonte leyendo los textos o dejando la restricción «según el resumen».
- **[A-15] Capítulo 5: falta el objetivo general, desequilibrio y una recomendación contradictoria.** No hay conclusión sobre el objetivo general (1.4); el capítulo (≈40 líneas) repite cifras del cap. 4 en párrafos de 8–10 líneas; la recomendación para la autoridad «Comunicar la probabilidad y el intervalo» choca con la sobrestimación de las probabilidades (Tabla 4.13) y la amplitud de ±24 µg/m³. Corrección: añadir «Objetivo general: cumplido parcialmente/…», reducir cada conclusión a 3–4 líneas con indicador y veredicto, y condicionar la recomendación («tras recalibrar»).
- **[A-16] Tiempos verbales y plazos.** `cap1`: 1.1 «se propone desarrollar»; 1.2 «El proyecto producirá», «se contempla un período de ejecución de doce semanas», «se prevé usar Streamlit»; 1.3 mezcla «desarrolla y evalúa», «Se evaluó», «No se utilizan», «Se descartaron»; 1.6 «La evaluación… se ejecutó» tras objetivos con plazos en semanas que `cap5` declara «no se evalúa». Corrección: documento de trabajo ejecutado → presente/pretérito consistente; presentar las semanas como «plan» o retirarlas; en 1.3 usar «Se evalúa la generación de intervalos… (nivel de 15 µg/m³ y, de forma complementaria, 25 µg/m³)» en lugar de «nivel guía diario».
- **[A-17] Párrafos casi duplicados y método dentro de la hipótesis.** El esquema de validación cronológica aparece en 1.3, 2.2 y 3.4; las cuatro líneas base en 2.2, 2.3 y 3.4; los márgenes X y Z en 1.5 (párrafo de 9 líneas), 2.2 y 3.4; la decisión del nivel de 25 en 1.6, 2.2 y 3.5; el estado del prototipo en 1.2, 1.3, 3.1, 3.6, 4.2 y 5; «En la literatura revisada no se halló…» en 1.2 (×2), 2.1 y 4.2; y `cap4` 4.2 abre «Lectura del tamaño del efecto» con un «En síntesis» que repite los tres párrafos siguientes. Corrección: dejar la definición en un solo lugar (2.2) y remitir desde los demás; mover el segundo párrafo de 1.5 a 3.4.
- **[A-18] Redacción: pasajes concretos.**
  - `cap3` 3.3: «En las variables meteorológicas bastan un límite físico o un salto imposible… para no invalidar subidas reales sostenidas» es contradictoria. Propuesta: «En las variables meteorológicas se invalida un valor si incumple el límite físico o presenta un salto imposible (pico aislado); esta regla evita invalidar subidas reales sostenidas».
  - `cap3` 3.3: «las que la excedieran se excluirían y reportarían». Propuesta: «las que la exceden se excluyen y se reportan».
  - `cap2` 2.1 Galárraga: «Con un algoritmo de uso extendido, el desempeño informado es moderado, lo que sugiere que el rendimiento alcanzable… es limitado». Inferencia desde un solo estudio. Propuesta: «El desempeño informado es moderado; el estudio no permite determinar si se debe al algoritmo, a la formulación o a las variables».
  - `cap2` cierre de 2.1: «Producir esa evidencia, sea el resultado favorable o desfavorable, constituye la contribución central de este trabajo». Cierre grandilocuente. Propuesta: «Este trabajo aporta una medición de esa magnitud para dos estaciones de Quito».
  - `cap5` concl. 8: «La climatología es la vara exigente»; `cap4` «Los intervalos calibran». Propuesta: «La climatología es la referencia más exigente»; «Los intervalos alcanzan una cobertura cercana al nivel nominal».
  - `cap2` 2.1: «Huachac, en Junín» → «Huachac (Junín, Perú)». `cap1` 1.2: «Esa probabilidad permitirá graduar la alerta…» en futuro, cuando los resultados muestran sobrestimación.
- **[A-19] Siglas y términos usados antes de definirse.** RMSE (1.6, definida en 2.2); F1 (1.6, definida en 2.2); WRF-Chem (1.3); LSTM (2.1); ERA5 (2.1); HGB (Tabla 3.12 antes de su nota); ACI aparece primero en el glosario; «gradient boosting» sin traducción. Corrección: definir en el primer uso.
- **[A-20] Estructura y formato.** (a) Cap. 5: `###` directamente bajo `#`, sin numeración, no listado en el bosquejo (proponer 5.1 Conclusiones y 5.2 Recomendaciones y ajustarlo en el bosquejo). (b) Plantilla «1.4 Objetivos: general y específicos» frente a 1.4 General, 1.5 Hipótesis, 1.6 Específicos: confirmar con el tutor (decisión del autor). (c) Los números de tablas y figuras están escritos a mano; usar rótulos automáticos de Word. (d) Formato APA 7: título de tabla en dos líneas (número en negrita, título en cursiva) y notas «Nota.»; Tablas 4.11 y 3.18 (12 columnas) no caben en página vertical.
- **[A-21] Contenido fuera de lugar.** Resultados en el cap. 3: Tablas 3.12–3.13 (3.4) y 3.15–3.18 (3.5), con oraciones interpretativas («como corresponde a un modelo que usa información no disponible»); en el cap. 2: Tabla 2.1 y «En la validación, el MAE puntual del modelo fue menor…» (2.2). Método en el cap. 4: procedimiento de permutación (4.1) y Tabla 4.5 (RMSE de validación separada del MAE de la Tabla 3.15). Corrección: mantener en 3.4 solo lo que fija X y Z, trasladar 3.15–3.18 a un apartado «Resultados de validación» del cap. 4 (o rotular 3.5 como resultados de validación), y unir MAE y RMSE de validación en una sola tabla. Decisión del autor.

### SUGERENCIA

- **[S-01] Citas de apoyo que faltan:** «un marco de uso habitual en la verificación de pronósticos» (2.1, la climatología); «Funciona bien con datos tabulares…» (2.2, gradient boosting). Citar o atenuar; no se debe inventar fuente.
- **[S-02] Limitaciones (4.2):** 18 ítems, varios duplican 1.3 y la sección «Condiciones de lectura» de 3.6. Agrupar por categoría (datos, diseño, modelo, evaluación) y dejar en 1.3 una remisión.
- **[S-03] Voz impersonal:** `cap4` 4.2 «el equipo conocía el régimen del año de prueba» → «el régimen del año de prueba se conocía antes de congelar la configuración».
- **[S-04] Terminología:** «Random Forest» (2.1) frente a «bosques aleatorios» (2.1); «bootstrap» y «remuestreo»; «brecha» y «vacío» para conceptos distintos (el vacío de la literatura y la pérdida diagnóstico–operativo). Unificar y poner en cursiva los anglicismos en su primer uso.
- **[S-05] DEC-4 (ventana de cinco años):** Franceschi (2018), Baena Salazar (2019) y Valencia (2020) quedan fuera; decidir con el tutor y dejar una frase en 2.1 («antecedentes previos al período, incluidos por su relevancia regional»).
- **[S-06] Valencia et al. (2020):** «Se trata de un ejercicio de modelación evaluado contra observaciones pasadas» proviene del resumen (nota en `referencias_verificadas.md`); atenuar con «según el resumen».
- **[S-07] Cap. 3.2 y 3.6:** «2.850 m», «87.648»: el punto como separador de miles es coherente en todo el texto; mantener, pero verificar que la guía de estilo UIDE lo admite.
- **[S-08] Longitud de frases:** 1.2 (párrafo «Respecto del horizonte», 10 líneas) y 4.2 («Alerta frente a la climatología», 12 líneas) conviene partirlos en dos párrafos.

## Cruce de citas y referencias

| Cita en el texto | Entrada en la lista | Estado |
|---|---|---|
| Parra (2025) — 1.1, 1.2, 2.1 | Parra, R. (2025). *Atmosphere, 16*(5), 495, DOI | OK; cifras corregidas respecto de la 3ra versión |
| World Health Organization [WHO], 2021 — 1.2, 2.2, 4.2 | World Health Organization (2021), URL del editor, sin DOI | OK, pero mezcla OMS/WHO y sigla redefinida (A-09a); falta cita en 1.1 |
| Casallas et al., 2022; Franceschi et al., 2018 | Ambas presentes | OK; Casallas con marcador de año; horizonte de ambas «según resumen» |
| Baena Salazar et al., 2019; Pérez-Carrasquilla et al., 2023 | Ambas presentes con DOI | OK |
| Valencia et al. (2020) | Presente, DOI | OK (verificada) |
| Zalakeviciute et al. (2021); Chau et al. (2022) | Presentes con DOI | OK |
| Rybarczyk et al. (2025a), (2025b) | Presentes; orden a/b correcto (Dave < Zalakeviciute) | OK |
| Mora González (2023); Galárraga Salinas (2026) | Presentes con handle | OK; Galárraga con marcador de título; contenido sin texto completo (A-02) |
| Chaves et al. (2024); Olarte et al. (2025) | Presentes con DOI | OK |
| Chintalapudi et al. (2026) | Presente, DOI, 7 autores | OK; 3 marcadores de nombre |
| Gibbs y Candès (2021) — 2.2, 3.5, 4.2 | Presente, URL de actas | OK; páginas/editores no verificados |
| Ke et al., 2017; Brier (1950) | Presentes con DOI/URL | OK; páginas de Ke no confirmadas |
| Taquet et al., 2022 — 2.2, 3.5 | Presente (arXiv, DOI) | Citada solo para decir que no se usó (A-09c) |
| Ministerio del Ambiente del Ecuador, 2015 — 2.2, 3.2 | Presente; sin URL | OK; marcador de vigencia/páginas; vigencia «no verificada» |

Resultado: 20 entradas, 0 citas sin entrada, 0 entradas sin cita. Orden alfabético correcto. Hay una sola lista para todo el documento (en `cap2`, a trasladar al final). Ninguna fuente marcada NO VERIFICADO se cita como si lo estuviera; los datos no verificados conservan el marcador. DOI/URL: no se comprobó ninguno en esta validación; valen los registrados en `referencias_verificadas.md`.

## Marcadores abiertos

| Marcador (archivo, línea) | Clase |
|---|---|
| Anexo A `[POR COMPLETAR]` (cap1 l.40; remisión en cap2 2.1) | Bloquea (A-01) |
| Mora/Galárraga, covariables de la misma hora (cap1 l.60; cap2 l.25; cap4 l.347 ×3) | Bloquea (A-02) |
| `[CIFRA PENDIENTE]` 50 µg/m³ (cap3 l.139) | Bloquea (A-03) |
| `[CIFRA PENDIENTE]` altitud 2.850 m (cap1 l.48) | Bloquea (A-04); decisión del autor: citar o retirar |
| Horizonte de Franceschi y Casallas (cap1 l.64; cap2 l.31 ×2) | Decisión del autor: leer o mantener «según el resumen» |
| Parra, texto completo (cap2 l.43) | Decisión del autor: mantener «en el resumen consultado» |
| Celdas 140–144 de la copia sellada (cap3 l.474) | Bloquea menor: se resuelve con `sello_congelacion_pre_2025.json` |
| Origen de la Figura 3.1 (cap3 l.112) | Bloquea menor: confirmar archivo |
| Entradas: Casallas, Chintalapudi ×3, Galárraga, Gibbs, Ke, Acuerdo (cap2 l.146–162) | Resolver con `referencias_verificadas.md`; Gibbs y Ke: decisión de formato; Acuerdo: vigencia no verificada |
| DEC-4 ventana de cinco años (apéndice cap2) | Decisión con el tutor |
| Comentarios HTML iniciales (5 capítulos), 5 apéndices de trazabilidad, notas en cursiva del bosquejo y de la lista de referencias | Eliminar al ensamblar |

## Extensión y equilibrio

Líneas de texto aproximadas (sin apéndices): cap. 1 ≈ 120, cap. 2 ≈ 200 (≈ 40 de referencias), cap. 3 ≈ 490, cap. 4 ≈ 380, cap. 5 ≈ 40. El cap. 3 y el 4 pesan diez veces más que el 5; el cap. 5 repite cifras en lugar de sintetizar (A-15). Ver A-21 para contenido fuera de lugar.

## Comprobaciones superadas

- Plantilla UIDE completa y en orden; bosquejo = cuerpo; «CAPÍTULO» con tilde en todos; sin números duplicados.
- Horizontes: solo 24 y 48 h (D+1, 24–47 h; D+2, 48–71 h); «72 horas» no aparece.
- Pronósticos meteorológicos externos: solo se mencionan como descartados (1.3) o como trabajo futuro (5); herramientas declaradas coinciden con las usadas (MAPIE declarado como no usado).
- H-01 (F1 vs. alerta climatológica) en 4.2, concl. 5 y 8; H-02 (efecto modesto, HGB ≥ LightGBM) en 4.2 «Lectura del tamaño del efecto»; H-04 (a)–(i) cubiertas por las limitaciones 1, 2, 7, 8, 9, 13–17; M-03 y M-04 en 4.2 (limitaciones 3 y 4) y 1.3 (limitación 4).
- Prototipo (obj. 6) no aparece como hecho en ningún capítulo (1.3, 3.1, 3.6, 4.2, 5).
- Cada objetivo específico tiene indicador (1.6), resultado (4.2/cap. 3) y conclusión (5); hipótesis ↔ conclusión 7 coherentes.

## Acciones requeridas

| ID | Acción | Responsable (agente) | Bloquea avance |
|---|---|---|---|
| A-01 | Completar el Anexo A de búsqueda o retirar su remisión | redactor / revisor de literatura | Sí |
| A-02 | Leer Mora González y Galárraga y cerrar los 5 marcadores | autor | Sí |
| A-03 | Calcular el percentil 98 anual por estación y reescribir 3.2 | validador-cifras + redactor | Sí |
| A-04 | Citar o retirar la altitud; citar los enunciados sanitarios | redactor | Sí (altitud) |
| A-05 | Eliminar M-03, «validador», «versión anterior», DEC-4 y «archivos de auditoría» del texto | redactor | Sí |
| A-06 | Generar CSV/anexo del F1 climatológico y documentar la cadena de hashes | autor del cuaderno | Sí |
| A-07 | Citar en el texto las 12 tablas/figuras no citadas y las 3 citadas tarde | redactor | No |
| A-08 | Quitar rutas, hashes y bitácora del cuerpo; crear anexo de reproducibilidad | redactor | No |
| A-09 | Unificar OMS/WHO, depurar cita y entrada del Acuerdo, decidir sobre Taquet, cerrar marcadores de la lista | redactor | Sí (marcadores) |
| A-10 a A-14 | Aplicar las correcciones de redacción y de rigor indicadas | redactor | No (A-10 y A-13 recomendados antes de entregar) |
| A-15 | Añadir conclusión sobre el objetivo general; condensar cap. 5; ajustar recomendación 2 | redactor | No |
| A-16, A-17 | Unificar tiempos verbales; eliminar duplicados | redactor | No |
| A-18, A-19 | Reescrituras y siglas | redactor | No |
| A-20, A-21 | Decidir numeración de 1.4–1.6 y 5.1–5.2; decidir dónde van los resultados de validación | autor (con el tutor) | No |

---

# Revalidación (2026-11-13)

**Alcance:** relectura completa de `cap1`…`cap5`, `anexo_a_busqueda_bibliografica.md`, `anexo_b_reproducibilidad.md`, `referencias_bibliograficas.md`, `resumen_cambios_4ta_version.md` y `pendientes_autor.md` (este último, lista de trabajo; no se evalúa como texto). Se verificó además que existen `reports/auditoria/f1_alerta_climatologica_15ugm3_derivado.csv` y `pm25_promedio_diario_maximo_y_percentil98_derivado.csv`; su contenido numérico corresponde a `validador-cifras`. Se excluyen los apéndices «Trazabilidad de cifras» y los comentarios HTML.

**Veredicto final: APROBADO CON OBSERVACIONES.** Las 6 observaciones del tutor quedan ATENDIDAS, no hay CRÍTICOS, el cuerpo no contiene marcadores `[POR VERIFICAR]`/`[CIFRA PENDIENTE]`, códigos de hallazgo, rutas ni hashes (salvo en anexos y comentarios HTML), y las 21 entradas de la lista están citadas. Quedan correcciones menores de redacción y tareas del autor (lectura de textos completos) que no bloquean el contenido pero sí la entrega final.

## 1. Estado de A-01 a A-21

| ID | Estado | Evidencia / pendiente |
|---|---|---|
| A-01 | Cerrado | `anexo_a_busqueda_bibliografica.md` existe (consultas, estudios incorporados, pistas descartadas, límites). Declara que no conserva cadenas literales ni conteos (`pendientes_autor` 14). Menor: la Tabla A.1 no se cita en el texto del anexo. |
| A-02 | Cerrado en el texto | 1.2 y 2.1: «Los resúmenes consultados… no precisan si las covariables… corresponden a la misma hora»; 4.2 Galárraga: «en el resumen consultado no se precisan…». Verificación del texto completo queda en `pendientes_autor` 1–2. |
| A-03 | Cerrado | 3.2: «el máximo… fue 34,1 µg/m³ en Belisario… y 43,1 µg/m³ en Centro… el percentil 98 anual más alto fue 27,7 y 27,9». Cifras por validar con el CSV derivado. |
| A-04 | Cerrado | 1.1: «Quito es una ciudad andina de altura» sin cifra; las frases sanitarias y de valle interandino se retiraron; 1.1 cita ahora (WHO, 2021). |
| A-05 | Parcial | Cuerpo limpio de M-03, «validador», «versión anterior», DEC-4 y «archivos de auditoría». Residuo: cap3 3.4 «el algoritmo con el que se construyó la primera versión del cuaderno» (ver N-02). |
| A-06 | Parcial | Existen los CSV derivados y 4.2 ya no dice «no figuran en un CSV agregado»; Anexo B.4 documenta la cadena de versiones y la instrucción de no re-ejecutar. Falta la huella del cuaderno final (`pendientes_autor` 17). |
| A-07 | Cerrado | Toda tabla y figura se cita antes de aparecer (ver §4). |
| A-08 | Cerrado en el cuerpo | Notas «Elaboración propia con los resultados de…»; rutas, SHA-256 y bitácora pasaron al Anexo B. Residuo: las rutas de figuras siguen en comentarios HTML (cap3 ×6, cap4 ×11), que deben eliminarse al ensamblar. |
| A-09 | Parcial | Entradas sin marcadores; Acuerdo con páginas y URL; Taquet retirada; cita del Acuerdo limpia. Residuo: «(World Health Organization [WHO], 2021)» se define dos veces (1.1 y 1.2). Ver N-01. |
| A-10 | Cerrado | 2.1 cuarto vacío: «unos son explicativos o contrafactuales (…) y otros son predictivos sin horizonte operativo declarado en los resúmenes consultados (Mora González, 2023; Galárraga Salinas, 2026)». |
| A-11 | Cerrado | 1.2 define «día con excedencia»; 2.1 tercer vacío: «El nivel de 15 µg/m³ se supera con frecuencia… el de 25 µg/m³ se supera en pocos días». Glosario incluye «Día con excedencia». |
| A-12 | Cerrado | 4.2 «Validación frente a prueba y frecuencia de excedencia de 2025»; «Esta diferencia… no se atribuye a una causa»; F1: «puede deberse en parte a la menor frecuencia de eventos». Reconoce que Centro 2025 fue cercana a 2021. |
| A-13 | Cerrado | 5.1: «Según la importancia por permutación, que no equivale a una ablación»; «similar al de la validación»; 4.2: «En este estudio, el escenario diagnóstico sobrestimó»; 3.5: «no se espera que esto modifique… aunque no se cuantificó»; 2.1: «su ejercicio de modelización», «aporta evidencia sobre asociaciones». |
| A-14 | Cerrado | 1.2 y 2.1: «según los resúmenes consultados»; Cuenca (Buestán Andrade et al., 2025) incorporada con horizonte «no precisado». |
| A-15 | Cerrado | 5.1 punto 8 «Objetivo general: cumplido parcialmente»; conclusiones de 3–5 líneas; recomendación 2: «solo después de recalibrarlos». |
| A-16 | Parcial | 1.3 corregido («Se evalúa… nivel de 15 µg/m³ y, de forma complementaria, 25 µg/m³»). Residuo menor en 1.2 (último párrafo): «el plan de trabajo contempló doce semanas» junto a «Se aplican técnicas… se mitigan» (pasado y presente en el mismo párrafo). |
| A-17 | Cerrado | El esquema de validación, las líneas base y los márgenes se definen una vez (2.2/3.4) y se remite desde 1.3, 1.5 y 2.2; se eliminó el «En síntesis»; el método salió de 1.5. |
| A-18 | Cerrado | Reescrituras aplicadas (3.3 «se invalida un valor si incumple el límite físico…», «Este trabajo aporta una medición…», «referencia más exigente», «Huachac (Junín, Perú)», «sirve para graduar la alerta»). |
| A-19 | Cerrado | RMSE, F1, BSS, ACI, WRF-Chem, LSTM, HGB se definen en su primer uso; «gradient boosting» se glosa en 1.1. |
| A-20 | Cerrado | Bosquejo con 5.1/5.2; cuerpo igual; rótulos de tabla en dos líneas (número en negrita, título en cursiva). La numeración 1.4–1.6 y el formato Word quedan como decisiones del autor (`pendientes_autor` 20–22). |
| A-21 | Cerrado | Resultados de validación movidos al cap. 4 (Tablas 4.2–4.7); el procedimiento de permutación está en 3.5; MAE y RMSE de validación unidos en la Tabla 4.4. La Tabla 3.11 (márgenes) permanece en el cap. 3 y el resumen lo declara. |

## 2. Estado de S-01 a S-08

| ID | Estado | Evidencia |
|---|---|---|
| S-01 | Cerrado | Se retiró «marco de uso habitual»; 2.2: «Se aplica a datos tabulares…». |
| S-02 | Cerrado | Limitaciones agrupadas en Datos, Diseño, Modelo y Evaluación (15 ítems); 1.3 resume tres y remite a 4.2. |
| S-03 | Cerrado | «el equipo» ya no aparece. |
| S-04 | Cerrado | «bosques aleatorios (*Random Forest*)», «Remuestreo por bloques (*bootstrap*)» en el glosario; «diferencia» en lugar de «brecha» para la pérdida. |
| S-05 | Cerrado | 2.1 declara los tres estudios anteriores a 2021 «incluidos por su relevancia regional»; el resumen §4.2 pide confirmación. |
| S-06 | Cerrado | «Según el resumen consultado» en Valencia. |
| S-07 | Abierto (decisión del autor) | `pendientes_autor` 21. |
| S-08 | Cerrado | Los párrafos largos de 1.2 y 4.2 se partieron. |

## 3. Observaciones del tutor contra su texto literal

| # | Texto del tutor (síntesis literal) | Estado | Evidencia |
|---|---|---|---|
| 1 | «añadir como línea base una climatología… la hipótesis exija también una mejora frente a la climatología, con un margen fijado de la misma forma que el 15 %» | ATENDIDA | 1.5 (b) «MAE no mayor que el de la climatología»; Z fijado con la misma regla (3.4, Tabla 3.11); 1.5 y 3.4 justifican Z = 0 %; resumen «Nota sobre Z = 0 %». El tutor permitía resolverlo de otra forma si se justificaba. |
| 2 | «indicar cómo se evaluará este nivel… y si se usarán también los años de validación» | ATENDIDA | 1.6 obj. 5 (indicador para 25 µg/m³); 3.5 «Decisión sobre el nivel de 25 µg/m³»; 4.2 «Nivel de 25 µg/m³». |
| 3 | «añadir a la lista las entradas de cuatro fuentes… frase repetida sobre el inventario» | ATENDIDA | `referencias_bibliograficas.md`: Valencia, WHO, Gibbs y Candès, Ministerio del Ambiente; 2.1 menciona el inventario una vez («los datos de emisión necesitan revisión»). |
| 4 | «matizar las afirmaciones… indicando que no se encontraron en los estudios revisados» | ATENDIDA | 1.2: «En los estudios revisados sobre Quito no se encontró…»; 2.1: «La revisión no es sistemática»; Anexo A; Cuenca y Colombia reconocidas. |
| 5 | «actualizar el bosquejo para que coincida con el documento» | ATENDIDA | Bosquejo 1.1–1.6, 2.1–2.3, 3.1–3.6, 4.1–4.2, 5.1–5.2, referencias, Anexos A y B = encabezados del cuerpo; «CAPÍTULO» con tilde. |
| 6 | «completar la oración… porque le falta el verbo» | ATENDIDA | 1.3: «Se evalúa la generación de intervalos de incertidumbre y de probabilidades de excedencia del nivel de 15 µg/m³…». |

## 4. Limpieza del cuerpo, numeración y referencias cruzadas

- **Marcadores, códigos, hashes, rutas:** el cuerpo de los cinco capítulos no contiene `[POR VERIFICAR]`, `[CIFRA PENDIENTE]`, `[POR COMPLETAR]`, M-xx/H-xx, «validador», DEC-4 ni rutas; los SHA-256 y rutas solo están en el Anexo B y en apéndices. Pendiente de ensamblado (no del texto): comentarios HTML de cabecera (5), comentarios de figura (cap3 ×6, cap4 ×11), nota en cursiva del bosquejo (línea 5) y los cinco apéndices de trazabilidad.
- **Numeración:** cap. 2: Tabla 2.1. Cap. 3: Tablas 3.1–3.14 y Figuras 3.1–3.6, consecutivas y en orden de aparición. Cap. 4: Tablas 4.1–4.21 y Figuras 4.1–4.12, consecutivas y en orden. Anexos: Tablas A.1–A.2 y B.1. Sin saltos ni duplicados.
- **Cita previa a la aparición:** todas las tablas y figuras de los capítulos 2 a 4 se citan en el párrafo anterior (excepciones: Tabla A.1 sin cita textual; Tabla A.2 citada solo dentro de la Tabla A.1).
- **Referencias cruzadas:** 1.2→Tabla 3.5; 3.2→Tabla 4.20; 3.4→Tablas 4.2 y 4.3; 3.5→Tablas 4.6 y 4.7; 3.6→Tablas 3.13 y 3.14; Anexo B→Tabla 3.13; 4.x→Tablas 3.7, 3.12, 3.13, 3.14 y Figura 3.6; 5.1→Tablas 3.3, 3.4 y 3.9. Todas existen y apuntan al elemento correcto.
- **Horizontes y pronósticos externos:** sin «72 horas»; los pronósticos externos solo figuran como descartados o trabajo futuro.

## 5. Citas ↔ referencias

21 entradas (no 20: en la validación anterior conté 20 por error). Todas citadas en el texto: Baena Salazar, Brier, Buestán Andrade, Casallas, Chau, Chaves, Chintalapudi, Franceschi, Galárraga, Gibbs y Candès, Ke, Ministerio del Ambiente, Mora González, Olarte, Parra, Pérez-Carrasquilla, Rybarczyk 2025a y 2025b, Valencia, WHO, Zalakeviciute. Ninguna cita sin entrada; Taquet retirada de lista y texto. Orden alfabético correcto (Rybarczyk a/b por segundo autor: Dave < Zalakeviciute). Una sola lista, en archivo propio. Entradas sin datos no verificados (omitidas las páginas de Ke y Gibbs). DOI/URL: no comprobados en esta validación; valen los de `referencias_verificadas.md`; vigencia del Acuerdo 097-A «no verificada» y declarada en 2.2.

## 6. Problemas nuevos o residuales

- **[N-01] ADVERTENCIA. Sigla [WHO] definida dos veces.** `cap1` 1.2: «(World Health Organization [WHO], 2021)» repite la definición ya hecha en 1.1. Corrección: en 1.2 escribir «(WHO, 2021)».
- **[N-02] ADVERTENCIA. Lenguaje de versiones en el cuerpo.** `cap3` 3.4, «Márgenes X y Z»: «el algoritmo con el que se construyó la primera versión del cuaderno». Corrección: «el algoritmo con el que se desarrolló el diseño inicial de la validación» o simplemente eliminar la cláusula («X se fijó con HistGradientBoostingRegressor (HGB) y se verificó con LightGBM…»).
- **[N-03] ADVERTENCIA. El resumen de cambios da una cifra falsa.** `resumen_cambios_4ta_version.md` §3, «Lista de referencias»: «Pasa de 10 a 20 entradas». La lista tiene 21 y la 3ra versión tenía 10 (el cambio real es +11, con Taquet añadida y retirada). Corrección: «Pasa de 10 a 21 entradas; se añadieron Valencia, WHO, Gibbs y Candès, el Acuerdo 097-A y estudios de otras ciudades, entre ellos Buestán Andrade et al. (2025)», y suprimir la mención a Taquet o decir «no se incluyó la referencia de MAPIE».
- **[N-04] ADVERTENCIA. «Menores que 0,08» contradicho por la propia tabla.** `cap4` 4.2, «Comparación de métodos»: «Frente al contraste HGB las diferencias son menores que 0,08 µg/m³». En la Tabla 4.4, D+2 2022: 7,22 (HGB) frente a 7,14 (LightGBM) = 0,08. Corrección: «las diferencias no superan 0,08 µg/m³».
- **[N-05] ADVERTENCIA. Afirmación cuantitativa sin respaldo.** `cap4` 4.2, limitación 10: «Ese ruido es… mayor que la diferencia entre HGB y LightGBM en 2025, que por eso no debe interpretarse»; `cap3` 3.5: «Se observó además que el MAE de LightGBM varía al reordenar las columnas…» (`pendientes_autor` 18 admite que no hay archivo). Corrección: «Ese ruido es del mismo orden que la diferencia entre configuraciones (0,015 µg/m³); por eso las diferencias entre HGB y LightGBM no deben interpretarse», o aportar la prueba de reordenamiento.
- **[N-06] SUGERENCIA. Incoherencia sutil en 2.1.** `cap2` «Formulación diagnóstica y operativa», segundo párrafo: «Esto no constituiría un defecto de los trabajos citados. Varios persiguen objetivos explicativos o contrafactuales…» — los trabajos citados justo antes (Mora González, Galárraga) son predictivos. Corrección: «Esto no constituiría un defecto de los trabajos citados: sus formulaciones pueden ser adecuadas para objetivos explicativos. El problema aparece cuando…».
- **[N-07] SUGERENCIA. Antecedente ambiguo.** `cap2` cierre de 2.1: «Este trabajo aporta una medición de esa magnitud para dos estaciones de Quito». «Esa magnitud» no tiene antecedente claro (la frase previa trata de si la base sostiene un pronóstico utilizable). Corrección: «Este trabajo mide, para dos estaciones de Quito, si esa base sostiene un pronóstico utilizable y cuánto desempeño se pierde al operar sin la meteorología de la hora pronosticada».
- **[N-08] SUGERENCIA. Redondeo inconsistente.** `cap4` Tabla 4.21: cobertura del ACI «92,4» y «92,5» mientras la Tabla 4.15 y el texto dan 92,45 y 92,55 (el redondeo convencional de 92,45 es 92,5). Corrección: imprimir 92,45 y 92,55 en la Tabla 4.21 y eliminar la aclaración de la nota.
- **[N-09] SUGERENCIA. Tiempos mezclados.** `cap1` 1.2, último párrafo: «el plan de trabajo contempló doce semanas… Se aplican técnicas… se mitigan». Corrección: «se aplicaron técnicas de validación cronológica… los riesgos se mitigaron…».
- **[N-10] SUGERENCIA. «Siempre» normativo.** `cap5` 5.2 Metodológicas 1 («Reportar siempre la climatología») y `cap4` Discusión Chaves («reportar siempre una referencia exigente»). Con dos estaciones y un año, conviene «Reportar la climatología como referencia, además de la persistencia».
- **[N-11] SUGERENCIA. Compromiso del resumen para el tutor.** `resumen_cambios_4ta_version.md` §4.3: «Los autores completarán la lectura de los textos completos… antes de la entrega final». Es un compromiso futuro, no un hecho del documento; confirmar que los autores lo asumen o reformular («pendiente de lectura de textos completos: …»).

## 7. Fidelidad del resumen de cambios

Las seis filas de §1 coinciden con el cuerpo (1.3, 1.5, 2.2, 3.4, 3.6, 4.2; Anexo A; 5.1/5.2; la oración de 1.3 se cita textualmente). La descripción de la 3ra versión es correcta: el bosquejo de la 3ra ubicaba el dataset como 2.4, y la 3ra contenía «hoy se desconoce» y «separación estricta». Estados de objetivos (§2), cifras retiradas y valores 34,1/43,1/27,7/27,9 coinciden con el cuerpo. Reservas: N-03 (21 entradas, no 20); la promesa de §4.3 (N-11); y que §3 afirme «Se unificaron los tiempos verbales» cuando queda el residuo N-09. No promete ninguna funcionalidad del prototipo.

## 8. Acciones restantes

| ID | Acción | Responsable (agente) | Bloquea avance |
|---|---|---|---|
| N-01, N-02, N-04 | Correcciones de una línea en cap1 1.2, cap3 3.4 y cap4 4.2 | redactor | No |
| N-03 | Corregir «10 a 20» por «10 a 21» y la mención de Taquet en el resumen | redactor | Sí, antes de enviar el resumen al tutor |
| N-05 | Reformular la limitación 10 o aportar la prueba de reordenamiento | autor del cuaderno / redactor | No |
| N-06 a N-10 | Reescrituras sugeridas | redactor | No |
| N-11 | Confirmar o reformular el compromiso del resumen §4.3 | autor | No |
| A-05, A-06 (residuos) | Registrar la huella del cuaderno final (Anexo B.4) y cerrar N-02 | autor del cuaderno | No |
| `pendientes_autor` 1–19 | Lectura de textos completos, páginas/editores, vigencia del Acuerdo, huellas | autores | Sí, antes de la entrega final (no del contenido actual) |
| Ensamblado | Retirar comentarios HTML, apéndices de trazabilidad y nota del bosquejo; aplicar rótulos automáticos de Word | autor | Sí, antes de la entrega final |
