---
name: "thai-docx-layout-16pt"
description: "(แทน thai-docx-layout) ใช้ทุกครั้งที่สร้างหรือแก้ไฟล์ Word ภาษาไทย: ตามคู่มือการพิมพ์ดุษฎีนิพนธ์ — TH Sarabun New 16 pt (ชื่อบท 20 pt), A4, ขอบ 1.5/1.5/1/1 นิ้ว, ย่อหน้า 1 ซม., ตาราง/ภาพ/อ้างอิง/เลขหน้า และตรวจก่อนส่ง"
---

# การจัดหน้าเอกสาร Word ภาษาไทย (ดุษฎีนิพนธ์/งานวิจัย) — ฉบับ 16 pt ตามคู่มือการพิมพ์วิทยานิพนธ์

## When to use
ทุกครั้งที่สร้างหรือแก้ไฟล์ Word ภาษาไทย (ดุษฎีนิพนธ์ รายงานวิจัย แบบสอบถาม) ทั้งสร้างใหม่ด้วย python-docx และแก้ไฟล์ที่เปิดอยู่ใน Word ผ่าน execute_office_js ใช้แทน skill `thai-docx-layout` เดิม (ถ้าขัดกัน ให้ยึดฉบับนี้) ข้อกำหนดทั้งหมดมาจากคู่มือการพิมพ์วิทยานิพนธ์ที่ผู้ใช้ได้รับการยอมรับ (หมวด 3.1–3.15)

## 1. หน้ากระดาษและตัวพิมพ์
| รายการ | ค่า |
|---|---|
| กระดาษ | A4 แนวตั้งเสมอ (11906 x 16838 twips) ห้ามแนวนอน |
| ระยะขอบ | ซ้าย 1.5", บน 1.5", ขวา 1", ล่าง 1" (2160/2160/1440/1440 twips) |
| หน้าแรกของบท/บรรณานุกรม/เอกสารอ้างอิง | ขอบบน 2" — ใช้ขอบ 1.5" + `space_before = 36 pt` ที่บรรทัด "บทที่" |
| พื้นที่พิมพ์ | กว้าง 8306 twips (14.65 ซม.) ทุกอย่างต้องไม่เกิน |
| ฟอนต์ | **TH Sarabun New เท่านั้น** ทุก run ตั้งครบ ascii, hAnsi, cs, eastAsia รวมถึงสไตล์ Normal หมึกสีดำ |
| ขนาด | **16 pt** เนื้อหา หัวข้อ ชื่อตาราง/ภาพ ที่มา และในตาราง; **20 pt ตัวหนา เฉพาะ** "บทที่ X" + ชื่อบท และคำว่า "บรรณานุกรม"/"เอกสารอ้างอิง" ห้ามใช้ 14/18 pt |
| ตัวหนา | หัวข้อสำคัญ หัวข้อย่อย หัวตาราง คำว่า "ตารางที่ X-X"/"ภาพที่ X-X" (ไม่ขีดเส้นใต้หัวข้อ) |
| ระยะบรรทัด | Single เท่ากันทั้งเล่ม space before/after = 0 ยกเว้นจุดที่คู่มือให้ "เว้น 1 บรรทัด" ใช้ `w:beforeLines="100"` แทนย่อหน้าว่าง |
| ภาษา | ทุก run ตั้ง `w:lang w:bidi="th-TH"` และ `w:szCs`/`w:bCs` คู่กับ `w:sz`/`w:b` เสมอ |
| การจัดย่อหน้า | เนื้อหาใช้ `w:jc w:val="thaiDistribute"` |
| ย่อหน้า | first-line indent **1 ซม.** (0.39") ห้ามใช้แท็บหรือเคาะวรรค |

## 2. บท หัวข้อ และหัวข้อย่อย (คู่มือ 3.5)
- ขึ้นบทใหม่ = ขึ้นหน้าใหม่เสมอ (แยกไฟล์ต่อบทอยู่แล้ว)
- "บทที่ 2" (เลขอารบิก) กึ่งกลางบนสุด 20 pt หนา → บรรทัดถัดไปชื่อบท กึ่งกลาง 20 pt หนา **ไม่เว้นบรรทัด** ชื่อยาวแบ่ง 2–3 บรรทัดตามความหมาย
- หัวข้อสำคัญ (2.1) ชิดซ้าย 16 pt หนา **เว้น 1 บรรทัดจากชื่อบท** หัวข้อถัด ๆ ไปไม่ต้องเว้นบรรทัด
- รูปแบบเลข: `เลขหัวข้อ` + **2 เคาะ** + ชื่อหัวข้อ (ใช้ U+00A0 สองตัว) ถ้ามีเลขหลักสิบให้แนวตรงกันทั้งหมด
- หัวข้อย่อย (2.1.1, 2.1.1.1, …) ย่อเข้าให้ **เลขตรงกับอักษรตัวแรกของชื่อหัวข้อแม่** เกิน 5 ระดับใช้ ก) ข) ค)
- ทุกหัวข้อ `keep_with_next` ห้ามค้างท้ายหน้า

