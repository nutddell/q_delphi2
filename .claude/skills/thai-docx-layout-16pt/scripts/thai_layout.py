import re
from docx import Document
from docx.shared import Twips, Cm, Pt
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

FONT = "TH Sarabun New"
SIZE, TITLE_SIZE = 16, 20          # เนื้อหา/หัวข้อ 16 pt, ชื่อบท/บรรณานุกรม 20 pt
PAGE_W, PAGE_H = 11906, 16838
M_LEFT, M_TOP, M_RIGHT, M_BOTTOM = 2160, 2160, 1440, 1440
USABLE_W = PAGE_W - M_LEFT - M_RIGHT  # 8306
INDENT_CM = 1.0                     # ย่อหน้า 1 ซม.
HANG_CM = 1.5                       # บรรณานุกรมบรรทัดถัดไป 1.5 ซม.
ZWSP = ""
THAI = re.compile(r"[฀-๿]")

def _child(parent, tag):
    el = parent.find(qn(tag))
    if el is None:
        el = OxmlElement(tag)
        seq = getattr(parent, "_tag_seq", ())
        if tag in seq:
            parent.insert_element_before(el, *seq[seq.index(tag) + 1:])
        else:
            parent.append(el)
    return el

def thai_rpr(rPr, bold=None, size=SIZE):
    f = _child(rPr, "w:rFonts")
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        f.set(qn(a), FONT)
    if bold is not None:
        for t in ("w:b", "w:bCs"):
            _child(rPr, t).set(qn("w:val"), "1" if bold else "0")
    for t in ("w:sz", "w:szCs"):
        _child(rPr, t).set(qn("w:val"), str(size * 2))
    lang = _child(rPr, "w:lang")
    lang.set(qn("w:val"), "en-US"); lang.set(qn("w:bidi"), "th-TH")

def setup_document(doc):
    for s in doc.sections:
        s.orientation = WD_ORIENT.PORTRAIT
        s.page_width, s.page_height = Twips(PAGE_W), Twips(PAGE_H)
        s.left_margin, s.top_margin = Twips(M_LEFT), Twips(M_TOP)
        s.right_margin, s.bottom_margin = Twips(M_RIGHT), Twips(M_BOTTOM)
    for st in doc.styles:
        if st.type in (1, 2):
            thai_rpr(_child(st.element, "w:rPr"))
    pf = doc.styles["Normal"].paragraph_format
    pf.line_spacing, pf.space_before, pf.space_after = 1.0, Pt(0), Pt(0)
    pf.widow_control = True

def add_breaks(text):
    if not THAI.search(text):
        return text
    from pythainlp.tokenize import word_tokenize
    out = []
    for w in word_tokenize(text.replace(ZWSP, ""), engine="newmm", keep_whitespace=True):
        if out and THAI.search(w[0]) and THAI.search(out[-1][-1]):
            out.append(ZWSP)
        out.append(w)
    return "".join(out)

def add_para(doc_or_cell, text, bold=None, align="thaiDistribute", first_line_cm=None,
             left_cm=None, hanging_cm=None, size=SIZE, blank_before=False, keep_next=False):
    p = doc_or_cell.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    _child(pPr, "w:jc").set(qn("w:val"), align)
    pf = p.paragraph_format
    if first_line_cm: pf.first_line_indent = Cm(first_line_cm)
    if left_cm: pf.left_indent = Cm(left_cm)
    if hanging_cm:
        pf.left_indent = Cm((left_cm or 0) + hanging_cm); pf.first_line_indent = Cm(-hanging_cm)
    if blank_before:  # เว้น 1 บรรทัด โดยไม่ใช้ย่อหน้าว่าง
        _child(pPr, "w:spacing").set(qn("w:beforeLines"), "100")
    if keep_next: pf.keep_with_next = True
    for i, part in enumerate(text.split("\n")):  # \n = soft line break
        r = p.add_run(add_breaks(part))
        if i: r._r.addprevious(OxmlElement("w:br"))
        thai_rpr(r._r.get_or_add_rPr(), bold, size)
    return p

