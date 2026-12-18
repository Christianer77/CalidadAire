"""Construye la ayuda memoria (.docx) del Centro de Especialidades Otavalo, ene-oct 2026.

Lee los PNG de generar_charts.py (CHART_DIR) y el logo extraído de la plantilla IESS (logo_iess.png).
Cifras: solo las de los dos informes de Otavalo. Los cálculos derivados se hacen aquí y se verifican con assert.
"""
import os
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

CHART_DIR = os.environ["CHART_DIR"]
LOGO = os.path.join(CHART_DIR, "logo_iess.png")
OUT = os.environ["OUT_DOCX"]

BLUE, GOLD, NAVY, PALE, GREYTXT = "1523A0", "FFD937", "0B2159", "EEF1FB", "5A5F7A"
FONT = "Century Gothic"
VERDE, AMARILLO, ROJO, SINMETA = "2E7D32", "F9A825", "C62828", "C9CCDA"


# ---------- formato ----------
def es(x, d=2):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def semaforo(cumpl):
    """Rojo <85; amarillo 85-95 (inclusive); verde >95."""
    if cumpl < 85:
        return "Rojo", ROJO
    if cumpl <= 95:
        return "Amarillo", AMARILLO
    return "Verde", VERDE


def style_run(r, size=8.5, bold=False, color=NAVY, italic=False):
    r.font.name = FONT
    r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = RGBColor.from_string(color)


def add_runs(p, parts, size=8.5, color=NAVY):
    """parts: str o lista de str / (texto, bold)."""
    if isinstance(parts, str):
        parts = [(parts, False)]
    for part in parts:
        t, b = part if isinstance(part, tuple) else (part, False)
        style_run(p.add_run(t), size=size, bold=b, color=color)


def fmt(p, before=0, after=0, align=None, line=None, keep_next=False):
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    if line:
        pf.line_spacing = line
    if align is not None:
        p.alignment = align
    pf.keep_with_next = keep_next
    return p


def para(container, parts, size=8.5, color=NAVY, before=0, after=2, align=None, line=1.05, keep_next=False):
    p = container.add_paragraph()
    add_runs(p, parts, size, color)
    return fmt(p, before, after, align, line, keep_next)


def shade(cell, hex_):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")):
        tcPr.remove(old)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_)
    tcPr.append(shd)


def borders(cell, **edges):
    """edges: top/left/bottom/right = (sz, color) o None para sin borde."""
    tcPr = cell._tc.get_or_add_tcPr()
    b = tcPr.find(qn("w:tcBorders"))
    if b is None:
        b = OxmlElement("w:tcBorders"); tcPr.append(b)
    for edge in ("top", "left", "bottom", "right"):
        spec = edges.get(edge, "keep")
        if spec == "keep":
            continue
        el = b.find(qn(f"w:{edge}"))
        if el is None:
            el = OxmlElement(f"w:{edge}"); b.append(el)
        if spec is None:
            el.set(qn("w:val"), "nil")
        else:
            el.set(qn("w:val"), "single"); el.set(qn("w:sz"), str(spec[0]))
            el.set(qn("w:space"), "0"); el.set(qn("w:color"), spec[1])


def table_setup(tbl, widths_cm, cell_mar=(35, 70, 35, 70)):
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tblPr = tbl._tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    mar = OxmlElement("w:tblCellMar")
    for side, v in zip(("top", "left", "bottom", "right"), cell_mar):
        e = OxmlElement(f"w:{side}"); e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa"); mar.append(e)
    tblPr.append(mar)
    for gc, w in zip(tbl._tbl.tblGrid.findall(qn("w:gridCol")), widths_cm):
        gc.set(qn("w:w"), str(int(w / 2.54 * 1440)))
    for row in tbl.rows:
        for c, w in zip(row.cells, widths_cm):
            c.width = Cm(w)


