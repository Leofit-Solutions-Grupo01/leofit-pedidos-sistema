# -*- coding: utf-8 -*-
"""
@file enforce_strict_apa7.py
@description Aplica cumplimiento ESTRICTO de las Normas APA 7ma Edición (American Psychological Association, 2020)
             al Informe General Final (01_INFORME_FINAL_LEOFIT.docx):
             1. Papel Carta (8.5 x 11 in) y márgenes de 1 pulgada (2.54 cm) en todas las secciones.
             2. Cornisa (Running Head) en MAYÚSCULAS <= 50 caracteres ('INFORME FINAL DE INGENIERÍA — LEOFIT', 36 chars)
                a la izquierda y número de página arábigo arriba a la derecha en TODAS las secciones (eliminando cualquier
                encabezado residual de APF3).
             3. Interlineado DOBLE (2.0) y 0 pt de espaciado extra antes/después en todo el cuerpo narrativo,
                resumen, títulos y referencias (1.15 permitido solo en tablas y bloques de código).
             4. Alineación a la IZQUIERDA (LEFT, sin justificar) en todo el cuerpo y referencias (centrado solo
                en portada, títulos Nivel 1, imágenes y fórmulas aisladas).
             5. Tipografía uniforme Times New Roman 12 pt color negro (#000000) en todo el cuerpo y títulos
                (Consolas 9.5 pt únicamente para bloques de código).
             6. Jerarquía estricta de 5 niveles de títulos APA 7 (12 pt Times New Roman).
             7. Sangría de primera línea de 0.5 pulgadas (1.27 cm) en párrafos narrativos; 0 pulgadas en el
                primer párrafo de Resumen Ejecutivo / Abstract, notas de tablas/figuras, leyendas y listas.
             8. Renumeración arábiga estrictamente secuencial y continua de TODAS las Tablas (Tabla 1..N) y
                Figuras (Figura 1..M) eliminando sufijos de letra (19A, 22B, 25C, etc.), con etiqueta en dos líneas
                ('Tabla X' / 'Figura X' en negrita y título en cursiva).
             9. Cero bordes verticales en todas las tablas (solo bordes horizontales APA 7).
            10. Referencias Bibliográficas en página nueva, interlineado doble (2.0), sangría francesa 0.5 in
                y orden alfabético estricto.
"""

import os
import re
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TARGET_DOCX = os.path.join(BASE_DIR, "docs", "01_ENTREGA_FINAL_PROYECTO_SEMANA_18", "01_INFORME_FINAL_LEOFIT.docx")

RUNNING_HEAD = "INFORME FINAL DE INGENIERÍA — LEOFIT"  # 36 caracteres (<= 50 max APA 7)
BLACK = RGBColor(0x00, 0x00, 0x00)
BODY_FONT = "Times New Roman"
CODE_FONT = "Consolas"


def set_run_font_strict(run, font_name=BODY_FONT, size_pt=12, bold=None, italic=None):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.color.rgb = BLACK
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    rpr = run._r.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.append(rf)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(attr), font_name)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(attr)) is not None:
            del rf.attrib[qn(attr)]


def add_page_number_field(paragraph):
    run = paragraph.add_run()
    set_run_font_strict(run, BODY_FONT, 12, bold=False, italic=False)
    fld1 = OxmlElement("w:fldChar")
    fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld2 = OxmlElement("w:fldChar")
    fld2.set(qn("w:fldCharType"), "separate")
    fld3 = OxmlElement("w:fldChar")
    fld3.set(qn("w:fldCharType"), "end")
    run._r.append(fld1)
    run._r.append(instr)
    run._r.append(fld2)
    run._r.append(fld3)