def add_body(doc, text):
    return add_para(doc, text, first_line_cm=INDENT_CM)

def add_chapter_title(doc, number, title):
    """หน้าแรกของบท: บน 2 นิ้ว (ขอบ 1.5 นิ้ว + เว้นก่อน 36 pt), 20 pt หนา กึ่งกลาง ชื่อบทบรรทัดถัดไปไม่เว้น"""
    p = add_para(doc, f"บทที่ {number}", bold=True, align="center", size=TITLE_SIZE, keep_next=True)
    p.paragraph_format.space_before = Pt(36)
    add_para(doc, title, bold=True, align="center", size=TITLE_SIZE, keep_next=True)

def add_heading(doc, number, text, left_cm=0, blank_before=True):
    """หัวข้อ: เลข + 2 เคาะ + ชื่อ, 16 pt หนา ชิดซ้าย; หัวข้อย่อยให้ left_cm ตรงกับอักษรแรกของชื่อหัวข้อแม่"""
    return add_para(doc, f"{number}  {text}", bold=True, align="left",
                    left_cm=left_cm or None, blank_before=blank_before, keep_next=True)

def add_caption(doc, kind, number, title, hang_cm=2.5):
    """kind='ตารางที่' (เหนือตาราง ชิดซ้าย) หรือ 'ภาพที่' (ใต้ภาพ กึ่งกลาง) เลขแบบ 2-1"""
    align = "left" if kind == "ตารางที่" else "center"
    p = doc.add_paragraph()
    _child(p._p.get_or_add_pPr(), "w:jc").set(qn("w:val"), align)
    pf = p.paragraph_format
    pf.left_indent, pf.first_line_indent = Cm(hang_cm), Cm(-hang_cm)
    pf.tab_stops.add_tab_stop(Cm(hang_cm))
    if kind == "ตารางที่": pf.keep_with_next = True
    r1 = p.add_run(f"{kind} {number}"); thai_rpr(r1._r.get_or_add_rPr(), True)
    r2 = p.add_run("\t" + add_breaks(title)); thai_rpr(r2._r.get_or_add_rPr(), False)
    return p

def add_source(doc, text):
    return add_para(doc, f"ที่มา : {text}", align="left")

def add_quote_block(doc, text):
    """คัดลอกเกิน 3 บรรทัด: ขึ้นบรรทัดใหม่ ไม่ใส่ “ ” ด้านซ้ายเสมอย่อหน้า"""
    return add_para(doc, text, left_cm=INDENT_CM)

def add_reference(doc, text):
    return add_para(doc, text, align="left", hanging_cm=HANG_CM)

def fix_table(table, widths=None, header_rows=1):
    n = len(table.columns)
    widths = widths or [1] * n
    scale = USABLE_W / sum(widths)
    widths = [int(w * scale) for w in widths]
    widths[-1] += USABLE_W - sum(widths)
    table.autofit = False
    tblPr = table._tbl.tblPr
    w = _child(tblPr, "w:tblW"); w.set(qn("w:w"), str(USABLE_W)); w.set(qn("w:type"), "dxa")
    _child(tblPr, "w:tblLayout").set(qn("w:type"), "fixed")
    for g, wd in zip(table._tbl.tblGrid.findall(qn("w:gridCol")), widths):
        g.set(qn("w:w"), str(wd))
    for i, row in enumerate(table.rows):
        if i < header_rows:  # หัวตารางซ้ำเมื่อข้ามหน้า
            _child(row._tr.get_or_add_trPr(), "w:tblHeader").set(qn("w:val"), "1")
        for cell, wd in zip(row.cells, widths):
            cw = _child(cell._tc.get_or_add_tcPr(), "w:tcW")
            cw.set(qn("w:w"), str(wd)); cw.set(qn("w:type"), "dxa")

