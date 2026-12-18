# 13. Pendientes y preguntas para ti

Cosas que **el documento no dice** o que están **inconsistentes**, para que las confirmes. No las he supuesto.

## A. Datos de la defensa
1. **Fecha:** prevista del **25 de enero al 11 de febrero de 2027** (confirmado por Christian el 9-dic-2026). El calendario está en `00_indice.md`. **Sigue pendiente:** fecha y hora exactas, formato (presencial o virtual) y duración.
2. **Tribunal:** perfil y composición. Cambia el énfasis de las preguntas. **PENDIENTE.**
3. **Reparto de la exposición** entre Christian, Kevin y Rodrigo. **PENDIENTE** (el guion en `14` deja el campo "Presentador" por definir).
4. **Tiempo de exposición y de preguntas.** **PENDIENTE** (el guion no asigna minutos por eso).
5. **Guion de exposición:** hecho con la estructura de `PLANTILLA SUSTENTACIONES V2.pptx` (ver `14_guion_exposicion.md`). No modifiqué la plantilla.

## B. Inconsistencias del documento y plazos
1. **Prototipo (§1.2): corregido el 9-dic-2026.** Respaldo del original: `TESIS - ... mediante ML - respaldo antes de corregir prototipo en 1.2.docx`. Quedó un archivo temporal `.tmp` en la misma carpeta que no pude borrar. Texto del cambio:
   - Antes: "Para el prototipo de consulta se consideró Streamlit, pero no se desarrolló (ver apartado 3.6)."
   - Después: "Para el prototipo de consulta se desarrolló una aplicación en Streamlit que opera en modo de repetición (ver apartado 3.6)."
   - Era la única mención contradictoria; §3.6, Tabla 3.1 y §5.1 ya decían que sí se construyó.
2. **Figura 4.9.** El pie dice "con la cobertura del ACI en proceso de validación para 2023–2024"; la redacción es poco clara. Sigue sin corregir (no lo pediste).
3. **Plazos en semanas.** El §5.1 dice "No se evaluó el cumplimiento de los plazos en semanas". Tres respuestas válidas para el tribunal, todas apoyadas en el documento:
   - **Respuesta 1, el indicador manda.** "Cada objetivo tiene un verbo, un indicador y un plazo. El cumplimiento se juzgó por el indicador, y así lo declaramos en las conclusiones (§1.6, §5.1). Los plazos fueron una guía de planificación de 12 semanas; no son un criterio de aprobación de los objetivos." (Evidencia: §1.2, §1.6, §5.1.)
   - **Respuesta 2, el orden lo fijó el rigor, no el calendario.** "El trabajo se organizó en 8 fases con dependencias: las decisiones que dependen de los datos se tomaron con 2022–2024 y se congelaron antes de abrir 2025, y la evaluación única se hizo solo después de verificar el sello. La secuencia estaba definida por la validez metodológica, y las 8 fases están completas (§3.1, Tabla 3.1, Anexo B)."
   - **Respuesta 3, transparencia.** "No evaluamos el cumplimiento de los plazos y lo declaramos de forma explícita en el documento. No tenemos un registro de fechas reales por fase en el documento, así que no afirmamos que se cumplieron. Para trabajos futuros recomendamos registrar el avance semanal frente al cronograma." (La última frase es una propuesta mía; el documento no la incluye.)
   - **Recomendación:** usa la 1 como respuesta principal y la 3 si insisten. **No afirmes que se cumplieron los plazos:** el documento no lo respalda.

## C. Preguntas de estudio que no puedo resolver solo con el documento
1. La **fórmula de la regla ACI** y su justificación teórica están resumidas en §3.5; para profundizar (garantía de Gibbs y Candès, 2021) habría que leer la fuente primaria, que el documento no reproduce. ¿Quieres que prepare una nota aparte? (Haría falta consultar la referencia.)
2. El documento no incluye **prueba estadística formal** de la hipótesis (limitación 9). ¿Te interesa preparar una respuesta solo verbal, o el equipo piensa agregar algo? (Ojo: la regla del proyecto es no volver a evaluar 2025.)
3. **Dedicatoria, agradecimientos, certificaciones:** no forman parte del estudio, pero el documento los incluye con datos personales de los tres autores; el plan los ignora a propósito.

## D. Regla del proyecto aplicada
- No se incluyó el nombre del tutor en ningún archivo.
- No se editó el cuaderno congelado ni se tocó `respaldos/` ni `models/`.
- Toda cifra viene del documento de tesis; ninguna se recalculó.

## E. Contraste con el documento de Drive (18-dic-2026)
Se comparó el plan con la versión actual del documento en Google Drive (modificada por última vez el 9-dic-2026).
- **Cifras:** todas las cifras con decimales de los archivos 00 a 14 aparecen en el documento. La única que no aparece escrita igual es "99,9 %" de remuestras en `08_resultados.md`: el documento la da como proporción 0,999 (Tabla 4.17, nota). Es la misma cifra.
- **Figura 4.9:** el pie sigue diciendo "con la cobertura del ACI en proceso de validación para 2023–2024" (§4.2). Sigue sin corregir; ver B.2.
- **Prototipo:** el documento actual ya dice que el prototipo se construyó (Objetivo 6 "Cumplido", §5.1), coherente con B.1.
- **Calendario:** `00_indice.md` se actualizó desde el 18-dic-2026. Las fechas exactas de defensa siguen pendientes (A.1).
- **Limitación del contraste:** se verificó cada cifra con el texto del documento, no cada afirmación cualitativa línea por línea.