def no_split(row, header=False):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    if header:
        trPr.append(OxmlElement("w:tblHeader"))


def cell_text(cell, parts, size=7.2, color=NAVY, align=None, before=0, after=0):
    p = cell.paragraphs[0]
    add_runs(p, parts, size, color)
    fmt(p, before, after, align, 1.0)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    return p


def data_table(doc, header, rows, widths, size=7.0, head_size=7.2):
    t = doc.add_table(rows=1 + len(rows), cols=len(header))
    table_setup(t, widths)
    for j, h in enumerate(header):
        c = t.rows[0].cells[j]
        shade(c, BLUE); borders(c, top=None, left=None, right=None, bottom=None)
        cell_text(c, [(h, True)], head_size, "FFFFFF")
    no_split(t.rows[0], header=True)
    for i, r in enumerate(rows, start=1):
        for j, v in enumerate(r):
            c = t.rows[i].cells[j]
            shade(c, "F4F6FC" if i % 2 == 0 else "FFFFFF")
            borders(c, top=None, left=None, right=None, bottom=(4, "D9DDEE"))
            cell_text(c, [(v, True)] if j == 0 else v, size, NAVY)
        no_split(t.rows[i])
    return t


def heading(doc, num, text, before=7, new_page=False):
    p = doc.add_paragraph()
    style_run(p.add_run(f"{num}. {text}"), size=10.5, bold=True, color=BLUE)
    fmt(p, 0 if new_page else before, 3, None, 1.0, keep_next=True)
    p.paragraph_format.page_break_before = new_page
    bd = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    for k, v in (("val", "single"), ("sz", "24"), ("space", "6"), ("color", GOLD)):
        left.set(qn(f"w:{k}"), v)
    bd.append(left); p._p.get_or_add_pPr().append(bd)
    return p


def field(run, instr):
    for typ, txt in (("begin", None), (None, instr), ("end", None)):
        if typ:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), typ)
        else:
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt
        run._r.append(e)


# ---------- cifras (de los informes) y verificaciones ----------
M_ABR = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep"]
meta = [70, 70, 70, 75, 75, 75, 75, 75, 75]
res = [87.60, 86.40, 86.35, 84.74, 76.64, 77.18, 75.83, 72.38, 72.92]
visor_avance = [125.14, 123.43, 123.36, 112.99, 102.19, 102.91, 101.11, 96.51, 97.23]
cumpl = [r / m * 100 for r, m in zip(res, meta)]
assert all(abs(c - v) < 0.01 for c, v in zip(cumpl, visor_avance)), "cumplimiento difiere del visor"
atenc = [7101, 6404, 7532, 6851, 6728, 7456, 6855, 7088, 8233]
assert sum(atenc) == 64248 and round(sum(atenc) / 9) == 7139
assert round((8233 / 7088 - 1) * 100, 1) == 16.2 and 8233 - 7088 == 1145
citas = [8908, 7846, 9087, 8460, 8049, 9278, 8452, 8465, 9826]
efect = [7096, 6402, 7529, 6849, 6727, 7453, 6851, 7079, 8229]
assert sum(citas) == 78371 and sum(efect) == 64215 and sum(citas) - sum(efect) == 14156
assert round((1 - sum(efect) / sum(citas)) * 100, 2) == 18.06
assert round(1509113.48 / 2508386.17 * 100, 2) == 60.16
assert round(2508386.17 - 1509113.48, 2) == 999272.69
assert round(83.68 / 17.84, 1) == 4.7
assert round(87.60 - 72.92, 2) == 14.68 and round(75 - 72.92, 2) == 2.08 and round(75 - 72.38, 2) == 2.62

