# Plan de acción para la adquisición, consolidación y análisis de datos de calidad del aire

## 1. Propósito

Corregir y fortalecer el notebook `Project_CalidadAire..ipynb` en las etapas de adquisición, extracción, consolidación, validación y presentación de conclusiones.

El resultado será una base horaria reproducible para las estaciones **Belisario** y **Centro**, correspondiente al periodo **2021–2025**, preparada para utilizar:

- Los años 2021–2024 como conjunto de entrenamiento en una fase posterior.
- El año 2025 como conjunto de prueba fuera de muestra.

Este plan no incluye todavía el entrenamiento de modelos de pronóstico.

## 2. Decisiones de alcance

| Elemento | Decisión |
|---|---|
| Estaciones | Belisario y Centro |
| Periodo | 1 de enero de 2021 a 31 de diciembre de 2025 |
| Frecuencia | Horaria |
| Unidad de análisis | Una estación durante una hora |
| Entrenamiento futuro | 2021–2024 |
| Prueba futura | 2025 |
| Pronósticos meteorológicos futuros | No disponibles |
| Modelado | Fuera del alcance de esta corrección |
| IUV y PM10 | Excluir de la base analítica por falta de cobertura en las estaciones seleccionadas |

## 3. Problemas que deben corregirse

1. La unidad de análisis no está definida expresamente.
2. La unión utiliza marcas de tiempo exactas, aunque los archivos presentan diferencias de segundos y milisegundos.
3. La base actual tiene 21.816 filas para dos estaciones durante 2025, cuando la cuadrícula horaria completa debe contener 17.520.
4. Los faltantes están sobreestimados porque las variables de una misma hora quedan distribuidas en filas distintas.
5. Las conclusiones mencionan 243.312 registros, cifra que no coincide con la salida actual.
6. IUV y PM10 se presentan como posibles errores de consolidación, aunque sus archivos no contienen datos para Centro y Belisario.
7. No se presenta una auditoría de cobertura por estación, variable y año.
8. Una celda aplica incorrectamente el filtro de 2025 por la precedencia entre los operadores `|` y `&`.
9. Los nombres de varias estaciones tienen diferencias de espacios, tildes y codificación.
10. La extracción puede dejar copias duplicadas de los archivos Excel.
11. Las rutas y carpetas no reflejan correctamente que los archivos contienen varios años.
12. Las conclusiones están escritas manualmente y pueden conservar resultados de ejecuciones anteriores.

## 4. Resultado esperado

La ejecución completa deberá producir:

- Una tabla horaria con clave única `ESTACION–HORA`.
- Una cuadrícula completa de 87.648 filas para las dos estaciones entre 2021 y 2025.
- Una auditoría de cobertura por variable, estación y año.
- Evidencia de la cobertura histórica de las fuentes antes de aplicar filtros.
- Reglas QA/QC trazables.
- Una columna de partición temporal con 2021–2024 como entrenamiento y 2025 como prueba.
- Conclusiones generadas a partir de las tablas ejecutadas.
- Un archivo consolidado listo para la fase posterior de modelado.

## 5. Fases de implementación

### Fase 1. Documentar el alcance y configurar el notebook

#### Acciones

- Añadir una sección inicial que explique el objetivo, las estaciones, el periodo y la unidad de análisis.
- Definir los parámetros en una sola celda:

```python
ESTACIONES_OBJETIVO = ["BELISARIO", "CENTRO"]
FECHA_INICIO = "2021-01-01 00:00:00"
FECHA_FIN = "2025-12-31 23:00:00"
ANIO_PRUEBA = 2025
FRECUENCIA = "h"
```

- Concentrar los imports y rutas en una sección de configuración.
- Eliminar `pip install os`, dado que `os` pertenece a la biblioteca estándar de Python.
- Retirar las instalaciones del flujo normal del notebook y documentarlas en `requirements.txt` o en una sección de preparación del entorno.
- Resolver las rutas desde la raíz del proyecto, sin depender silenciosamente del directorio actual.