## 3. การพิมพ์ข้อความ (คู่มือ 3.3)
- **ห้ามฉีกคำ**ข้ามบรรทัด (ใช้ ZWSP ด้านล่าง) ถ้าจำเป็นต้องตัดคำต้องใส่ยัติภังค์ และไม่ตัดคำที่ความหมายเปลี่ยน/ออกเสียงเชื่อมกัน
- เปิด widow/orphan control: ย่อหน้าเหลือบรรทัดเดียวให้จบในหน้าเดิม ย่อหน้าใหม่ที่ได้บรรทัดเดียวท้ายหน้าให้ยกไปหน้าถัดไป
- เว้นวรรคตามราชบัณฑิตยสถาน: เว้น 1 เคาะระหว่างไทย-ตัวเลข ไทย-อังกฤษ หน้าวงเล็บเปิด หลังวงเล็บปิด หน้า "เช่น" "เป็นต้น" รอบ ๆ = : ; เว้น 2 เคาะเมื่อจบประโยค; ไม่เว้นระหว่างคำนำหน้าชื่อกับชื่อ และรอบยัติภังค์ (-)
- ไม่ใช้จุลภาค (,) ในข้อความไทย ยกเว้นตัวเลขหลายหลักหรือรายชื่อที่อาจสับสน
- ศัพท์ต่างประเทศ: ใช้คำไทยตามราชบัณฑิตยสถาน + วงเล็บอังกฤษ **เฉพาะครั้งแรก** ขึ้นต้นตัวใหญ่ทุกคำ เช่น การวิเคราะห์ความแปรปรวน (Variance Analysis) ไม่ใช้ตัวใหญ่หรือเล็กทั้งหมด คำที่เข้าใจตรงกันแล้วไม่ต้องวงเล็บ
- เลขอ้างอิงในข้อความ เช่น "หัวข้อ 2.1.3" ใช้ non-breaking space (U+00A0)

## 4. เลขหน้า (คู่มือ 3.4)
| ส่วน | รูปแบบ | ตำแหน่ง |
|---|---|---|
| ส่วนนำ (บทคัดย่อ…สารบัญ) | ก ข ค (`pgNumType fmt="thaiLetters"`) นับจากปกใน แต่ไม่พิมพ์บนปกใน | กลางล่าง ห่างขอบล่าง 0.5" |
| เนื้อหา/อ้างอิง/ภาคผนวก | 1 2 3 ต่อเนื่องทั้งเล่ม (ตั้ง `start` ให้ต่อจากไฟล์บทก่อน) | มุมขวาบน ห่างขอบบน 1" ชิดขอบขวา 1" |
| หน้าแรกของบท บรรณานุกรม ภาคผนวกแต่ละภาค | ไม่พิมพ์เลข แต่นับหน้า (`different_first_page`) | — |

