# Diccionario de datos: base horaria validada

Descripción de las columnas de `data/processed/consolidated/calidad_aire_centro_belisario_2021_2025_horaria_validada.csv`.

La fuente de verdad legible por máquina es [reports/auditoria/diccionario_datos.csv](../reports/auditoria/diccionario_datos.csv). Si cambian las columnas del notebook, actualizar ambos archivos.

## Resumen del archivo

| Propiedad | Valor |
|---|---|
| Filas | 87.648 (2 estaciones × 43.824 horas) |
| Columnas | 52 (4 de identificación y 12 variables × 4 columnas) |
| Clave única | `ESTACION` + `HORA` |
| Estaciones | `BELISARIO`, `CENTRO` |
| Periodo | 1-ene-2021 00:00 a 31-dic-2025 23:00 |
| Zona horaria | Hora local de Quito, `America/Guayaquil` (UTC−5, sin horario de verano) |
| Frecuencia | Horaria |
| Particiones | `ENTRENAMIENTO` 70.128 filas (2021–2024) y `PRUEBA` 17.520 filas (2025) |

## Columnas de identificación

| Columna | Descripción |
|---|---|
| `ESTACION` | Nombre normalizado de la estación REMMAQ. |
| `HORA` | Hora normalizada, en hora local (UTC−5). |
| `ANIO` | Año de `HORA`. |
| `PARTICION` | `ENTRENAMIENTO` si el año es 2024 o anterior; `PRUEBA` si es 2025. Se deriva de la fecha, no de un muestreo aleatorio. |

## Variables

Cada variable tiene cuatro columnas con el mismo patrón:

| Sufijo | Contenido |
|---|---|
| `VAR_RAW` | Valor original de la fuente, sin cambios. |
| `VAR` | Valor validado. Es nulo si falta o si el QA/QC lo invalidó. |
| `VAR_VALIDO` | `True` si `VAR` tiene un valor validado. |
| `VAR_MOTIVO` | Razón del estado de la fila. |

| Variable | Descripción | Unidad |
|---|---|---|
| `CO` | Monóxido de carbono | mg/m³ |
| `DIR` | Dirección del viento | grados |
| `HUM` | Humedad relativa | % |
| `LLU` | Precipitación | mm |
| `NO2` | Dióxido de nitrógeno | µg/m³ |
| `O3` | Ozono | µg/m³ |
| `PM2.5` | Material particulado fino | µg/m³ |
| `PRE` | Presión atmosférica | hPa |
| `RS` | Radiación solar | W/m² |
| `SO2` | Dióxido de azufre | µg/m³ |
| `TMP` | Temperatura del aire | °C |
| `VEL` | Velocidad del viento | m/s |

Las unidades provienen de `reports/auditoria/diccionario_datos.csv`. El CSV usa `ug/m3`; aquí se escriben con µ para facilitar la lectura.

## Valores de `_MOTIVO`

| Valor | Significado |
|---|---|
| `OK` | El valor pasó las reglas y está disponible en `VAR`. |
| `SIN_MEDICION` | La fuente no tiene medición para esa hora. Es un faltante explícito, no un cero. |
| `CONFLICTO_DUPLICADO` | Hay varios valores distintos para la misma clave y no se pudo resolver con la regla de duplicados. |
| Código de QA/QC | La medición existe, pero una regla la invalidó. Los códigos específicos están en la sección de QA/QC del notebook. Por ejemplo, `SALTO` aparece en la radiación solar (`RS`), y según notas previas podría reflejar nubes reales. |

## Reglas de lectura

- **Cero no es faltante.** Un `0` válido se conserva como `0`. Un faltante aparece como nulo con `_MOTIVO = SIN_MEDICION`.
- **Nunca se imputa.** Los huecos se dejan como nulos explícitos.
- **Una variable inválida no elimina la fila.** Cada variable se evalúa por separado.
- **El crudo siempre está disponible.** Para revisar una invalidación, comparar `VAR_RAW` con `VAR` y leer `VAR_MOTIVO`.

## Variables excluidas

No aparecen columnas de **IUV** ni de **PM10**. La fuente no contiene datos para Centro ni Belisario (IUV solo tiene Jipijapa, y PM10 no tiene ninguna de las dos estaciones). Ver [decisiones_metodologicas.md](decisiones_metodologicas.md#dm-04).