#### Entregable

Sección de configuración única, legible y reutilizable.

#### Criterios de aceptación

- No hay instalaciones de paquetes mezcladas con la lógica de análisis.
- Las estaciones y fechas se pueden modificar desde una única celda.
- Todas las rutas derivan de una raíz de proyecto comprobada.

### Fase 2. Hacer reproducible la adquisición de datos

#### Acciones

- Consultar el portal oficial y localizar los 14 archivos RAR.
- Descargar cada archivo utilizando timeout y validación de estado HTTP.
- Registrar para cada descarga:
  - Variable.
  - URL.
  - Nombre del archivo.
  - Fecha de descarga.
  - Tamaño.
  - Hash de integridad, preferiblemente SHA-256.
- Evitar descargar nuevamente un archivo ya validado, salvo que se solicite una actualización.
- Descargar también el documento `Marco_QAQC_REMMAQ.pdf`.
- Utilizar una ruta que no atribuya todos los archivos a 2025, por ejemplo:

```text
data/raw/ambiente_quito/
```

#### Entregable

Inventario reproducible de fuentes descargadas.

#### Criterios de aceptación

- Se identifican los 14 archivos esperados.
- Una descarga incompleta o inválida detiene la ejecución con un mensaje claro.
- Cada archivo tiene procedencia y metadatos de integridad.

### Fase 3. Controlar la extracción

#### Acciones

- Crear una subcarpeta de extracción por variable o utilizar un directorio temporal limpio.
- Detectar si un archivo ya fue extraído correctamente.
- Exigir exactamente un Excel válido por variable.
- Detener la ejecución si aparecen candidatos diferentes para una misma variable.
- Evitar que el diccionario de DataFrames sobrescriba silenciosamente archivos con el mismo nombre.
- Generar un inventario de archivos extraídos.

#### Entregable

Tabla con una fila por variable y su archivo Excel correspondiente.

#### Criterios de aceptación

- Hay exactamente un archivo fuente seleccionado por variable.
- Repetir la extracción no genera nuevas copias ni cambia el resultado.
- Los archivos duplicados o ambiguos quedan reportados.

### Fase 4. Auditar las fuentes antes de filtrar

#### Acciones

Para cada variable y estación, calcular:

- Primera y última fecha del archivo.
- Primera y última medición no nula.
- Cantidad de registros válidos por año.
- Horas esperadas y observadas.
- Porcentaje de cobertura horaria.
- Mayor intervalo consecutivo sin datos.
- Columnas totalmente vacías.
- Columnas sin nombre.
- Estaciones presentes en cada archivo.

La auditoría debe realizarse sobre la historia completa antes de seleccionar 2021–2025.

#### Entregable

Matriz de cobertura `variable–estación–año`.

#### Criterios de aceptación

- Se puede identificar desde qué año mide cada estación cada variable.
- La selección de Centro y Belisario queda respaldada por cifras visibles.
- Se distingue entre falta de cobertura de la fuente y datos faltantes dentro de una serie existente.

### Fase 5. Normalizar los nombres de las estaciones

#### Acciones

- Crear una función centralizada para:
  - Eliminar espacios laterales y repetidos.
  - Convertir a mayúsculas.
  - Normalizar Unicode.
  - Corregir problemas conocidos de codificación.
  - Aplicar un diccionario de equivalencias.
- Mantener un catálogo entre nombre original y nombre normalizado.
- Filtrar las estaciones mediante:

```python
df["ESTACION"].isin(ESTACIONES_OBJETIVO)
```

- Reemplazar el filtro que combina `|` y `&` sin la agrupación adecuada.

#### Entregable

Catálogo de estaciones normalizadas y función reutilizable.

#### Criterios de aceptación

- Centro y Belisario tienen un único identificador cada una.
- Las variantes ortográficas no crean estaciones artificialmente distintas.
- No existen filtros ambiguos por precedencia de operadores.