## 5. ตาราง (คู่มือ 3.6)
- ชื่อตาราง **อยู่เหนือตาราง ชิดซ้าย**: **ตารางที่ 2-1** (หนา, เลขตามบทคั่นด้วยยัติภังค์) + 2 เคาะ + ชื่อตาราง (ไม่หนา) ชื่อยาวให้บรรทัดถัดไปตรงกับอักษรแรกของชื่อ (hanging indent + tab ใน `add_caption`) ภาคผนวกใช้ ตารางที่ ก-1
- เลขที่ ชื่อ เนื้อหา และที่มา ควรอยู่หน้าเดียวกัน
- ที่มาใต้ตาราง: `ที่มา : บุญเสริม (2551)`
- ตารางข้ามหน้า: หน้าถัดไปพิมพ์ **ตารางที่ 2-1 (ต่อ)** ไม่ต้องใส่ชื่อ และซ้ำหัวตาราง (`w:tblHeader`)
- fixed layout `w:tblLayout type="fixed"` ผลรวม gridCol/tcW ≤ 8306 ห้าม autofit **ห้ามลดฟอนต์ต่ำกว่า 16 pt** ให้ปรับสัดส่วนคอลัมน์หรือย่อหัวคอลัมน์แทน ไม่หมุนหน้ากระดาษ ตารางใหญ่มากที่ย่อไม่ได้ ให้ถามผู้ใช้ (ดุลยพินิจอาจารย์ที่ปรึกษา)
- คอลัมน์ที่ข้อความยาวที่สุดให้กว้างที่สุด ตรวจด้วยตาว่าไม่มีคำตกบรรทัดเดี่ยว
- ป้ายที่มีวงเล็บภาษาอังกฤษ ใช้ soft line break ก่อนวงเล็บ ให้ทุกแถวเป็นแบบเดียวกัน

## 6. ภาพประกอบและสมการ (คู่มือ 3.7–3.8)
- ภาพ (รูป แผนที่ แผนภูมิ กราฟ) กว้าง ≤ 5.77" (14.65 ซม.) กึ่งกลาง ฝังในไฟล์ (ห้ามแปะ) ภาพสีพิมพ์สี
- ชื่อภาพ **ใต้ภาพ กึ่งกลาง**: **ภาพที่ 2-1** (หนา) + 2 เคาะ + ชื่อภาพ ตามด้วยแหล่งที่มาท้ายชื่อ เช่น (บุญเสริม, 2551) ภาพข้ามหน้าใช้ ภาพที่ 2-1 (ต่อ) ไม่ใส่ชื่อ
- สมการ: เลขกำกับตัวธรรมดา ชิดขวา เช่น (2-1) ภาคผนวก (ก-1)

## 7. การอ้างอิงในเนื้อหา แบบนาม-ปี (คู่มือ 3.9)
- ไทย: **ชื่อต้นเท่านั้น** ไม่ใส่นามสกุล; ต่างประเทศ: **นามสกุลเท่านั้น** ไม่ต้องวงเล็บชื่อไทย
- มีเลขหน้า/ตาราง/ภาพ ให้คั่นด้วย " : " เช่น (สมาน, 2523 : 1-2) (Tyler, 1970 : 22)
- ชื่อผู้แต่งอยู่ในประโยคแล้ว ใส่เฉพาะปีและหน้า: นภาภรณ์ (2531 : 1) ได้แบ่ง…
- อ้างต่อ: (ผู้แต่งต้นฉบับ, ปี : หน้า อ้างถึงใน ผู้แต่งรอง, ปี) / cited in
- ผู้แต่งเดียวกันปีเดียวกันหลายเล่ม: 2512ก 2512ข (ไทย) 1970a 1970b (อังกฤษ)
- คัดลอกตรง ≤ 3 บรรทัด: ต่อในเนื้อหา ใส่ “ ” ; > 3 บรรทัด: ขึ้นบรรทัดใหม่ไม่เว้นบรรทัด ไม่ใส่ “ ” ด้านซ้ายเสมอย่อหน้า (`add_quote_block`) ใช้ ... หน้า/หลัง/ตรงที่ละข้อความ
- (ถ้าใช้ระบบตัวเลข [1], [2, 3] ให้ใช้ทั้งเล่ม และใช้หัวข้อ "เอกสารอ้างอิง" เรียงตามเลข) — ใช้ระบบเดียวตลอดเล่ม