def _page_field(par):
    for kind, txt in (("begin", None), (None, " PAGE "), ("end", None)):
        r = par.add_run()
        if kind:
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), kind); r._r.append(fc)
        else:
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = txt; r._r.append(it)
        thai_rpr(r._r.get_or_add_rPr())

def set_page_numbers(section, front_matter=False, start=None, chapter_first_page=True):
    """ส่วนนำ: ก ข ค กลางล่าง ห่างขอบ 0.5 นิ้ว / เนื้อหา: 1 2 3 มุมขวาบน ห่างขอบ 1 นิ้ว
    หน้าแรกของบท บรรณานุกรม ภาคผนวก ไม่พิมพ์เลขแต่นับหน้า; start = เลขหน้าแรกของไฟล์นี้"""
    pg = _child(section._sectPr, "w:pgNumType")
    if front_matter: pg.set(qn("w:fmt"), "thaiLetters")
    if start: pg.set(qn("w:start"), str(start))
    section.different_first_page_header_footer = chapter_first_page and not front_matter
    if front_matter:
        section.footer_distance = Twips(720)
        par = section.footer.paragraphs[0]; align = "center"
    else:
        section.header_distance = Twips(1440)
        par = section.header.paragraphs[0]; align = "right"
    _child(par._p.get_or_add_pPr(), "w:jc").set(qn("w:val"), align)
    _page_field(par)

def check_layout(path):
    doc, issues = Document(path), []
    for i, s in enumerate(doc.sections):
        if (s.page_width.twips, s.page_height.twips) != (PAGE_W, PAGE_H):
            issues.append(f"section {i}: ไม่ใช่ A4 แนวตั้ง")
        if (s.left_margin.twips, s.top_margin.twips, s.right_margin.twips, s.bottom_margin.twips) != (M_LEFT, M_TOP, M_RIGHT, M_BOTTOM):
            issues.append(f"section {i}: ระยะขอบไม่ตรง")
    for i, t in enumerate(doc.tables):
        total = sum(int(g.get(qn("w:w"))) for g in t._tbl.tblGrid.findall(qn("w:gridCol")))
        lay = t._tbl.tblPr.find(qn("w:tblLayout"))
        if total > USABLE_W:
            issues.append(f"table {i}: กว้าง {total} เกิน {USABLE_W}")
        if lay is None or lay.get(qn("w:type")) != "fixed":
            issues.append(f"table {i}: ยังไม่ล็อก fixed layout")
    for sh in doc.inline_shapes:
        if sh.width.twips > USABLE_W:
            issues.append("รูปภาพกว้างเกินพื้นที่พิมพ์")
    for r in doc.element.body.iter(qn("w:r")):
        txt = "".join(t.text or "" for t in r.findall(qn("w:t")))
        if not txt.strip():
            continue
        rPr = r.find(qn("w:rPr"))
        f = rPr.find(qn("w:rFonts")) if rPr is not None else None
        if f is None or f.get(qn("w:cs")) != FONT or f.get(qn("w:ascii")) != FONT:
            issues.append(f"run ไม่ใช่ {FONT}: {txt[:20]}"); break
        sz = rPr.find(qn("w:sz")); szcs = rPr.find(qn("w:szCs")); b = rPr.find(qn("w:b"))
        v = sz.get(qn("w:val")) if sz is not None else None
        if szcs is None or v != szcs.get(qn("w:val")) or v not in (str(SIZE*2), str(TITLE_SIZE*2)):
            issues.append(f"run ขนาดไม่ใช่ 16/20 pt: {txt[:20]}"); break
        if v == str(TITLE_SIZE*2) and (b is None or b.get(qn("w:val")) == "0"):
            issues.append(f"20 pt ใช้ได้เฉพาะชื่อบท/บรรณานุกรม (ตัวหนา): {txt[:20]}"); break
        if re.search(r"[฀-๿]{40,}", txt):
            issues.append(f"ข้อความไทยยาวไม่มีจุดตัดคำ: {txt[:20]}"); break
    return issues