### Fase 6. Normalizar la dimensión temporal

#### Acciones

- Convertir `FECHA` con manejo explícito de formatos mixtos.
- Calcular la desviación entre cada fecha original y la hora más cercana.
- Definir y documentar una tolerancia máxima de alineación.
- Redondear a la hora más cercana únicamente cuando la desviación cumpla la tolerancia.
- Reportar los registros que excedan la tolerancia.
- Normalizar la hora antes de filtrar el periodo.
- Documentar la zona horaria utilizada por la fuente.

Esta etapa debe reunir correctamente marcas como:

```text
23:00:00.000
23:00:03.775
22:59:59.995
```

#### Entregable

Columna horaria normalizada y tabla de excepciones temporales.

#### Criterios de aceptación

- Una medición cercana al cierre de la hora se asigna a la hora correcta.
- No se pierden registros por diferencias de segundos o milisegundos.
- Las fechas fuera de tolerancia quedan identificadas.

### Fase 7. Resolver duplicados horarios

#### Acciones

- Validar la clave `VARIABLE–ESTACION–HORA` antes de consolidar.
- Si existen varios valores para la misma clave:
  - Conservar uno cuando todos sean idénticos.
  - Registrar el duplicado.
  - Enviar a revisión los valores diferentes.
  - Aplicar una regla QA/QC documentada antes de escoger o agregar valores.
- Crear una tabla de conflictos con fecha, estación, variable y valores encontrados.

#### Entregable

Reporte de duplicados y conflictos.

#### Criterios de aceptación

- No se eliminan ni promedian conflictos silenciosamente.
- Cada variable tiene como máximo un valor validado por estación y hora.

### Fase 8. Aplicar las reglas QA/QC

#### Acciones

- Revisar el marco oficial de procesamiento y validación de REMMAQ.
- Convertir las reglas aplicables en validaciones programáticas.
- Revisar:
  - Códigos de datos inválidos.
  - Rangos físicos y operativos.
  - Valores negativos.
  - Duplicados.
  - Saltos anómalos.
  - Periodos constantes sospechosos.
  - Diferencia entre un cero válido y un dato faltante.
- Conservar el dato original y registrar el resultado de la validación.

Ejemplo de estructura:

```text
PM2.5_RAW
PM2.5
PM2.5_VALIDO
PM2.5_MOTIVO_INVALIDACION
```

#### Entregable

Tabla de datos validados y resumen de observaciones afectadas por cada regla.

#### Criterios de aceptación

- Cada invalidación tiene un motivo rastreable.
- El dato crudo permanece disponible.
- Las filas no se eliminan completamente por el faltante de una sola variable.

### Fase 9. Consolidar la base horaria

#### Acciones

- Transformar cada archivo al formato largo.
- Consolidar utilizando únicamente las claves `ESTACION` y `HORA` ya normalizadas.
- Crear una cuadrícula horaria completa entre 2021 y 2025.
- Cruzar la cuadrícula con Centro y Belisario.
- Reindexar la tabla consolidada contra la cuadrícula.
- Ordenar por estación y hora.

#### Cantidades esperadas

| Periodo | Horas por estación | Total para dos estaciones |
|---|---:|---:|
| 2021–2024 | 35.064 | 70.128 |
| 2025 | 8.760 | 17.520 |
| 2021–2025 | 43.824 | 87.648 |

El año 2024 contiene 8.784 horas porque es bisiesto.

#### Entregable

Base consolidada con una fila por estación y hora.

#### Criterios de aceptación

- La clave `ESTACION–HORA` es única.
- La tabla contiene exactamente 87.648 filas.
- Las horas sin medición existen en la cuadrícula y contienen valores nulos explícitos.

### Fase 10. Tratar IUV y PM10 como ausencias estructurales

#### Acciones

