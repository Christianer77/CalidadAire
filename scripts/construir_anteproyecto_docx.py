# -*- coding: utf-8 -*-
"""
Construye el documento Word de la 4ta versión del anteproyecto a partir de los
markdown de ``reports/informes/documents/borrador``.

Uso (desde la raíz del proyecto):

    .venv\\Scripts\\python.exe scripts\\construir_anteproyecto_docx.py
    .venv\\Scripts\\python.exe scripts\\construir_anteproyecto_docx.py --solo-verificar

Qué hace
--------
1. Copia en memoria la 3ra versión (plantilla; NO se modifica el archivo original)
   y conserva únicamente la portada (hasta el salto de sección que la cierra).
   Se conservan así la imagen de fondo, la fuente (Times New Roman), el tamaño de
   página A4 y los márgenes de la sección del cuerpo.
2. Unifica los estilos de título con un solo esquema y numeración automática de
   Word (lista multinivel vinculada a los estilos), sin numeración manual:
       Heading 1 = capítulo / anexo / apartado sin número (centrado, salto de página)
       Heading 2 = sección (1.1, 1.2, ...)
       Heading 3 = subsección (sin número)
       "normal"  = cuerpo (como en el original, con formato directo)
3. Convierte el markdown (títulos, párrafos, negritas, cursivas, código en línea,
   listas, tablas APA 7, figuras con pie APA 7, referencias con sangría francesa).
4. Excluye los apéndices "Trazabilidad de cifras" (desde "## Apéndice de trabajo"
   hasta el fin de cada archivo) y todos los comentarios HTML.
5. Inserta una tabla de contenido automática (campo TOC) tras la portada y el
   bosquejo después de ella. Si Word no muestra los números de página, hay que
   actualizar el campo: clic derecho > "Actualizar campo" (o seleccionar todo y F9).
   El documento pide actualizar los campos al abrirse (updateFields).
6. Reabre el .docx generado y verifica conteos y cadenas prohibidas.

Dependencias (instaladas en .venv): python-docx, lxml, Pillow.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
import unicodedata
import zipfile
from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.image.image import Image as ImagenDocx
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, Twips

# --------------------------------------------------------------------------- #
# Rutas y configuración
# --------------------------------------------------------------------------- #
RAIZ = Path(__file__).resolve().parent.parent
DIR_DOCS = RAIZ / "reports" / "informes" / "documents"
DIR_BORRADOR = DIR_DOCS / "borrador"
PLANTILLA = DIR_DOCS / "Anteproyecto_Titulo_Maestria_UIDE (3ra version).docx"
SALIDA = DIR_DOCS / "Anteproyecto_Titulo_Maestria_UIDE (4ta version).docx"

# Orden de los archivos en el documento. El bosquejo va dentro de cap1 (antes del cap. 1).
ARCHIVOS = [
    "cap1_introduccion.md",
    "cap2_revision_literatura.md",
    "cap3_desarrollo.md",
    "cap4_analisis_resultados.md",
    "cap5_conclusiones_recomendaciones.md",
    "referencias_bibliograficas.md",
    "anexo_a_busqueda_bibliografica.md",
    "anexo_b_reproducibilidad.md",
]

# Conteos esperados por sección de nivel 1 (tablas, figuras), según la solicitud.
ESPERADOS = {
    "CAPÍTULO 2": (1, 0),
    "CAPÍTULO 3": (14, 6),
    "CAPÍTULO 4": (21, 12),
    "Anexo A": (2, 0),
    "Anexo B": (1, 0),
}

FUENTE = "Times New Roman"
FUENTE_CODIGO = "Consolas"
NS_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = f'xmlns:w="{NS_W}"'

# Identificadores de numeración propios (no chocan con los del original)
NUM_TITULOS = 90      # CAPÍTULO n: / n.m
NUM_ANEXOS = 91       # Anexo A. / A.1
NUM_VINETAS = 92
ABS_NUMERADA = 93
PRIMER_NUM_LISTA = 100

# Límites de tamaño de las figuras (cm); el ancho útil del texto es ~15,26 cm
FIG_ANCHO_MAX_CM = 15.0
FIG_ALTO_MAX_CM = 16.0


# --------------------------------------------------------------------------- #
# 1. Lectura y análisis del markdown
# --------------------------------------------------------------------------- #
class ErrorMarkdown(Exception):
    pass


def leer_md(ruta: Path) -> list[str]:
    """Lee el archivo y descarta el apéndice 'Trazabilidad de cifras' hasta el final."""
    texto = ruta.read_text(encoding="utf-8")
    m = re.search(r"(?m)^## Apéndice de trabajo.*$", texto)
    if m:
        texto = texto[: m.start()]
    return texto.split("\n")


RE_COMENTARIO_FIG = re.compile(r"^<!--\s*figura:\s*(.+?)\s*-->$")
RE_ETIQ_TABLA = re.compile(r"^\*\*(Tabla [A-Z0-9.]+)\*\*$")
RE_TITULO_TABLA = re.compile(r"^\*(?!\*)(.+?)\*$")
RE_PIE_FIGURA = re.compile(r"^\*\*(Figura [A-Z0-9.]+?)\.?\*\*\.?\s*(.*)$")
RE_ITEM = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
RE_SEP_TABLA = re.compile(r"^\|[\s:|-]+\|$")


def _es_inicio_especial(s: str) -> bool:
    """¿La línea inicia un bloque distinto de un párrafo corrido?"""
    return bool(
        s.startswith("#")
        or s.startswith("|")
        or s.startswith("<!--")
        or s == "---"
        or RE_ITEM.match(s)
    )


def dividir_fila(linea: str) -> list[str]:
    celdas = linea.strip().strip("|").split("|")
    return [c.strip() for c in celdas]


def parsear(ruta: Path) -> list[dict]:
    """Convierte un markdown en una lista de bloques tipados."""
    lineas = leer_md(ruta)
    bloques: list[dict] = []
    fig_pendiente: str | None = None
    i, n = 0, len(lineas)
    nombre = ruta.name

    def sig_no_vacia(j: int) -> int:
        while j < n and not lineas[j].strip():
            j += 1
        return j

    while i < n:
        s = lineas[i].strip()
        if not s or s == "---":
            i += 1
            continue
        # Comentarios HTML: solo interesa el de figura
        if s.startswith("<!--"):
            m = RE_COMENTARIO_FIG.match(s)
            if m:
                fig_pendiente = m.group(1)
            elif not s.endswith("-->"):  # comentario de varias líneas
                while i < n and "-->" not in lineas[i]:
                    i += 1
            i += 1
            continue
        # Títulos
        m = re.match(r"^(#{1,3})\s+(.*)$", s)
        if m:
            bloques.append({"tipo": "titulo", "nivel": len(m.group(1)), "texto": m.group(2).strip()})
            i += 1
            continue
        # Tablas (con su etiqueta y título ya consumidos como párrafos previos)
        if s.startswith("|"):
            filas = []
            while i < n and lineas[i].strip().startswith("|"):
                filas.append(lineas[i].strip())
                i += 1
            if len(filas) < 3 or not RE_SEP_TABLA.match(filas[1]):
                raise ErrorMarkdown(f"{nombre}: tabla mal formada cerca de la línea {i}")
            encabezado = dividir_fila(filas[0])
            cuerpo = [dividir_fila(f) for f in filas[2:]]
            ncol = len(encabezado)
            for f in cuerpo:
                if len(f) != ncol:
                    raise ErrorMarkdown(f"{nombre}: fila con {len(f)} celdas (se esperaban {ncol}): {f[:2]}")
            if not bloques or bloques[-1]["tipo"] != "etiqueta_tabla":
                raise ErrorMarkdown(f"{nombre}: tabla sin etiqueta 'Tabla N' cerca de la línea {i}")
            et = bloques.pop()
            bloque = {"tipo": "tabla", "etiqueta": et["etiqueta"], "titulo": et["titulo"],
                      "encabezado": encabezado, "filas": cuerpo, "nota": None}
            j = sig_no_vacia(i)
            if j < n and lineas[j].strip().startswith("*Nota."):
                partes = []
                k = j
                while k < n and lineas[k].strip() and not _es_inicio_especial(lineas[k].strip()):
                    partes.append(lineas[k].strip())
                    k += 1
                bloque["nota"] = " ".join(partes)
                i = k
            bloques.append(bloque)
            continue
        # Listas
        m = RE_ITEM.match(lineas[i])
        if m:
            sangria = len(m.group(1))
            marca = m.group(2)
            numerada = marca[0].isdigit()
            texto = m.group(3).strip()
            i += 1
            # líneas de continuación (sangradas, sin marca de lista)
            while i < n and lineas[i].strip() and lineas[i].startswith("  ") and not RE_ITEM.match(lineas[i]):
                texto += " " + lineas[i].strip()
                i += 1
            bloques.append({"tipo": "item", "numerada": numerada,
                            "numero": int(re.match(r"\d+", marca).group()) if numerada else None,
                            "nivel": 1 if sangria >= 2 else 0, "texto": texto})
            continue
        # Párrafo (líneas consecutivas)
        partes = [s]
        i += 1
        while i < n and lineas[i].strip() and not _es_inicio_especial(lineas[i].strip()):
            partes.append(lineas[i].strip())
            i += 1
        texto = " ".join(partes)
        if texto.startswith("*(Sección sin numerar"):
            continue  # nota editorial del borrador, no es contenido del documento
        m = RE_ETIQ_TABLA.match(texto)
        if m:
            # el título de la tabla es el siguiente párrafo en cursiva
            j = sig_no_vacia(i)
            mt = RE_TITULO_TABLA.match(lineas[j].strip()) if j < n else None
            if not mt:
                raise ErrorMarkdown(f"{nombre}: {m.group(1)} sin título en cursiva")
            bloques.append({"tipo": "etiqueta_tabla", "etiqueta": m.group(1), "titulo": mt.group(1)})
            i = j + 1
            continue
        m = RE_PIE_FIGURA.match(texto)
        if m:
            if not fig_pendiente:
                raise ErrorMarkdown(f"{nombre}: pie de {m.group(1)} sin comentario <!-- figura: ... -->")
            bloques.append({"tipo": "figura", "etiqueta": m.group(1), "pie": m.group(2),
                            "ruta": fig_pendiente})
            fig_pendiente = None
            continue
        bloques.append({"tipo": "parrafo", "texto": texto})
    if fig_pendiente:
        raise ErrorMarkdown(f"{nombre}: comentario de figura sin pie: {fig_pendiente}")
    return bloques


def etiquetar_titulos(bloques: list[dict]) -> None:
    """
    Separa el número manual del markdown del texto del título (la numeración la
    pone Word). Guarda en cada título: 'modo' (cap | anexo | sin_numero | sec |
    sec_anexo | sub), 'etiqueta' (lo que Word mostrará) y 'titulo' (solo el texto).
    """
    for b in bloques:
        if b["tipo"] != "titulo":
            continue
        t, nv = b["texto"], b["nivel"]
        if nv == 1:
            m = re.match(r"^CAPÍTULO (\d+):\s*(.+)$", t)
            ma = re.match(r"^Anexo ([A-Z])\.\s*(.+)$", t)
            if m:
                b.update(modo="cap", etiqueta=f"CAPÍTULO {m.group(1)}:", titulo=m.group(2), num=m.group(1))
            elif ma:
                b.update(modo="anexo", etiqueta=f"Anexo {ma.group(1)}.", titulo=ma.group(2), num=ma.group(1))
            else:
                b.update(modo="sin_numero", etiqueta="", titulo=t, num=None)
        elif nv == 2:
            m = re.match(r"^((?:\d+|[A-Z])\.\d+)\s+(.+)$", t)
            if not m:
                raise ErrorMarkdown(f"Título de sección sin número: {t}")
            anexo = m.group(1)[0].isalpha()
            b.update(modo="sec_anexo" if anexo else "sec", etiqueta=m.group(1), titulo=m.group(2), num=m.group(1))
        else:
            b.update(modo="sub", etiqueta="", titulo=t, num=None)


# --------------------------------------------------------------------------- #
# 2. Formato inline (negrita, cursiva, código)
# --------------------------------------------------------------------------- #
def segmentos_inline(texto: str) -> list[tuple[str, bool, bool, bool]]:
    """Divide un texto markdown en (texto, negrita, cursiva, codigo)."""
    segs: list[tuple[str, bool, bool, bool]] = []
    negrita = cursiva = codigo = False
    buf: list[str] = []

    def vaciar():
        if buf:
            segs.append(("".join(buf), negrita, cursiva, codigo))
            buf.clear()

    i = 0
    while i < len(texto):
        if texto[i] == "`":
            vaciar()
            codigo = not codigo
            i += 1
        elif codigo:
            buf.append(texto[i])
            i += 1
        elif texto.startswith("**", i):
            vaciar()
            negrita = not negrita
            i += 2
        elif texto[i] == "*":
            vaciar()
            cursiva = not cursiva
            i += 1
        else:
            buf.append(texto[i])
            i += 1
    vaciar()
    if negrita or cursiva or codigo:
        raise ErrorMarkdown(f"Marcas de formato sin cerrar en: {texto[:80]}")
    return segs


def poner_fuente(run, tamano: float, negrita=False, cursiva=False, codigo=False) -> None:
    """Fuente explícita (como hace el original) en una corrida."""
    nombre = FUENTE_CODIGO if codigo else FUENTE
    rpr = run._r.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    for att in ("ascii", "hAnsi", "cs", "eastAsia"):
        rf.set(qn(f"w:{att}"), nombre)
    run.font.size = Pt(tamano)
    run.font.bold = True if negrita else None
    run.font.italic = True if cursiva else None


def agregar_texto(par, texto: str, tamano: float = 12, negrita=False, cursiva=False) -> None:
    for seg, b, c, cod in segmentos_inline(texto):
        run = par.add_run(seg)
        poner_fuente(run, tamano - 1.5 if cod else tamano, negrita or b, cursiva or c, cod)


def formato(par, alinear=None, antes=0, despues=0, interlineado=1.5, izq=None, der=None,
            primera=None, mantener_sig=False, mantener_lineas=False) -> None:
    pf = par.paragraph_format
    if alinear is not None:
        par.alignment = alinear
    pf.space_before = Pt(antes)
    pf.space_after = Pt(despues)
    pf.line_spacing = interlineado
    if izq is not None:
        pf.left_indent = Twips(izq)
    if der is not None:
        pf.right_indent = Twips(der)
    if primera is not None:
        pf.first_line_indent = Twips(primera)
    pf.keep_with_next = mantener_sig or None
    pf.keep_together = mantener_lineas or None


# --------------------------------------------------------------------------- #
# 3. Plantilla: estilos, numeración, ajustes
# --------------------------------------------------------------------------- #
def _rpr_xml(negrita=True, cursiva=False, tam=24) -> str:
    return (f'<w:rFonts w:ascii="{FUENTE}" w:hAnsi="{FUENTE}" w:cs="{FUENTE}" w:eastAsia="{FUENTE}"/>'
            + ("<w:b/><w:bCs/>" if negrita else "")
            + ("<w:i/><w:iCs/>" if cursiva else "")
            + f'<w:color w:val="000000"/><w:sz w:val="{tam}"/><w:szCs w:val="{tam}"/>')


def definir_estilos(doc, ancho_texto: int) -> None:
    """Redefine Heading 1-3 (un solo esquema) y crea los estilos de la tabla de contenido."""
    estilos = doc.styles.element

    def reemplazar(style_id: str, xml: str):
        for e in estilos.findall(qn("w:style")):
            if e.get(qn("w:styleId")) == style_id:
                estilos.remove(e)
        estilos.append(parse_xml(xml))

    ppr_base = '<w:keepNext/><w:keepLines/>'
    reemplazar("Heading1", f'''<w:style {W} w:type="paragraph" w:styleId="Heading1">
      <w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
      <w:pPr>{ppr_base}<w:pageBreakBefore/><w:numPr><w:numId w:val="{NUM_TITULOS}"/></w:numPr>
        <w:spacing w:before="0" w:after="240" w:line="360" w:lineRule="auto"/>
        <w:ind w:left="0" w:firstLine="0"/><w:jc w:val="center"/><w:outlineLvl w:val="0"/></w:pPr>
      <w:rPr>{_rpr_xml(True, False)}</w:rPr></w:style>''')
    reemplazar("Heading2", f'''<w:style {W} w:type="paragraph" w:styleId="Heading2">
      <w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
      <w:pPr>{ppr_base}<w:numPr><w:ilvl w:val="1"/><w:numId w:val="{NUM_TITULOS}"/></w:numPr>
        <w:spacing w:before="240" w:after="120" w:line="360" w:lineRule="auto"/>
        <w:ind w:left="680" w:hanging="680"/><w:jc w:val="left"/><w:outlineLvl w:val="1"/></w:pPr>
      <w:rPr>{_rpr_xml(True, False)}</w:rPr></w:style>''')
    reemplazar("Heading3", f'''<w:style {W} w:type="paragraph" w:styleId="Heading3">
      <w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
      <w:pPr>{ppr_base}
        <w:spacing w:before="200" w:after="100" w:line="360" w:lineRule="auto"/>
        <w:ind w:left="0" w:firstLine="0"/><w:jc w:val="left"/><w:outlineLvl w:val="2"/></w:pPr>
      <w:rPr>{_rpr_xml(True, True)}</w:rPr></w:style>''')
    # Tabla de contenido: toc 1..3 (nombres reconocidos por Word)
    for nivel, sangria, negrita in ((1, 0, True), (2, 284, False), (3, 567, False)):
        reemplazar(f"TOC{nivel}", f'''<w:style {W} w:type="paragraph" w:styleId="TOC{nivel}">
          <w:name w:val="toc {nivel}"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:uiPriority w:val="39"/>
          <w:pPr><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{ancho_texto}"/></w:tabs>
            <w:spacing w:before="{80 if nivel == 1 else 0}" w:after="0" w:line="276" w:lineRule="auto"/>
            <w:ind w:left="{sangria}" w:right="567"/></w:pPr>
          <w:rPr>{_rpr_xml(negrita, False, 24 if nivel == 1 else 22)}</w:rPr></w:style>''')
    # Tipografía por defecto: Times New Roman (la portada ya la declara de forma explícita)
    rpr_def = estilos.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
    if rpr_def.find(qn("w:rFonts")) is None:
        rf = parse_xml(f'<w:rFonts {W} w:ascii="{FUENTE}" w:hAnsi="{FUENTE}" w:cs="{FUENTE}" w:eastAsia="{FUENTE}"/>')
        rpr_def.insert(0, rf)


def _nivel_num(ilvl, fmt, texto, sangria_izq, colgante, suf="tab", pstyle=None, negrita=False,
               fuente_marca=None, inicio=1) -> str:
    ps = f'<w:pStyle w:val="{pstyle}"/>' if pstyle else ""
    rpr = ""
    if negrita or fuente_marca:
        rpr = "<w:rPr>" + (f'<w:rFonts w:ascii="{fuente_marca}" w:hAnsi="{fuente_marca}" w:cs="{fuente_marca}"/>' if fuente_marca else "") \
              + ("<w:b/><w:bCs/>" if negrita else "") + "</w:rPr>"
    ind = (f'<w:ind w:left="{sangria_izq}" w:hanging="{colgante}"/>' if colgante
           else f'<w:ind w:left="{sangria_izq}" w:firstLine="0"/>')
    return (f'<w:lvl w:ilvl="{ilvl}"><w:start w:val="{inicio}"/><w:numFmt w:val="{fmt}"/>{ps}'
            f'<w:suff w:val="{suf}"/><w:lvlText w:val="{texto}"/><w:lvlJc w:val="left"/>'
            f'<w:pPr>{ind}</w:pPr>{rpr}</w:lvl>')


def definir_numeracion(doc) -> None:
    """
    Agrega a numbering.xml: títulos (capítulo/sección), anexos, viñetas y lista
    numerada. Los niveles 0 y 1 de títulos quedan vinculados a Heading 1 y 2.
    """
    numeracion = doc.part.numbering_part.element

    def abstracta(id_, niveles: str, tipo="multilevel"):
        return parse_xml(f'<w:abstractNum {W} w:abstractNumId="{id_}"><w:multiLevelType w:val="{tipo}"/>{niveles}</w:abstractNum>')

    def relleno(desde: int) -> str:
        """Niveles 2..8 sin uso, para que la lista multinivel quede completa."""
        return "".join(_nivel_num(k, "decimal", ".".join(f"%{j + 1}" for j in range(k + 1)),
                                  720 + 360 * k, 360) for k in range(desde, 9))

    titulos = _nivel_num(0, "decimal", "CAPÍTULO %1:", 0, 0, "space", "Heading1", True) \
        + _nivel_num(1, "decimal", "%1.%2", 680, 680, "tab", "Heading2", True) + relleno(2)
    anexos = _nivel_num(0, "upperLetter", "Anexo %1.", 0, 0, "space", None, True) \
        + _nivel_num(1, "decimal", "%1.%2", 680, 680, "tab", None, True) + relleno(2)
    vinetas = _nivel_num(0, "bullet", "•", 720, 360, "tab", fuente_marca=FUENTE) \
        + _nivel_num(1, "bullet", "–", 1134, 284, "tab", fuente_marca=FUENTE) \
        + "".join(_nivel_num(k, "bullet", "•", 720 + 360 * k, 360, "tab", fuente_marca=FUENTE) for k in range(2, 9))
    numerada = _nivel_num(0, "decimal", "%1.", 709, 425, "tab") \
        + "".join(_nivel_num(k, "decimal", "%" + str(k + 1) + ".", 709 + 360 * k, 360) for k in range(1, 9))

    nuevas = [abstracta(NUM_TITULOS, titulos), abstracta(NUM_ANEXOS, anexos),
              abstracta(NUM_VINETAS, vinetas, "hybridMultilevel"), abstracta(ABS_NUMERADA, numerada, "hybridMultilevel")]
    primera_num = numeracion.find(qn("w:num"))
    for a in nuevas:
        if primera_num is not None:
            primera_num.addprevious(a)
        else:
            numeracion.append(a)
    for num_id, abs_id in ((NUM_TITULOS, NUM_TITULOS), (NUM_ANEXOS, NUM_ANEXOS), (NUM_VINETAS, NUM_VINETAS)):
        numeracion.append(parse_xml(f'<w:num {W} w:numId="{num_id}"><w:abstractNumId w:val="{abs_id}"/></w:num>'))


class ContadorListas:
    """Crea un w:num nuevo (con reinicio) por cada lista numerada del markdown."""

    def __init__(self, doc):
        self.numeracion = doc.part.numbering_part.element
        self.siguiente = PRIMER_NUM_LISTA

    def nueva(self, inicio: int) -> int:
        nid = self.siguiente
        self.siguiente += 1
        self.numeracion.append(parse_xml(
            f'<w:num {W} w:numId="{nid}"><w:abstractNumId w:val="{ABS_NUMERADA}"/>'
            f'<w:lvlOverride w:ilvl="0"><w:startOverride w:val="{inicio}"/></w:lvlOverride></w:num>'))
        return nid


def actualizar_campos_al_abrir(doc) -> None:
    """Pide a Word actualizar campos (tabla de contenido) al abrir el archivo."""
    st = doc.settings.element
    if st.find(qn("w:updateFields")) is None:
        uf = parse_xml(f'<w:updateFields {W} w:val="true"/>')
        compat = st.find(qn("w:compat"))
        if compat is not None:
            compat.addprevious(uf)
        else:
            st.append(uf)


def recortar_a_portada(doc) -> int:
    """
    Elimina todo lo posterior al salto de sección que cierra la portada y devuelve
    el número de párrafos de la portada. Deja intacta la sectPr final (márgenes del cuerpo).
    """
    cuerpo = doc.element.body
    hijos = list(cuerpo)
    idx_portada = None
    for k, h in enumerate(hijos):
        if h.tag == qn("w:p") and h.find(qn("w:pPr")) is not None and h.find(qn("w:pPr")).find(qn("w:sectPr")) is not None:
            idx_portada = k
            break
    if idx_portada is None:
        raise RuntimeError("No se encontró el salto de sección de la portada en la plantilla")
    for h in hijos[idx_portada + 1:]:
        if h.tag != qn("w:sectPr"):
            cuerpo.remove(h)
    return idx_portada + 1


def sanear_xml_portada(doc) -> None:
    """
    Corrige dos valores que el esquema OOXML rechaza en la portada heredada (export de Google Docs):
    interlineados decimales (p. ej. 410,904...) y márgenes sin el atributo 'gutter'. No cambian el aspecto.
    """
    for sp in doc.element.body.iter(qn("w:spacing")):
        for att in ("line", "before", "after"):
            v = sp.get(qn(f"w:{att}"))
            if v is not None and not re.fullmatch(r"-?\d+", v):
                sp.set(qn(f"w:{att}"), str(int(round(float(v)))))
    for pm in doc.element.body.iter(qn("w:pgMar")):
        if pm.get(qn("w:gutter")) is None:
            pm.set(qn("w:gutter"), "0")


def configurar_cuerpo(doc) -> int:
    """Ajusta la sección del cuerpo (margen inferior sensato, numeración y pie con número de página)."""
    sec = doc.sections[-1]
    # El original traía 280 twips (0,5 cm) de margen inferior, un residuo de la conversión; con pie de
    # página con número hace falta un margen normal. Los demás márgenes se conservan.
    sec.bottom_margin = Twips(1304)
    sec.footer_distance = Twips(567)
    sectpr = sec._sectPr
    pg = sectpr.find(qn("w:pgNumType"))
    if pg is None:
        pg = OxmlElement("w:pgNumType")
        sectpr.append(pg)
    pg.set(qn("w:start"), "1")
    pie = sec.footer
    pie.is_linked_to_previous = False
    par = pie.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for tipo, instr in (("begin", None), (None, " PAGE "), ("end", None)):
        r = par.add_run()
        poner_fuente(r, 10)
        if tipo:
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), tipo)
            r._r.append(fc)
        else:
            it = OxmlElement("w:instrText")
            it.set(qn("xml:space"), "preserve")
            it.text = instr
            r._r.append(it)
    return int(sec.page_width.twips - sec.left_margin.twips - sec.right_margin.twips)


# --------------------------------------------------------------------------- #
# 4. Construcción de elementos
# --------------------------------------------------------------------------- #
def poner_numpr(par, num_id: int, ilvl: int | None = None) -> None:
    ppr = par._p.get_or_add_pPr()
    numpr = ppr.get_or_add_numPr()
    if ilvl is not None:
        numpr.get_or_add_ilvl().val = ilvl
    numpr.get_or_add_numId().val = num_id


def agregar_titulo(doc, b: dict) -> None:
    nivel = b["nivel"]
    par = doc.add_paragraph(style=f"Heading {nivel}")
    par.add_run(b["titulo"])
    # Fuente, negrita/cursiva y espaciado los da el estilo (un solo esquema)
    modo = b["modo"]
    if modo == "sin_numero":
        poner_numpr(par, 0)               # anula la numeración vinculada al estilo
    elif modo == "anexo":
        poner_numpr(par, NUM_ANEXOS, 0)
    elif modo == "sec_anexo":
        poner_numpr(par, NUM_ANEXOS, 1)
    # cap y sec: numeración heredada del estilo; sub: sin numeración


def agregar_parrafo(doc, texto: str, **kw) -> None:
    par = doc.add_paragraph()
    formato(par, WD_ALIGN_PARAGRAPH.JUSTIFY, antes=0, despues=8, **kw)
    agregar_texto(par, texto)


def agregar_item(doc, b: dict, listas: dict, contador: ContadorListas, bosquejo: bool) -> None:
    par = doc.add_paragraph()
    if bosquejo:  # el bosquejo es un esquema: líneas sangradas sin viñeta
        formato(par, WD_ALIGN_PARAGRAPH.LEFT, 0, 0, 1.5, izq=720)
        agregar_texto(par, b["texto"])
        return
    formato(par, WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 3, 1.5)
    if b["nivel"] == 1 or not b["numerada"]:
        if b["nivel"] == 0:
            listas["activa"] = None   # una viñeta de primer nivel cierra la lista numerada previa
        poner_numpr(par, NUM_VINETAS, b["nivel"])
    else:
        if listas.get("activa") is None:
            listas["activa"] = contador.nueva(b["numero"])
        poner_numpr(par, listas["activa"], 0)
    agregar_texto(par, b["texto"])


def ancho_columnas(encabezado: list[str], filas: list[list[str]], total: int) -> list[int]:
    """Reparte el ancho útil en proporción al contenido de cada columna (con mínimos)."""
    ncol = len(encabezado)
    pesos = []
    for c in range(ncol):
        textos = [encabezado[c]] + [f[c] for f in filas]
        limpios = [re.sub(r"[*`]", "", t) for t in textos]
        palabra_larga = max((len(w) for t in limpios for w in t.split()), default=1)
        media = sum(len(t) for t in limpios) / len(limpios)
        pesos.append(max(palabra_larga * 1.15, min(media, 40), 4))
    suma = sum(pesos)
    minimo = 620
    anchos = [max(minimo, int(total * p / suma)) for p in pesos]
    exceso = sum(anchos) - total
    anchos[anchos.index(max(anchos))] -= exceso
    return anchos


RE_NUMERICO = re.compile(r"^[\d\s.,%−\-–+±≈<>≥≤()/:*]+$")


def _borde(celda, lado: str, grosor: int = 8) -> None:
    tcpr = celda._tc.get_or_add_tcPr()
    b = tcpr.find(qn("w:tcBorders"))
    if b is None:
        b = OxmlElement("w:tcBorders")
        # tcBorders va después de tcW/gridSpan/vMerge y antes de shd/vAlign
        sig = tcpr.find(qn("w:vAlign"))
        if sig is not None:
            sig.addprevious(b)
        else:
            tcpr.append(b)
    e = OxmlElement(f"w:{lado}")
    e.set(qn("w:val"), "single")
    e.set(qn("w:sz"), str(grosor))
    e.set(qn("w:space"), "0")
    e.set(qn("w:color"), "000000")
    b.append(e)


def agregar_tabla_apa(doc, b: dict, ancho_total: int) -> None:
    """Tabla APA 7: 'Tabla N' en negrita, título en cursiva, tres líneas horizontales y nota."""
    # Rótulo y título (arriba, alineados a la izquierda, sin separarse de la tabla)
    p1 = doc.add_paragraph()
    formato(p1, WD_ALIGN_PARAGRAPH.LEFT, 6, 0, 1.0, mantener_sig=True)
    agregar_texto(p1, b["etiqueta"], 12, negrita=True)
    p2 = doc.add_paragraph()
    formato(p2, WD_ALIGN_PARAGRAPH.LEFT, 0, 6, 1.0, mantener_sig=True)
    agregar_texto(p2, b["titulo"], 12, cursiva=True)

    enc, filas = b["encabezado"], b["filas"]
    ncol, nfil = len(enc), len(filas) + 1
    tam = 10 if ncol <= 5 else 9
    tabla = doc.add_table(rows=nfil, cols=ncol)
    tabla.autofit = False
    tblpr = tabla._tbl.tblPr
    for tag in ("w:tblStyle", "w:tblW", "w:tblLayout", "w:tblCellMar", "w:tblLook"):
        e = tblpr.find(qn(tag))
        if e is not None:
            tblpr.remove(e)
    tblpr.append(parse_xml(f'<w:tblW {W} w:w="{ancho_total}" w:type="dxa"/>'))
    tblpr.append(parse_xml(f'<w:tblLayout {W} w:type="fixed"/>'))
    tblpr.append(parse_xml(f'<w:tblCellMar {W}><w:top w:w="40" w:type="dxa"/><w:left w:w="70" w:type="dxa"/>'
                           f'<w:bottom w:w="40" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar>'))
    anchos = ancho_columnas(enc, filas, ancho_total)
    for k, gc in enumerate(tabla._tbl.tblGrid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(anchos[k]))
    # Alineación por columna: numérica -> centrada, texto -> izquierda
    alin = []
    for c in range(ncol):
        vals = [f[c] for f in filas if f[c].strip()]
        num = bool(vals) and all(RE_NUMERICO.match(re.sub(r"[*`]", "", v)) for v in vals) and c > 0
        alin.append(WD_ALIGN_PARAGRAPH.CENTER if num else WD_ALIGN_PARAGRAPH.LEFT)
    proteger = nfil <= 12  # tablas cortas: no partirlas entre páginas
    todas = [enc] + filas
    for r, datos in enumerate(todas):
        fila = tabla.rows[r]
        trpr = fila._tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:cantSplit"))
        if r == 0:
            trpr.append(OxmlElement("w:tblHeader"))
        for c, txt in enumerate(datos):
            cel = fila.cells[c]
            cel.width = Twips(anchos[c])
            par = cel.paragraphs[0]
            sig = proteger and r < nfil - 1
            formato(par, alin[c], 0, 0, 1.0, mantener_sig=sig, mantener_lineas=True)
            agregar_texto(par, txt, tam, negrita=(r == 0))
            if r == 0:
                _borde(cel, "top")
                _borde(cel, "bottom")
            if r == nfil - 1:
                _borde(cel, "bottom")
            vl = OxmlElement("w:vAlign")
            vl.set(qn("w:val"), "bottom" if r == 0 else "top")
            cel._tc.get_or_add_tcPr().append(vl)
    # Nota debajo de la tabla (o un espacio si no la tiene)
    if b["nota"]:
        pn = doc.add_paragraph()
        formato(pn, WD_ALIGN_PARAGRAPH.JUSTIFY, 4, 12, 1.0, mantener_lineas=True)
        agregar_texto(pn, b["nota"], 10)
    else:
        pe = doc.add_paragraph()
        formato(pe, WD_ALIGN_PARAGRAPH.LEFT, 0, 0, 1.0)
        poner_fuente(pe.add_run(""), 8)


def agregar_figura(doc, b: dict, imagenes: list[dict]) -> None:
    ruta = RAIZ / Path(b["ruta"])
    if not ruta.exists():
        raise FileNotFoundError(f"No existe la imagen de {b['etiqueta']}: {ruta}")
    img = ImagenDocx.from_file(str(ruta))
    ancho = Cm(FIG_ANCHO_MAX_CM)
    alto = int(ancho * img.px_height / img.px_width)
    if alto > Cm(FIG_ALTO_MAX_CM):
        alto = Cm(FIG_ALTO_MAX_CM)
        ancho = int(alto * img.px_width / img.px_height)
    par = doc.add_paragraph()
    formato(par, WD_ALIGN_PARAGRAPH.CENTER, 6, 4, 1.0, mantener_sig=True)
    forma = par.add_run().add_picture(str(ruta), width=ancho)
    descr = re.sub(r"[*`]", "", b["pie"]).split(" Nota.")[0]
    forma._inline.docPr.set("descr", f'{b["etiqueta"]}. {descr}'[:250])
    imagenes.append({"etiqueta": b["etiqueta"], "ruta": ruta})
    # Pie APA 7: 'Figura N.' en negrita + descripción + 'Nota.' en cursiva
    pie = doc.add_paragraph()
    formato(pie, WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 12, 1.0, mantener_lineas=True)
    agregar_texto(pie, f'**{b["etiqueta"]}.** {b["pie"]}', 10)


def agregar_referencia(doc, texto: str) -> None:
    """Referencia con sangría francesa de 1,27 cm (720 twips)."""
    par = doc.add_paragraph()
    formato(par, WD_ALIGN_PARAGRAPH.LEFT, 0, 6, 1.5, izq=720, primera=-720)
    agregar_texto(par, texto)


def clave_alfabetica(t: str) -> str:
    s = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]", "", s)


def agregar_toc(doc, titulos: list[dict], ancho_texto: int) -> None:
    """Título 'Tabla de contenido' + campo TOC con entradas provisionales (sin números de página)."""
    t = doc.add_paragraph()
    formato(t, WD_ALIGN_PARAGRAPH.CENTER, 0, 12, 1.5)
    agregar_texto(t, "TABLA DE CONTENIDO", 12, negrita=True)

    entradas = [b for b in titulos if b["nivel"] <= 3]
    for k, b in enumerate(entradas):
        etiq = (b["etiqueta"] + " ") if b["etiqueta"] else ""
        xml = f'<w:p {W}><w:pPr><w:pStyle w:val="TOC{b["nivel"]}"/></w:pPr>'
        if k == 0:
            xml += ('<w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r>'
                    '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
                    '<w:r><w:fldChar w:fldCharType="separate"/></w:r>')
        texto = (etiq + b["titulo"]).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        xml += f'<w:r><w:t xml:space="preserve">{texto}</w:t></w:r>'
        if k == len(entradas) - 1:
            xml += '<w:r><w:fldChar w:fldCharType="end"/></w:r>'
        xml += "</w:p>"
        # Insertar antes de la sectPr final
        doc.element.body.insert(len(doc.element.body) - 1, parse_xml(xml))
    # Nota para el autor, fuera del documento visible: se explica en el informe


# --------------------------------------------------------------------------- #
# 5. Construcción del documento
# --------------------------------------------------------------------------- #
def construir(salida: Path) -> dict:
    # 5.1 Leer y analizar todos los markdown
    todos: list[dict] = []
    for nombre in ARCHIVOS:
        bl = parsear(DIR_BORRADOR / nombre)
        etiquetar_titulos(bl)
        for b in bl:
            b["archivo"] = nombre
        todos.extend(bl)
    titulos = [b for b in todos if b["tipo"] == "titulo"]

    # 5.2 Abrir la plantilla (solo lectura; se guarda con otro nombre)
    doc = Document(str(PLANTILLA))
    n_portada = recortar_a_portada(doc)
    sanear_xml_portada(doc)
    ancho_texto = configurar_cuerpo(doc)
    definir_estilos(doc, ancho_texto)
    definir_numeracion(doc)
    actualizar_campos_al_abrir(doc)
    contador = ContadorListas(doc)

    # 5.3 Tabla de contenido tras la portada
    agregar_toc(doc, titulos, ancho_texto)

    # 5.4 Contenido
    imagenes: list[dict] = []
    listas = {"activa": None}
    en_bosquejo = False
    en_referencias = False
    refs: list[str] = []

    def vaciar_refs():
        nonlocal refs
        if refs:
            orden = sorted(refs, key=clave_alfabetica)  # orden alfabético APA
            for r in orden:
                agregar_referencia(doc, r)
            refs = []

    for b in todos:
        t = b["tipo"]
        if t != "item":
            listas["activa"] = None
        if t == "titulo":
            vaciar_refs()
            if b["nivel"] == 1:
                en_bosquejo = b["titulo"].startswith("Bosquejo")
                en_referencias = b["titulo"].startswith("Referencias")
            agregar_titulo(doc, b)
        elif t == "parrafo":
            if en_referencias:
                refs.append(b["texto"])
            else:
                par = doc.add_paragraph()
                if en_bosquejo:
                    formato(par, WD_ALIGN_PARAGRAPH.LEFT, 8, 0, 1.5, mantener_sig=True)
                else:
                    formato(par, WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 8, 1.5)
                agregar_texto(par, b["texto"])
        elif t == "item":
            agregar_item(doc, b, listas, contador, en_bosquejo)
        elif t == "tabla":
            agregar_tabla_apa(doc, b, ancho_texto)
        elif t == "figura":
            agregar_figura(doc, b, imagenes)
        else:
            raise ErrorMarkdown(f"Bloque inesperado: {t} ({b.get('archivo')})")
    vaciar_refs()

    # 5.5 Propiedades y guardado
    doc.core_properties.title = "Anteproyecto de titulación, 4ta versión"
    doc.core_properties.author = ""
    doc.core_properties.last_modified_by = ""
    salida.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(salida))
    # Quitar entradas de carpeta del ZIP (Word las rechaza a veces al abrir desde la nube)
    _limpiar_zip(salida)
    return {"bloques": todos, "titulos": titulos, "imagenes": imagenes, "n_portada": n_portada}


def _limpiar_zip(ruta: Path) -> None:
    tmp = ruta.with_suffix(".tmp")
    with zipfile.ZipFile(ruta) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for it in zin.infolist():
            if it.filename.endswith("/"):
                continue
            zout.writestr(it, zin.read(it.filename))
    tmp.replace(ruta)


# --------------------------------------------------------------------------- #
# 6. Verificación del .docx generado
# --------------------------------------------------------------------------- #
def verificar(ruta: Path) -> bool:
    """Reabre el .docx y contrasta conteos y cadenas contra los markdown."""
    ok_global = True

    def chequeo(nombre: str, cumple: bool, detalle: str = "") -> None:
        nonlocal ok_global
        ok_global &= bool(cumple)
        print(f'[{"OK " if cumple else "FALLA"}] {nombre}' + (f" -> {detalle}" if detalle else ""))

    # Esperado desde los markdown (análisis independiente por expresiones regulares)
    esp_h = {1: 0, 2: 0, 3: 0}
    esp_tablas = esp_figs = 0
    esp_refs = []
    texto_fuente_reports = 0
    for nombre in ARCHIVOS:
        lineas = leer_md(DIR_BORRADOR / nombre)
        sin_com = re.sub(r"<!--.*?-->", "", "\n".join(lineas), flags=re.S)
        for ln in sin_com.split("\n"):
            m = re.match(r"^(#{1,3}) ", ln)
            if m:
                esp_h[len(m.group(1))] += 1
        esp_tablas += sum(1 for ln in lineas if RE_SEP_TABLA.match(ln.strip()))
        esp_figs += sum(1 for ln in lineas if RE_COMENTARIO_FIG.match(ln.strip()))
        texto_fuente_reports += sin_com.count("reports/")
        if nombre.startswith("referencias"):
            esp_refs = [ln for ln in sin_com.split("\n")[1:] if ln.strip() and not ln.startswith("#")]

    doc = Document(str(ruta))
    cuerpo = doc.element.body
    ns = {"w": NS_W}
    # recorrido del cuerpo en orden
    secciones: list[dict] = []   # una por Heading 1
    actual = {"titulo": "(portada/índice)", "tablas": 0, "figuras": 0}
    secciones.append(actual)
    cnt_h = {1: 0, 2: 0, 3: 0}
    textos: list[str] = []
    refs_doc: list[str] = []
    en_ref = False
    etiquetas_doc: list[tuple[int, str]] = []
    n_toc_campos = 0
    # contadores para simular la numeración automática
    c_cap = c_sec = 0
    c_anx = c_sec_anx = 0
    estilo_nombre = {s.style_id: s.name for s in doc.styles}

    for el in cuerpo:
        if el.tag == qn("w:p"):
            pst = el.find("w:pPr/w:pStyle", ns)
            sid = pst.get(qn("w:val")) if pst is not None else None
            txt = "".join(t.text or "" for t in el.iter(qn("w:t")))
            textos.append(txt)
            if "TOC \\o" in "".join(i.text or "" for i in el.iter(qn("w:instrText"))):
                n_toc_campos += 1
            if sid in ("Heading1", "Heading2", "Heading3"):
                nv = int(sid[-1])
                cnt_h[nv] += 1
                numid = el.find("w:pPr/w:numPr/w:numId", ns)
                ilvl = el.find("w:pPr/w:numPr/w:ilvl", ns)
                nid = int(numid.get(qn("w:val"))) if numid is not None else None
                etiqueta = ""
                if nv == 1:
                    if nid == 0:
                        etiqueta = ""
                    elif nid == NUM_ANEXOS:
                        c_anx += 1
                        c_sec_anx = 0
                        etiqueta = f"Anexo {chr(64 + c_anx)}. "
                    else:
                        c_cap += 1
                        c_sec = 0
                        etiqueta = f"CAPÍTULO {c_cap}: "
                    actual = {"titulo": (etiqueta + txt).strip(), "tablas": 0, "figuras": 0}
                    secciones.append(actual)
                    en_ref = txt.startswith("Referencias")
                elif nv == 2:
                    if nid == NUM_ANEXOS:
                        c_sec_anx += 1
                        etiqueta = f"{chr(64 + c_anx)}.{c_sec_anx} "
                    else:
                        c_sec += 1
                        etiqueta = f"{c_cap}.{c_sec} "
                etiquetas_doc.append((nv, (etiqueta + txt).strip()))
            else:
                if en_ref and txt.strip():
                    ind = el.find("w:pPr/w:ind", ns)
                    refs_doc.append((txt, ind.get(qn("w:left")) if ind is not None else None,
                                     ind.get(qn("w:hanging")) if ind is not None else None))
            # figuras (imágenes en línea) dentro del párrafo
            actual["figuras"] += len(el.findall(".//wp:inline", {"wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"}))
        elif el.tag == qn("w:tbl"):
            actual["tablas"] += 1
            for p in el.iter(qn("w:p")):
                textos.append("".join(t.text or "" for t in p.iter(qn("w:t"))))

    # 6.1 Títulos
    chequeo("Títulos nivel 1", cnt_h[1] == esp_h[1], f"docx={cnt_h[1]} md={esp_h[1]}")
    chequeo("Títulos nivel 2", cnt_h[2] == esp_h[2], f"docx={cnt_h[2]} md={esp_h[2]}")
    chequeo("Títulos nivel 3", cnt_h[3] == esp_h[3], f"docx={cnt_h[3]} md={esp_h[3]}")
    # 6.2 Texto de títulos + número automático == encabezado original del markdown
    esperados = []
    for nombre in ARCHIVOS:
        for ln in leer_md(DIR_BORRADOR / nombre):
            m = re.match(r"^(#{1,3}) (.*)$", ln)
            if m:
                esperados.append((len(m.group(1)), re.sub(r"[*`]", "", m.group(2).strip())))
    chequeo("Texto y numeración automática de títulos = markdown", esperados == etiquetas_doc,
            "" if esperados == etiquetas_doc else f"primera diferencia: {next(((a, b) for a, b in zip(esperados, etiquetas_doc) if a != b), None)}")
    # 6.3 Tablas y figuras totales y por sección
    tot_t = sum(s["tablas"] for s in secciones)
    tot_f = sum(s["figuras"] for s in secciones)
    chequeo("Tablas totales", tot_t == esp_tablas, f"docx={tot_t} md={esp_tablas}")
    chequeo("Figuras totales", tot_f == esp_figs, f"docx={tot_f} md={esp_figs}")
    for s in secciones:
        for clave, (et, ef) in ESPERADOS.items():
            if s["titulo"].startswith(clave):
                chequeo(f'{clave}: tablas/figuras', (s["tablas"], s["figuras"]) == (et, ef),
                        f'docx=({s["tablas"]},{s["figuras"]}) esperado=({et},{ef})')
    print("      Detalle por sección:", [(s["titulo"][:22], s["tablas"], s["figuras"]) for s in secciones if s["tablas"] or s["figuras"]])
    # 6.4 Imágenes: hash de lo incrustado == archivos de origen
    z = zipfile.ZipFile(ruta)
    medios = {n: hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if n.startswith("word/media/")}
    figs_md = set()
    for nombre in ARCHIVOS:
        for ln in leer_md(DIR_BORRADOR / nombre):
            m = RE_COMENTARIO_FIG.match(ln.strip())
            if m:
                figs_md.add(m.group(1))
    faltan = [f for f in figs_md if not (RAIZ / f).exists()]
    hashes_origen = {hashlib.sha256((RAIZ / f).read_bytes()).hexdigest() for f in figs_md if (RAIZ / f).exists()}
    chequeo("Todas las imágenes referenciadas existen", not faltan, f"{len(figs_md)} rutas distintas; faltan={faltan}")
    incrustadas = {h for n, h in medios.items() if h in hashes_origen}
    chequeo("Imágenes incrustadas = archivos de origen", incrustadas == hashes_origen,
            f"incrustadas={len(incrustadas)} origen={len(hashes_origen)} (más la imagen de fondo de la portada)")
    # 6.5 Cadenas prohibidas
    todo = "\n".join(textos)
    for cad in ("[POR VERIFICAR]", "CIFRA PENDIENTE", "Trazabilidad de cifras", "<!--", "**", "|", "`", "-->"):
        chequeo(f'Sin la cadena {cad!r}', cad not in todo, f"apariciones={todo.count(cad)}")
    # 'reports/' solo se admite como ruta citada en el Anexo B (código en línea de la fuente)
    n_rep = todo.count("reports/")
    chequeo("'reports/' solo donde la fuente lo cita (Anexo B)", n_rep == texto_fuente_reports,
            f"docx={n_rep} fuente={texto_fuente_reports} (rutas de archivos citadas en el Anexo B)")
    chequeo("Sin asteriscos sueltos de markdown", "*" not in todo, f"apariciones={todo.count('*')}")
    # 6.6 Referencias: cantidad, orden alfabético y sangría francesa 1,27 cm (720 twips)
    claves = [clave_alfabetica(r[0]) for r in refs_doc]
    chequeo("Referencias: cantidad", len(refs_doc) == len(esp_refs), f"docx={len(refs_doc)} md={len(esp_refs)}")
    chequeo("Referencias: orden alfabético", claves == sorted(claves))
    chequeo("Referencias: sangría francesa 1,27 cm", all(r[1] == "720" and r[2] == "720" for r in refs_doc))
    # 6.7 Estilos, TOC, anexos en página nueva, portada y pie
    h1 = next(e for e in doc.styles.element.findall(qn("w:style")) if e.get(qn("w:styleId")) == "Heading1")
    chequeo("Heading 1 con salto de página previo (capítulos, referencias, anexos)", h1.find("w:pPr/w:pageBreakBefore", ns) is not None)
    chequeo("Campo TOC presente", n_toc_campos == 1)
    chequeo("updateFields activo", doc.settings.element.find(qn("w:updateFields")) is not None)
    orig = Document(str(PLANTILLA))
    p_orig = [p.text for p in orig.paragraphs[:27]]
    p_new = [p.text for p in doc.paragraphs[:27]]
    chequeo("Portada idéntica a la 3ra versión", p_orig == p_new)
    chequeo("Imagen de fondo de la portada conservada", any(h not in hashes_origen for h in medios.values()))
    estilos_usados = {p.style.name for p in doc.paragraphs[27:]}
    print("      Estilos de párrafo usados en el cuerpo:", sorted(estilos_usados))
    chequeo("Pie de página con campo PAGE", "PAGE" in "".join(i.text or "" for i in doc.sections[-1].footer._element.iter(qn("w:instrText"))))
    print("\nRESULTADO:", "TODO OK" if ok_global else "HAY FALLAS")
    return ok_global


# --------------------------------------------------------------------------- #
def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Construye el .docx de la 4ta versión del anteproyecto.")
    ap.add_argument("--solo-verificar", action="store_true", help="no regenera; solo verifica el .docx existente")
    ap.add_argument("--salida", type=Path, default=SALIDA)
    args = ap.parse_args()
    if not args.solo_verificar:
        info = construir(args.salida)
        print(f"Generado: {args.salida}")
        print(f"Bloques: {len(info['bloques'])} | títulos: {len(info['titulos'])} | figuras: {len(info['imagenes'])}")
    return 0 if verificar(args.salida) else 1


if __name__ == "__main__":
    sys.exit(main())