# ---------- documento ----------
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(1.5)
sec.top_margin, sec.bottom_margin = Cm(1.0), Cm(1.3)
sec.header_distance, sec.footer_distance = Cm(0.5), Cm(0.5)
st = doc.styles["Normal"]
st.font.name = FONT; st.font.size = Pt(8.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
doc.core_properties.title = "Ayuda memoria - Centro de Especialidades Otavalo - enero a octubre de 2026"
doc.core_properties.author = ""

fp = sec.footer.paragraphs[0]
add_runs(fp, "IESS · Centro de Especialidades Otavalo · Ayuda memoria enero–octubre de 2026 · Página ", 6.5, GREYTXT)
r = fp.add_run(); style_run(r, 6.5, color=GREYTXT); field(r, "PAGE")
add_runs(fp, " de ", 6.5, GREYTXT)
r = fp.add_run(); style_run(r, 6.5, color=GREYTXT); field(r, "NUMPAGES")
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Encabezado
t = doc.add_table(rows=1, cols=2)
table_setup(t, [4.4, 13.6], cell_mar=(0, 0, 0, 0))
lc, rc = t.rows[0].cells
lc.paragraphs[0].add_run().add_picture(LOGO, width=Cm(3.9))
fmt(lc.paragraphs[0], 0, 0)
cell_text(rc, [("Ayuda memoria para el Director Provincial", True)], 15, BLUE, align=WD_ALIGN_PARAGRAPH.RIGHT)
para(rc, [("Unidad: ", True), "Centro de Especialidades Otavalo · Respaldo para la exposición ante el Consejo Directivo"], 8.0, NAVY, 1, 0, WD_ALIGN_PARAGRAPH.RIGHT)
para(rc, [("Período: ", True), "enero–octubre de 2026   ·   ", ("Fecha: ", True), "5 de noviembre de 2026"],
     7.5, GREYTXT, 3, 0, WD_ALIGN_PARAGRAPH.RIGHT)

# 1. Mensaje clave
heading(doc, 1, "Mensaje clave", before=3)
t = doc.add_table(rows=1, cols=1)
table_setup(t, [18.0], cell_mar=(70, 140, 70, 140))
c = t.rows[0].cells[0]
shade(c, PALE); borders(c, left=(36, GOLD), top=None, right=None, bottom=None)
cell_text(c, [("Otavalo sostiene su producción y reduce el ausentismo, pero tiene tres alertas. ", True),
              "Atendió 64.248 consultas de enero a septiembre. Al 26 de octubre, la ejecución presupuestaria devengada es de 60,16 %. "
              "El abastecimiento de dispositivos médicos cayó de 87,60 % en enero a 72,92 % en septiembre, y laboratorio está en 65 % con su compra "
              "suspendida en SERCOP. El riesgo eléctrico y de infraestructura aún no tiene diagnóstico técnico. "
              "La gestión actual inició el 10 de septiembre de 2026."], 8.6, NAVY)

# 2. Cifras clave
heading(doc, 2, "Cifras clave")
cards = [
    ("Ejecución presupuestaria", "60,16 %", "Devengado USD 1.509.113,48 de USD 2.508.386,17 codificado. Por devengar: USD 999.272,69. Corte: 26-oct."),
    ("Dispositivos médicos (NA-52)", "72,92 %", "Septiembre. Meta 75 %: cumplimiento de 97,23 %. Baja de 14,68 puntos desde enero (87,60 %)."),
    ("Abastecimiento de medicamentos", "71 %", "118 de 167 disponibles; 49 no disponibles; brecha de 29 %. Corte: 23-oct."),
    ("Atenciones de consulta externa", "64.248", "Enero–septiembre; promedio de 7.139 al mes. Septiembre: 8.233, el máximo (+1.145; +16,2 % frente a agosto)."),
    ("Ausentismo en consulta externa", "18,06 %", "14.156 de 78.371 citas agendadas. De 20,34 % en enero a 16,25 % en septiembre (−4,09 puntos)."),
    ("Espera promedio para una cita", "17,84 días", "Septiembre. Traumatología y ortopedia: 83,68 días; medicina interna: 57,34 días."),
]
t = doc.add_table(rows=2, cols=3)
table_setup(t, [6.0, 6.0, 6.0], cell_mar=(50, 100, 50, 100))
for i, (lab, val, det) in enumerate(cards):
    c = t.rows[i // 3].cells[i % 3]
    shade(c, PALE)
    borders(c, top=(18, GOLD), left=(36, "FFFFFF"), right=(36, "FFFFFF"), bottom=(36, "FFFFFF"))
    cell_text(c, [(lab.upper(), True)], 6.3, GREYTXT)
    para(c, [(val, True)], 17, BLUE, 1, 1)
    para(c, det, 6.8, NAVY, 0, 0, line=1.0)
    c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
for row in t.rows:
    no_split(row)

# 3. Cumplimiento de metas
heading(doc, 3, "Cumplimiento de metas")
para(doc, [("Indicador NA-52, abastecimiento de dispositivos médicos y bienes estratégicos. ", True),
           "Cumplimiento = resultado ÷ meta × 100. Unidad: %. Es el único indicador con meta documentada en los informes."], 7.8, NAVY, 0, 2, keep_next=True)
w0 = 3.0
t = doc.add_table(rows=5, cols=10)
table_setup(t, [w0] + [(18.0 - w0) / 9] * 9, cell_mar=(30, 40, 30, 40))
for i, lab in enumerate(["Mes 2026", "Meta (%)", "Resultado (%)", "Cumplimiento (%)", "Semáforo"]):
    c = t.rows[i].cells[0]
    shade(c, BLUE if i == 0 else PALE)
    cell_text(c, [(lab, True)], 7.0, "FFFFFF" if i == 0 else NAVY)
for j in range(9):
    sem, col = semaforo(cumpl[j])
    vals = [M_ABR[j], str(meta[j]), es(res[j]), es(cumpl[j]), sem]
    for i, v in enumerate(vals):
        c = t.rows[i].cells[j + 1]
        if i == 0:
            shade(c, BLUE); cell_text(c, [(v, True)], 7.0, "FFFFFF", align=WD_ALIGN_PARAGRAPH.CENTER)
        elif i == 4:
            shade(c, col)
            cell_text(c, [(v, True)], 6.6, "FFFFFF" if col != AMARILLO else NAVY, align=WD_ALIGN_PARAGRAPH.CENTER)
        else:
            shade(c, "FFFFFF"); cell_text(c, v, 7.0, NAVY, align=WD_ALIGN_PARAGRAPH.CENTER)
for row in t.rows:
    for c in row.cells:
        borders(c, top=(4, "FFFFFF"), bottom=(4, "FFFFFF"), left=(4, "FFFFFF"), right=(4, "FFFFFF"))
    no_split(row)

p = doc.add_paragraph(); fmt(p, 2, 1)
add_runs(p, [("Leyenda del semáforo (cumplimiento): ", True)], 6.8, GREYTXT)
for dot, colr, txt in (("●", ROJO, " Rojo: menor a 85 %    "), ("●", AMARILLO, " Amarillo: de 85 % a 95 %, ambos inclusive    "), ("●", VERDE, " Verde: mayor a 95 %")):
    style_run(p.add_run(dot), 8, True, colr)
    style_run(p.add_run(txt), 6.8, False, GREYTXT)
para(doc, ["Con este criterio los nueve meses salen en verde, aunque desde agosto el resultado está bajo la meta de 75 % (−2,62 y −2,08 puntos). "
           "El visor del IESS marca agosto y septiembre en amarillo. ", ("La tendencia descendente es la alerta, no el color.", True)], 7.2, NAVY, 0, 3)
para(doc, [("Indicadores sin meta en los informes: no se clasifican. ", True),
           "En los de “menos es mejor” (ausentismo, espera), el cumplimiento se calcularía como meta ÷ resultado × 100; no se puede aplicar sin meta."],
     7.2, NAVY, 2, 2, keep_next=True)
rows = [
    ["Abastecimiento de medicamentos", "71 % (118 de 167); serie mensual: 65 % en sep.", "23-oct; sep.", "Sin meta", "Mínimo de 54 % en mayo; brecha de 29 %."],
    ["Abastecimiento de laboratorio", "65 % (general: 80 %; imagen: 100 %)", "22-oct", "Sin meta", "Reposición prioritaria; proceso suspendido en SERCOP."],
    ["Ejecución presupuestaria", "60,16 % devengado", "26-oct", "Sin meta", "Queda 39,84 % por devengar."],
    ["Ausentismo en consulta externa", "18,06 %", "ene–sep", "Sin meta", "Menos es mejor. Tendencia a la baja."],
    ["Espera promedio para cita", "17,84 días", "sep.", "Sin meta", "Menos es mejor. Traumatología: 83,68 días."],
]
tt = data_table(doc, ["Indicador", "Resultado", "Corte", "Semáforo", "Lectura"], rows, [4.4, 5.0, 1.8, 1.8, 5.0], size=6.8, head_size=6.8)
for r_ in tt.rows[1:]:
    shade(r_.cells[3], SINMETA)
    for rr in r_.cells[3].paragraphs[0].runs:
        rr.font.bold = True

# 4. Tendencias
heading(doc, 4, "Tendencias y comparativos", new_page=True)
charts = [
    ("c1_na52.png", "Dispositivos médicos: de 87,60 % en enero a 72,92 % en septiembre, ya bajo la meta de 75 %",
     "Unidad: % de abastecimiento (NA-52). *Octubre: 80 % (192 de 240), visor IESS, corte 22-oct; no pertenece a la serie NA-52. Fuente: Información estadística, num. 1; Informe ejecutivo, 2.7."),
    ("c2_medicamentos.png", "Medicamentos: mínimo de 54 % en mayo, 65 % en septiembre y 71 % en octubre*",
     "Unidad: % de abastecimiento. *Octubre: 118 de 167, visor IESS, corte 23-oct; es otra fuente que la serie mensual. Fuente: Información estadística, num. 1; Informe ejecutivo, 2.6."),
    ("c3_citas_ausentismo.png", "El ausentismo bajó de 20,34 % a 16,25 % y septiembre fue el mes con más citas",
     "Unidad: número de citas y % de ausentismo. Fuente: MIS-AS400, corte septiembre de 2026; Información estadística, num. 4 y 6."),
    ("c4_espera.png", "Traumatología espera 83,68 días: 4,7 veces el total general de 17,84 días",
     "Unidad: días promedio de espera. No se grafica médico a domicilio (0,01 día). Fuente: MIS-AS400, corte septiembre de 2026; Información estadística, num. 5."),
]
t = doc.add_table(rows=2, cols=2)
table_setup(t, [9.0, 9.0], cell_mar=(20, 40, 20, 40))
for i, (img, title, cap) in enumerate(charts):
    c = t.rows[i // 2].cells[i % 2]
    borders(c, top=None, left=None, right=None, bottom=None)
    cell_text(c, [(title, True)], 7.6, BLUE, after=1)
    pp = c.add_paragraph(); pp.add_run().add_picture(os.path.join(CHART_DIR, img), width=Cm(8.6)); fmt(pp, 0, 0, WD_ALIGN_PARAGRAPH.CENTER)
    para(c, cap, 6.0, GREYTXT, 0, 3, line=1.0)
    c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
for row in t.rows:
    no_split(row)

# 5. Riesgos
heading(doc, 5, "Riesgos y alertas")
rows = [
    ["Abastecimiento de laboratorio", "Laboratorio en 65 %: pruebas diagnósticas en riesgo; el NA-52 podría bajar más.",
     "Proceso de dispositivos e insumos de laboratorio suspendido en SERCOP; entregas centralizadas tardías e incompletas.",
     "Gestionar la reactivación del proceso y la reposición prioritaria de laboratorio."],
    ["Ejecución presupuestaria baja", "USD 999.272,69 (39,84 %) por devengar al 26-oct; menos tiempo para comprometer y devengar.",
     "Subasta inversa electrónica de cerca de seis meses; devoluciones, observaciones sucesivas y documentos adicionales (por verificar caso a caso).",
     "Seguimiento por procedimiento (inicio, etapa, observaciones, responsable, fecha) y aclarar requisitos obligatorios."],
    ["Riesgo eléctrico", "Posibles fallas, cortocircuitos o cortes que afecten el equipamiento médico.",
     "Transformadores con corrosión exterior; su estado funcional no está determinado (solo hay fotografías).",
     "Evaluación por personal eléctrico autorizado (transformadores, tableros, protecciones, puesta a tierra) y plan de contingencia."],
    ["Medicamentos no disponibles", "49 de 167 sin disponibilidad (brecha de 29 %); continuidad de tratamientos.",
     "Depende de recursos y del avance de las contrataciones.",
     "Priorizar stock cero y mayor impacto; actualizar necesidades con el consumo real."],
    ["Infraestructura y red de datos", "Humedad, filtraciones y tuberías rotas; cableado y rack desordenados; equipos con fallas.",
     "Mantenimiento acumulado; el Centro no cuenta con personal de informática.",
     "Evaluación integral y plan correctivo; contratar un técnico informático (memorando IESS-CE-OT-2026-4097-M)."],
    ["Espera larga en dos especialidades", "83,68 días en traumatología y 57,34 en medicina interna.",
     "No consta en los informes.",
     "Analizar oferta y agenda de ambas (propuesta de esta ayuda memoria)."],
]
data_table(doc, ["Riesgo", "Impacto", "Causa", "Acción propuesta"], rows, [3.0, 4.6, 5.2, 5.2], size=6.8, head_size=7.0)

# 6. Decisiones
heading(doc, 6, "Decisiones requeridas del Consejo Directivo", new_page=True)
decis = [
    "Respaldar ante SERCOP y las instancias nacionales la reactivación del proceso de dispositivos e insumos de laboratorio.",
    "Disponer la revisión de requisitos y validaciones duplicadas en la contratación pública (subasta inversa electrónica) y un registro de tiempos por expediente, sin omitir controles normativos.",
    "Autorizar la inspección eléctrica y la evaluación de infraestructura, y definir la fuente de recursos para las correcciones.",
    "Respaldar la gestión del equipamiento prioritario: sistema radiográfico digital fijo con dos detectores, equipos de ecografía, laboratorio clínico y respaldo energético. Los informes no indican montos.",
    "Aprobar la contratación del técnico informático ya solicitado.",
    "Valorar una revisión o auditoría, por la instancia competente, de los mantenimientos y requerimientos de períodos anteriores. El informe no atribuye responsabilidades.",
]
for i, d in enumerate(decis, 1):
    p = doc.add_paragraph()
    style_run(p.add_run(f"{i}.  "), 8.8, True, BLUE)
    add_runs(p, d, 8.6)
    fmt(p, 0, 3, None, 1.05)
    p.paragraph_format.left_indent = Cm(0.5); p.paragraph_format.first_line_indent = Cm(-0.5)

# 7. Preguntas
heading(doc, 7, "Posibles preguntas del Consejo y respuestas de respaldo")
qa = [
    ("¿Por qué la ejecución es de 60,16 %?", "Se devengó USD 1.509.113,48 de USD 2.508.386,17. Las subastas inversas tardan cerca de seis meses desde la necesidad. Los informes no incluyen un calendario de devengo por partida."),
    ("¿El abastecimiento seguirá cayendo?", "Hasta septiembre sí: el NA-52 pasó de 87,60 % a 72,92 %. El corte de octubre muestra 80 % (192 de 240), pero es otro reporte. El informe advierte más caída si el proceso de laboratorio sigue suspendido."),
    ("¿Se cumple la meta del NA-52?", "Hasta julio sí. Agosto (72,38 %) y septiembre (72,92 %) quedan bajo el 75 %: cumplimiento de 96,51 % y 97,23 %."),
    ("¿Cuánto esperan los pacientes?", "17,84 días en total. Traumatología y ortopedia, 83,68; medicina interna, 57,34. Los informes no fijan meta ni explican la causa."),
    ("¿Es seguro el sistema eléctrico?", "No puede afirmarse. Hay corrosión visible en transformadores y falta la evaluación técnica, que ya se propone."),
    ("¿Quién responde por lo pendiente?", "Los informes no atribuyen responsabilidades. Piden revisar expedientes de períodos anteriores. La gestión actual inició el 10 de septiembre de 2026."),
]
t = doc.add_table(rows=len(qa), cols=2)
table_setup(t, [5.2, 12.8])
for i, (q, a) in enumerate(qa):
    cq, ca = t.rows[i].cells
    shade(cq, PALE); shade(ca, "FFFFFF")
    for c in (cq, ca):
        borders(c, top=None, left=None, right=None, bottom=(4, "D9DDEE"))
    cell_text(cq, [(q, True)], 7.8, BLUE); cell_text(ca, a, 7.8, NAVY)
    no_split(t.rows[i])

# 8. Notas y fuentes
heading(doc, 8, "Notas metodológicas y fuentes")
notes = [
    [("Período. ", True), "Las series estadísticas llegan a septiembre de 2026. Octubre aparece solo en cortes puntuales: 22 y 23-oct (abastecimiento, marcado con *) y 26-oct (presupuesto)."],
    [("Cálculos propios. ", True), "Cumplimiento = resultado ÷ meta; variaciones en puntos porcentuales o en %; 4,7 veces = 83,68 ÷ 17,84. Se verificaron con las cifras de los informes."],
    [("Datos a validar. ", True), "(1) Ausentismo: la tabla suma 78.371 citas, 14.156 ausentes y 18,06 %; el texto del mismo informe dice 77.292, 14.223 y 18,17 %. Se usó la tabla, cuya suma cuadra. "
     "(2) Producción de 64.248 atenciones frente a 64.215 citas atendidas: difieren en 33. "
     "(3) El visor marca amarillo en agosto y septiembre; con el criterio de 95 % salen en verde. "
     "(4) Medicamentos (65 % en septiembre, 71 % en octubre) y NA-52 (72,92 % en septiembre, 80 % en octubre) provienen de cortes y reportes distintos; confirmar si son comparables. "
     "(5) El numeral 1 de la información estadística se titula “medicamentos e insumos”, pero el análisis NA-52 corresponde a dispositivos médicos. "
     "(6) No constan metas para medicamentos, ausentismo, espera ni ejecución presupuestaria."],
    [("Fuentes. ", True), "Información estadística enero–octubre de 2026: num. 1 (NA-52 y medicamentos), 3 (producción), 4 (citas), 5 (espera) y 6 (ausentismo); MIS-AS400, corte septiembre de 2026. "
     "Informe ejecutivo del 28 de octubre de 2026: sec. 1 (inicio de gestión), 2.1–2.5 y 5 (riesgos y acciones), 2.6 (medicamentos), 2.7 (dispositivos), 3 (equipamiento) y 4 (presupuesto, corte 26-oct)."],
    [("Reserva. ", True), "Los informes citan por nombre a exfuncionarios; esta ayuda memoria no lo hace porque no se atribuyen responsabilidades."],
]
for n in notes:
    p = doc.add_paragraph(); add_runs(p, n, 7.2, GREYTXT); fmt(p, 0, 2.5, None, 1.05)

doc.save(OUT)
print("saved", OUT)