- Mostrar que IUV solo contiene la estación Jipijapa.
- Mostrar que PM10 no contiene Centro ni Belisario.
- Mantener ambas variables en el inventario y la auditoría de fuentes.
- Excluirlas de la base analítica de Centro y Belisario.
- No imputarlas con ceros ni otros valores.
- Explicar la decisión en una celda Markdown.

#### Entregable

Justificación verificable de la exclusión de IUV y PM10.

#### Criterios de aceptación

- La ausencia no se presenta como un error de descarga o consolidación.
- Las variables no aparecen como columnas 100 % nulas en la base final.

### Fase 11. Preparar la partición temporal

#### Acciones

- Crear una columna de partición:

```python
df["PARTICION"] = np.where(
    df["HORA"].dt.year <= 2024,
    "ENTRENAMIENTO",
    "PRUEBA",
)
```

- Comprobar que 2021–2024 pertenecen a entrenamiento.
- Comprobar que 2025 pertenece exclusivamente a prueba.
- No construir todavía los objetivos de 24, 48 y 72 horas.
- Documentar que una fase posterior solo podrá utilizar variables conocidas al emitir el pronóstico.
- Debido a que no se dispone de pronósticos meteorológicos futuros, el modelado posterior deberá utilizar rezagos, ventanas históricas y variables de calendario.

#### Entregable

Base preparada para una división temporal sin fuga de información.

#### Criterios de aceptación

- No existe mezcla temporal entre entrenamiento y prueba.
- La partición se deriva de la fecha y no de una selección aleatoria.

### Fase 12. Recalcular disponibilidad y calidad

#### Acciones

Generar tablas de:

- Disponibilidad total para 2021–2025.
- Disponibilidad por año.
- Disponibilidad por estación.
- Disponibilidad por estación y año.
- Disponibilidad antes y después de QA/QC.
- Rachas de datos faltantes.
- Horas sin ninguna medición.
- Cobertura simultánea de PM2.5 y variables meteorológicas.

Los denominadores deberán ser las horas esperadas en la cuadrícula, no el número de filas producido por una unión defectuosa.

#### Entregable

Tablas finales de cobertura y calidad.

#### Criterios de aceptación

- Todos los porcentajes indican claramente su denominador.
- Las cifras se pueden reproducir desde la base consolidada.
- Las diferencias entre Centro y Belisario quedan visibles.

### Fase 13. Exportar los productos finales

#### Acciones

- Exportar la base validada con un nombre descriptivo:

```text
data/processed/consolidated/calidad_aire_centro_belisario_2021_2025_horaria_validada.csv
```

- Exportar adicionalmente:
  - Inventario de fuentes.
  - Matriz de cobertura.
  - Reporte de duplicados y conflictos.
  - Resumen QA/QC.
- Registrar fecha de generación y parámetros utilizados.

#### Entregable

Base analítica y archivos de auditoría.

#### Criterios de aceptación

- Los archivos pueden reconstruirse ejecutando el notebook desde el inicio.
- Los productos incluyen periodo, estaciones y frecuencia en su documentación.

### Fase 14. Reescribir las conclusiones

#### Acciones

- Eliminar completamente las conclusiones actuales.
- Redactar las nuevas conclusiones después de ejecutar la consolidación y el QA/QC.
- Obtener todas las cifras desde objetos calculados en el notebook.
- Incluir:
  - Número esperado y obtenido de horas-estación.
  - Cobertura de PM2.5 en Centro y Belisario.
  - Diferencias de cobertura entre estaciones.
  - Variables meteorológicas aprovechables.
  - Exclusión justificada de IUV y PM10.
  - Cantidad de observaciones afectadas por QA/QC.
  - Periodos con huecos importantes.
  - Partición de 2021–2024 y 2025.
  - Limitaciones de la base.
- No reutilizar la cifra de 243.312 registros.

#### Entregable

Conclusiones consistentes con las tablas visibles del notebook.

#### Criterios de aceptación