## 8. บรรณานุกรม (คู่มือ 3.10, 3.13)
- หน้าใหม่ "บรรณานุกรม" กึ่งกลาง 20 pt หนา ขอบบนแบบหน้าแรกของบท เว้น 1 บรรทัดก่อนรายการแรก
- เรียงไทยก่อน แล้วอังกฤษ ตามพจนานุกรมราชบัณฑิตยสถาน (คำมีตัวสะกดก่อนคำมีรูปสระ)
- แต่ละรายการชิดซ้าย บรรทัดถัดไปย่อ **1.5 ซม.** (hanging indent — `add_reference`)
- ผู้แต่งไทย: ชื่อ นามสกุล (บรรดาศักดิ์: ชื่อ, หลวง.) ต่างชาติ: Surname, F. M.
- 2–3 คน ลงทุกคน คั่น "และ"/"and" ก่อนคนสุดท้าย; ≥ 4 คน คนแรก + "และคนอื่น ๆ"/"et al."
- ผู้แต่งซ้ำ: เล่มถัดไปขีดเส้นใต้ยาว 1.5 ซม. + "." เรียงตามปี
- ไม่ปรากฏสถานที่พิมพ์ (ม.ป.ท.)/(n.p.) ไม่ปรากฏปี (ม.ป.ป.)/(n.d.)
- ชื่อหนังสือ/วารสาร/วิทยานิพนธ์ เน้นแบบเดียวทั้งเล่ม (หนา หรือ เอียง หรือ ขีดเส้นใต้) — ถามผู้ใช้ถ้าไม่เคยกำหนด
- รูปแบบ APA ใช้ทั้งเล่ม; เว้นวรรค: หลัง . 2 เคาะ (อักษรย่อชื่ออังกฤษ 1 เคาะ) หลัง , ; 1 เคาะ หน้า-หลัง : 1 เคาะ

## 9. ภาคผนวก (คู่มือ 3.14)
- หน้าใหม่ทุกภาค "ภาคผนวก ก" กึ่งกลาง **ไม่หนา** เว้น 1 บรรทัด แล้วชื่อภาคผนวก ภาคเดียวก็ใช้ "ภาคผนวก ก"

## กฎกันหน้าเพี้ยน
1. **ตัดคำไทยด้วย ZWSP (U+200B)** ระหว่างคำไทยด้วย `pythainlp` (`newmm`) ไม่แทรกในตัวเลข/อังกฤษ/กลางคำ ถ้าไม่มี pythainlp ให้แจ้งผู้ใช้ และแทรก ZWSP ด้วยมืออย่างน้อยในเซลล์ตารางที่ Word ตัดกลางคำ
2. ตาราง fixed layout ตามข้อ 5
3. ไม่ใช้ย่อหน้าว่างเว้นระยะ ใช้ `beforeLines`/`space_before`

## ขั้นตอน — สร้างไฟล์ใหม่ (python-docx)
1. `pip install python-docx pythainlp --break-system-packages`
2. ใช้สคริปต์ `thai_layout.py` ด้านล่าง: `setup_document`, `set_page_numbers`, `add_chapter_title`, `add_heading`, `add_body`, `add_caption`, `add_source`, `add_quote_block`, `add_reference`, `fix_table`
3. รัน `check_layout(path)` ต้องได้ลิสต์ว่าง
4. แปลง PDF (`soffice --headless --convert-to pdf`) ตรวจด้วยตา: ไม่ตกขอบ ตารางไม่ล้น หัวข้อไม่ค้างท้ายหน้า แนวหัวข้อย่อยตรงอักษรแรกของหัวข้อแม่ (ปรับ `left_cm`) เลขหน้าถูกตำแหน่ง หน้าแรกของบทไม่มีเลข
5. แจ้งผู้ใช้สั้น ๆ
Done when: `check_layout` ว่าง และตรวจ PDF แล้ว

