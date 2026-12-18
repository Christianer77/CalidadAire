# 12. Tarjeta de cifras clave

*Cada cifra con su origen en el documento. Para memorizar.*

## Datos
| Cifra | Valor | Origen |
|---|---|---|
| Horas-estación | 87.648 (43.824 por estación) | §3.2 |
| Horas válidas de PM2.5 | 85.131 (97,13 %) | Tabla 3.3 |
| Periodo | 1-ene-2021 a 31-dic-2025 | §1.3 |
| Entrenamiento / prueba | 70.128 filas (2021–2024) / 17.520 (2025) | §3.2 |
| Variables en la base | 12 analíticas, 52 columnas | §3.2 |
| Invalidadas por QA/QC | 1.077 (RS 738; PM2.5 104) | §3.3, Tabla 3.7 |
| Días válidos 2021–2024 sobre 15 µg/m³ | Belisario 46,5 %; Centro 44,5 % | Tabla 3.5 |
| Días válidos 2021–2024 sobre 25 µg/m³ | Belisario 3,5 %; Centro 2,8 % | Tabla 3.5 |
| 2025 sobre 15 µg/m³ | Belisario 40,2 %; Centro 27,2 % | Tabla 4.20 |
| 2025 sobre 25 µg/m³ | Belisario 1,4 %; Centro 0,3 % | Tabla 4.20 |

## Diseño
| Cifra | Valor | Origen |
|---|---|---|
| Predictores operativos | 27 | Tabla 3.8 |
| Prueba de no fuga | 70 casos, 0 fugas | Tabla 3.9 |
| Pliegues | 2021→2022; 2021–22→2023; 2021–23→2024; hueco de 48 h | Tabla 3.10 |
| Hiperparámetros elegidos (config. 8) | 31 hojas, tasa 0,03, 600 árboles, 200 mín. por hoja; MAE 7,0305 | Tabla 3.12 |
| Intervalo | 90 % (α = 0,10), γ = 0,005, retrasos k = 2 y 3 | §3.5 |
| Corte de alerta | p ≥ 0,5 | §3.5 |
| Bootstrap | 1.000 remuestras, bloques de 7 días | §3.4 |
| Días mínimos de datos | 18 de 24 horas | §3.2 |
| Márgenes | X = 15 %; Z = 0 % (candidato −0,59 %) | Tabla 3.11 |
| Archivos del sello | 7 huellas SHA-256 verificadas | §3.6, Tabla B.1 |

## Resultados 2025 (MAE µg/m³, promedio de estaciones)
| | D+1 | D+2 |
|---|---|---|
| Persistencia | 7,906 | 8,074 |
| Climatología | 6,385 | 6,370 |
| Modelo estadístico | 6,136 | 6,192 |
| HGB | 5,900 | 6,006 |
| **LightGBM operativo** | **5,901** | **6,012** |
| LightGBM diagnóstico | 5,201 | 5,252 |
| Mejora vs persistencia | 25,36 % | 25,55 % |
| Mejora vs climatología | 7,58 % | 5,62 % |
| P10 vs persistencia | 24,01 % | 24,06 % |
| P10 vs climatología | 6,09 % | 4,14 % |
| Pérdida diagnóstico→operativo | 0,700 | 0,760 |
| Cobertura ACI 90 % | 92,45 % | 92,55 % |
| Amplitud media | 24,54 | 24,91 |
| F1 modelo (15 µg/m³) | 0,581 | 0,542 |
| F1 persistencia | 0,464 | 0,409 |
| F1 alerta climatológica | 0,555 | 0,556 |
| Precisión / exhaustividad | 0,528 / 0,647 | 0,534 / 0,550 |
| BSS vs climatología (15) | 0,086 [0,023; 0,161] | 0,038 [−0,022; 0,104] |
| Eventos 25 µg/m³ | 6 | 6 |
| BSS vs climatología (25) | −0,024 | −0,100 |

Fuentes: Tablas 4.9 a 4.11, 4.13 a 4.17 y §4.2.

## Validación 2022–2024
| Cifra | Valor | Origen |
|---|---|---|
| Mejora vs persistencia | 20,09 % a 24,17 % | Tabla 4.2 |
| Mejora vs climatología | 0,44 % a 5,46 % (promedio 3,55 % D+1; 1,84 % D+2) | Tablas 4.3 y 4.21 |
| MAE promedio de 6 casos | LightGBM 7,031; climatología 7,225; estadístico 7,077; persistencia 9,093 | §4.2 |
| Pérdida diagnóstico→operativo | 0,738 (0,631 a 0,836) | Tabla 4.5 |
| Cobertura ACI | 90,4 % y 90,3 % | Tabla 4.6 |
| F1 modelo (15) | 0,668 y 0,649 | Tabla 4.7 |

## Prototipo y reproducibilidad
- 1.383 combinaciones válidas de 1.460 (77 excluidas); 96 predicciones del 15-ene-2025 reproducidas con diferencia máxima nula (§3.6).
- Python 3.14.3; LightGBM 4.7.0; semilla 42 (§Anexo B).
- Cuaderno: 145 celdas sellado → 174 al iniciar la evaluación (Anexo B).