- Cada cifra de las conclusiones puede localizarse en una salida previa.
- El texto distingue cobertura, faltantes estructurales y datos invalidados.
- Las conclusiones se actualizan correctamente al volver a ejecutar el notebook.

## 6. Validaciones automáticas mínimas

La ejecución debe incluir comprobaciones equivalentes a las siguientes:

```python
assert df["HORA"].notna().all()
assert df["ESTACION"].isin(["BELISARIO", "CENTRO"]).all()
assert not df.duplicated(["ESTACION", "HORA"]).any()
assert df["HORA"].min() == pd.Timestamp("2021-01-01 00:00:00")
assert df["HORA"].max() == pd.Timestamp("2025-12-31 23:00:00")
assert len(df) == 87_648
assert set(df["PARTICION"]) == {"ENTRENAMIENTO", "PRUEBA"}
```

También deberán comprobarse:

- 70.128 filas en entrenamiento.
- 17.520 filas en prueba.
- Cero duplicados en `ESTACION–HORA`.
- Cero fechas inválidas en la base final.
- Cero columnas completamente vacías en la base analítica.
- Existencia de reportes para excepciones temporales, duplicados y QA/QC.

## 7. Orden recomendado del notebook final

1. Título, objetivo y alcance.
2. Definición de la unidad de análisis.
3. Configuración y dependencias.
4. Descarga de fuentes.
5. Extracción e inventario.
6. Auditoría histórica por variable y estación.
7. Normalización de estaciones.
8. Normalización temporal.
9. Resolución de duplicados.
10. Aplicación de QA/QC.
11. Consolidación horaria.
12. Selección de Centro y Belisario.
13. Selección del periodo 2021–2025.
14. Exclusión justificada de IUV y PM10.
15. Partición entrenamiento/prueba.
16. Auditoría final de cobertura y faltantes.
17. Exportación.
18. Conclusiones.

## 8. Riesgos y medidas de control

| Riesgo | Medida de control |
|---|---|
| Diferencias de segundos entre fuentes | Normalización horaria con tolerancia y reporte de excepciones |
| Duplicados contradictorios | Tabla de conflictos y reglas QA/QC explícitas |
| Cambios en el portal | Validación de enlaces, tamaños y hashes |
| Sobrescritura de archivos extraídos | Un directorio por variable y validación de unicidad |
| Faltantes confundidos con ausencia de cobertura | Matriz de cobertura previa al filtrado |
| Conclusiones desactualizadas | Cifras derivadas de los resultados ejecutados |
| Fuga temporal en el modelado futuro | Partición cronológica fija y documentación de variables disponibles |
| Uso indebido de meteorología futura | Limitar el modelado posterior a rezagos y calendario |

## 9. Definición de terminado

El trabajo se considerará terminado cuando:

- El notebook se ejecute de principio a fin desde un entorno limpio.
- La descarga y extracción sean reproducibles e idempotentes.
- Exista una auditoría histórica por variable, estación y año.
- La base final tenga exactamente 87.648 filas y una clave horaria única.
- Centro y Belisario estén identificadas de forma consistente.
- IUV y PM10 estén excluidas con una justificación basada en la fuente.
- Las reglas QA/QC y sus efectos sean trazables.
- La partición 2021–2024/2025 esté validada.
- Las conclusiones coincidan con las tablas generadas.
- La base y los reportes de auditoría estén exportados con nombres descriptivos.

---

> **Nota de estado (2026-11-13).** Este plan corresponde a la Etapa 1 (adquisición, consolidación y QA/QC) y no se reescribe. La Etapa 2 (modelado y evaluación única de 2025, secciones 17 a 36 del notebook) está completa desde el 2026-11-12; ver `docs/arquitectura_pipeline.md` (sección 2b), `docs/decisiones_metodologicas.md` (DM-13 a DM-19) y `reports/informes/validacion/00_informe_consolidado_validacion.md`. El notebook está congelado.