## ขั้นตอน — แก้ไฟล์ที่เปิดใน Word (execute_office_js)
1. ตรวจ `sections.items[0].pageSetup`: A4, Portrait, ขอบ 108/108/72/72 pt
2. สไตล์ Normal: `font.name = "TH Sarabun New"`, `font.size = 16`, line spacing single, space 0
3. วนทุกย่อหน้า (รวมในตาราง) ตั้ง `font.name` และ `font.size = 16` (ชื่อบท/บรรณานุกรม = 20) แล้วอ่านกลับ ถ้ายังไม่ตรง (มักเป็น run ที่มี `<w:cs/>` แต่ไม่มี `w:szCs`) ให้แก้ OOXML ของย่อหน้านั้น: ใส่ `<w:rFonts>` ครบ 4 ค่า + `<w:sz>`/`<w:szCs>` แล้ว `insertOoxml(..., "Replace")` ตรวจว่าไม่เกิดย่อหน้าว่างเกินในเซลล์ จากนั้นตั้ง font.name ซ้ำทุกย่อหน้า
4. ย่อหน้าเนื้อหาที่ขึ้นต้นด้วยแท็บ: ลบแท็บนำหน้า ตั้ง `firstLineIndent = 28.35` (1 ซม.)
5. ตรวจ `w:jc` ใน OOXML ของย่อหน้าเนื้อหาต้องเป็น `thaiDistribute` (Office.js รายงาน "Unknown")
6. ตาราง: ตรวจ `tblLayout fixed` และผลรวม gridCol ≤ 8306 ปรับด้วย `cell.columnWidth` (pt) ทุกแถว; ตรวจชื่อตาราง "ตารางที่ X-X" อยู่เหนือ ชิดซ้าย และ "ที่มา :" ใต้ตาราง
7. ตรวจเลขตาราง/ภาพ/สมการเป็นแบบ X-X และการอ้างอิงในเนื้อหาเป็น (ชื่อ, ปี : หน้า) — รายงานจุดที่ไม่ตรงให้ผู้ใช้ ไม่แก้เนื้อหาเองโดยไม่ถาม
8. ลบย่อหน้าว่างเกินที่ไม่มีรูป/อ็อบเจกต์ ใช้ spaceBefore/After แทน
9. `verify_doc_visual` ตรวจตาราง คำตกบรรทัดเดี่ยว และขอบ
Done when: ทุกย่อหน้ารายงาน `16 | TH Sarabun New` (ยกเว้นชื่อบท 20) และ visual check ไม่พบตารางล้นขอบ

## การจัดไฟล์
- คนละบท/หัวข้อใหญ่ แยกไฟล์ ตั้ง `start` เลขหน้าให้ต่อจากไฟล์ก่อนหน้า
- ชื่อไฟล์ลงท้ายวันที่ (DDMMYYYY ค.ศ.) และเวอร์ชัน เช่น `บทที่2_2.3_แนวคิดสมรรถนะ_02112026_v1.docx`

## สคริปต์ thai_layout.py
```python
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
```

## ตัวอย่าง
```python
from thai_layout import *
doc = Document(); setup_document(doc)
set_page_numbers(doc.sections[0], start=15)          # บทที่ 2 เริ่มหน้า 15
add_chapter_title(doc, 2, "วรรณกรรมและงานวิจัยที่เกี่ยวข้อง")
add_heading(doc, "2.1", "บริบทอุตสาหกรรมยานยนต์ไฟฟ้า")   # เว้น 1 บรรทัดจากชื่อบท
add_body(doc, "เนื้อหา ... (สมาน, 2523 : 1-2)")
add_heading(doc, "2.1.1", "นโยบายภาครัฐ", left_cm=0.75, blank_before=False)
add_caption(doc, "ตารางที่", "2-1", "ชื่อตาราง")
t = doc.add_table(rows=1, cols=3); t.style = "Table Grid"
for cell, head in zip(t.rows[0].cells, ["ข้อ", "รายการสมรรถนะ", "มัธยฐาน"]):
    cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
    add_para(cell, head, bold=True, align="center")
fix_table(t, [1, 5, 1.5])
add_source(doc, "กรมการขนส่งทางบก (2569)")
doc.save("ชื่อไฟล์_05122026_v1.docx")
assert check_layout("ชื่อไฟล์_05122026_v1.docx") == []
```