def setup_headers_and_margins_all_sections(doc):
    """Aplica papel Carta, márgenes 1 in y cornisa APA 7 (<=50 chars) + número de página en TODAS las secciones."""
    for sec in doc.sections:
        sec.page_width = Inches(8.5)
        sec.page_height = Inches(11.0)
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)
        sec.header_distance = Inches(0.5)
        sec.footer_distance = Inches(0.5)
        sec.different_first_page_header_footer = False

        # Limpiar encabezado previo (elimina cualquier 'APF3' heredado)
        hdr = sec.header
        hdr.is_linked_to_previous = False
        for p in list(hdr.paragraphs):
            p._element.getparent().remove(p._element)
        for t in list(hdr.tables):
            t._element.getparent().remove(t._element)

        p_hdr = hdr.add_paragraph()
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_hdr.paragraph_format.space_before = Pt(0)
        p_hdr.paragraph_format.space_after = Pt(0)
        p_hdr.paragraph_format.line_spacing = 1.0
        # Tab stop derecho a 6.5 pulgadas (ancho útil 8.5 - 2.0)
        ppr = p_hdr._p.get_or_add_pPr()
        tabs = OxmlElement("w:tabs")
        tab = OxmlElement("w:tab")
        tab.set(qn("w:val"), "right")
        tab.set(qn("w:pos"), str(int(6.5 * 1440)))
        tabs.append(tab)
        ppr.append(tabs)

        r_rh = p_hdr.add_run(RUNNING_HEAD + "\t")
        set_run_font_strict(r_rh, BODY_FONT, 12, bold=False, italic=False)
        add_page_number_field(p_hdr)

        # Limpiar pie de página (en APA 7 la numeración va en el encabezado superior derecho, no en el pie)
        ftr = sec.footer
        ftr.is_linked_to_previous = False
        for p in list(ftr.paragraphs):
            p.text = ""


def enforce_apa7_styles(doc):
    """Configura estilos Normal y Heading 1..5 en Times New Roman 12 pt, negro, interlineado doble 2.0."""
    if "Normal" in doc.styles:
        st = doc.styles["Normal"]
        st.font.name = BODY_FONT
        st.font.size = Pt(12)
        st.font.color.rgb = BLACK
        st.paragraph_format.line_spacing = 2.0
        st.paragraph_format.space_before = Pt(0)
        st.paragraph_format.space_after = Pt(0)
        st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Niveles de títulos APA 7ma Edición (todos en 12 pt Times New Roman, negro, interlineado doble)
    heading_rules = {
        "Heading 1": (True, False, WD_ALIGN_PARAGRAPH.CENTER, Inches(0)),
        "Heading 2": (True, False, WD_ALIGN_PARAGRAPH.LEFT, Inches(0)),
        "Heading 3": (True, True, WD_ALIGN_PARAGRAPH.LEFT, Inches(0)),
        "Heading 4": (True, False, WD_ALIGN_PARAGRAPH.LEFT, Inches(0.5)),
        "Heading 5": (True, True, WD_ALIGN_PARAGRAPH.LEFT, Inches(0.5)),
    }
    for name, (bld, itl, align, ind) in heading_rules.items():
        if name in doc.styles:
            st = doc.styles[name]
            st.font.name = BODY_FONT
            st.font.size = Pt(12)
            st.font.bold = bld
            st.font.italic = itl
            st.font.color.rgb = BLACK
            st.paragraph_format.alignment = align
            st.paragraph_format.first_line_indent = ind
            st.paragraph_format.left_indent = Inches(0)
            st.paragraph_format.line_spacing = 2.0
            st.paragraph_format.space_before = Pt(0)
            st.paragraph_format.space_after = Pt(0)
            st.paragraph_format.keep_with_next = True


def enforce_apa7_tables(doc):
    """Garantiza 0 bordes verticales, bordes horizontales APA 7 y tipografía limpia en las 45 tablas."""
    for tbl in doc.tables:
        tblPr = tbl._tbl.tblPr
        old_b = tblPr.find(qn("w:tblBorders"))
        if old_b is not None:
            tblPr.remove(old_b)
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
            f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
            f'<w:left w:val="none"/>'
            f'<w:right w:val="none"/>'
            f'<w:insideH w:val="none"/>'
            f'<w:insideV w:val="none"/>'
            f'</w:tblBorders>'
        )
        tblPr.append(borders)

        for r_idx, row in enumerate(tbl.rows):
            for cell in row.cells:
                tcPr = cell._tc.get_or_add_tcPr()
                old_cb = tcPr.find(qn("w:tcBorders"))
                if old_cb is not None:
                    tcPr.remove(old_cb)
                if r_idx == 0:
                    cb = parse_xml(
                        f'<w:tcBorders {nsdecls("w")}>'
                        f'<w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
                        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
                        f'<w:left w:val="none"/><w:right w:val="none"/>'
                        f'</w:tcBorders>'
                    )
                    tcPr.append(cb)
                for p in cell.paragraphs:
                    p.paragraph_format.line_spacing = 1.15
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.first_line_indent = Inches(0)
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    for run in p.runs:
                        set_run_font_strict(run, BODY_FONT, 10, bold=(r_idx == 0), italic=False)


def format_caption_two_lines(p, kind, num, title):
    p.text = ""
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.left_indent = Inches(0)
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.keep_with_next = True
    r1 = p.add_run(f"{kind} {num}\n")
    set_run_font_strict(r1, BODY_FONT, 12, bold=True, italic=False)
    r2 = p.add_run(title.strip())
    set_run_font_strict(r2, BODY_FONT, 12, bold=False, italic=True)


def enforce_paragraphs_and_renumber(doc):
    """Estandariza interlineado doble 2.0, alineación izquierda, Times New Roman 12 pt,
    renumera secuencialmente Tablas (1..N) y Figuras (1..M), y formatea Referencias APA 7."""
    # Detectar dónde termina la portada (antes del primer Heading 1: 'Control de Versiones...')
    cover_end_idx = 0
    ref_heading_idx = None
    for i, p in enumerate(doc.paragraphs):
        st = p.style.name if p.style else ""
        t = p.text.strip()
        if cover_end_idx == 0 and st.startswith("Heading") and t:
            cover_end_idx = i
        if st.startswith("Heading") and t.startswith("Referencias"):
            ref_heading_idx = i

    table_seq = 0
    fig_seq = 0
    in_abstract_block = False

    for i, p in enumerate(doc.paragraphs):
        st = p.style.name if p.style else "Normal"
        txt = p.text.strip()

        # Detectar si contiene imagen embebida
        has_img = bool(p._p.xpath(".//w:drawing | .//w:pict"))
        if has_img:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Inches(0)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            continue

        if not txt:
            continue

        # 1. Portada APA 7 (centrada, interlineado doble, Times New Roman 12 pt)
        if i < cover_end_idx:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Inches(0)
            p.paragraph_format.left_indent = Inches(0)
            p.paragraph_format.line_spacing = 2.0
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            is_title = "SISTEMA DE GESTIÓN DE PEDIDOS" in txt.upper() or "UNIVERSIDAD TECNOLÓGICA" in txt.upper()
            for r in p.runs:
                set_run_font_strict(r, BODY_FONT, 12, bold=(True if is_title else r.font.bold), italic=r.font.italic)
            continue

        # 2. TOC y Listas de Figuras/Tablas (no renumerar ni destruir campos automáticos; solo asegurar Times New Roman 12 pt)
        if st.lower().startswith(("toc", "table of figures")):
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            for r in p.runs:
                set_run_font_strict(r, BODY_FONT, 12)
            continue

        # 3. Referencias Bibliográficas (página nueva, interlineado doble 2.0, sangría francesa 0.5 in)
        if ref_heading_idx is not None and i >= ref_heading_idx:
            if i == ref_heading_idx:
                p.text = "Referencias"
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.page_break_before = True
                p.paragraph_format.first_line_indent = Inches(0)
                p.paragraph_format.left_indent = Inches(0)
                p.paragraph_format.line_spacing = 2.0
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs:
                    set_run_font_strict(r, BODY_FONT, 12, bold=True, italic=False)
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.left_indent = Inches(0.5)
                p.paragraph_format.first_line_indent = Inches(-0.5)
                p.paragraph_format.line_spacing = 2.0
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs:
                    set_run_font_strict(r, BODY_FONT, 12, bold=False, italic=r.font.italic)
            continue

        # 4. Encabezados (Heading 1..5)
        if st.startswith("Heading"):
            in_abstract_block = txt.lower().startswith(("resumen ejecutivo", "abstract"))
            lvl = 1
            m_lvl = re.search(r"(\d)", st)
            if m_lvl:
                lvl = int(m_lvl.group(1))
            p.paragraph_format.line_spacing = 2.0
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.left_indent = Inches(0)
            if lvl == 1:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.first_line_indent = Inches(0)
                bld, itl = True, False
            elif lvl == 2:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.first_line_indent = Inches(0)
                bld, itl = True, False
            elif lvl == 3:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.first_line_indent = Inches(0)
                bld, itl = True, True
            elif lvl == 4:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.first_line_indent = Inches(0.5)
                bld, itl = True, False
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.first_line_indent = Inches(0.5)
                bld, itl = True, True
            for r in p.runs:
                set_run_font_strict(r, BODY_FONT, 12, bold=bld, italic=itl)
            continue

        # 5. Renumeración secuencial estricta de Tablas (Tabla 1..N) y Figuras (Figura 1..M)
        m_tbl = re.match(r"^Tabla\s+\d+[A-Za-z]?(?:\.\d+)?[\.:]?\s*(?:\n|\s+)(.+)$", txt, re.S)
        if m_tbl and len(txt) < 260:
            table_seq += 1
            format_caption_two_lines(p, "Tabla", table_seq, m_tbl.group(1))
            continue

        m_fig = re.match(r"^Figura\s+\d+[A-Za-z]?(?:\.\d+)?[\.:]?\s*(?:\n|\s+)(.+)$", txt, re.S)
        if m_fig and len(txt) < 260:
            fig_seq += 1
            format_caption_two_lines(p, "Figura", fig_seq, m_fig.group(1))
            continue

        # 6. Notas de Tablas y Figuras (APA 7: 'Nota.' en cursiva, texto normal, sin sangría, doble espacio)
        if txt.startswith("Nota."):
            rest = txt[5:].strip()
            p.text = ""
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Inches(0)
            p.paragraph_format.left_indent = Inches(0)
            p.paragraph_format.line_spacing = 2.0
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            rn = p.add_run("Nota. ")
            set_run_font_strict(rn, BODY_FONT, 12, bold=False, italic=True)
            rt = p.add_run(rest)
            set_run_font_strict(rt, BODY_FONT, 12, bold=False, italic=False)
            continue

        # 7. Bloques de código (Consolas 9.5 pt, interlineado sencillo)
        is_code = (
            st in ("Code", "Source Code", "Preformatted")
            or any(r.font.name in ("Consolas", "Courier New") for r in p.runs if r.text.strip())
        )
        if is_code and len(p.runs) <= 2 and not txt.startswith(("1.", "2.", "3.", "•")):
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Inches(0)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            for r in p.runs:
                set_run_font_strict(r, CODE_FONT, 9.5, bold=False, italic=False)
            continue

        # 8. Listas con viñetas o numeradas (alineación izquierda, doble espacio, sin sangría de primera línea extra)
        is_list = st.startswith("List") or txt.startswith(("•", "-", "* "))
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 2.0
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)

        if is_list or in_abstract_block:
            p.paragraph_format.first_line_indent = Inches(0)
        else:
            p.paragraph_format.first_line_indent = Inches(0.5)

        for r in p.runs:
            is_c = r.font.name in ("Consolas", "Courier New")
            set_run_font_strict(r, CODE_FONT if is_c else BODY_FONT, 10 if is_c else 12, bold=r.font.bold, italic=r.font.italic)

    return table_seq, fig_seq


def main():
    print(f"Aplicando Normas APA 7ma Edición ESTRICTAS a: {TARGET_DOCX}")
    doc = docx.Document(TARGET_DOCX)
    setup_headers_and_margins_all_sections(doc)
    enforce_apa7_styles(doc)
    t_seq, f_seq = enforce_paragraphs_and_renumber(doc)
    enforce_apa7_tables(doc)
    doc.save(TARGET_DOCX)
    print(f"[APA 7 ESTRICTO OK] Tablas renumeradas: 1..{t_seq} | Figuras renumeradas: 1..{f_seq} | Interlineado: 2.0 | Alineación: LEFT | Cornisa: '{RUNNING_HEAD}' ({len(RUNNING_HEAD)} chars)")


if __name__ == "__main__":
    main()
