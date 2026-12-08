# -*- coding: utf-8 -*-
"""
Markdown -> DOCX 转换器（针对本报告的子集：标题/段落/列表/表格/图片/加粗/引用）。
运行：python scripts/md_to_docx.py
输入：报告_进阶版V2.md
输出：报告_进阶版V2.docx
"""
import os
import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "报告_进阶版V2.md")
OUT = os.path.join(ROOT, "报告_进阶版V2.docx")

CJK_BODY = "宋体"
CJK_HEAD = "黑体"
LATIN = "Times New Roman"


def set_run_font(run, latin=LATIN, cjk=CJK_BODY, size=None, bold=None, color=None):
    run.font.name = latin
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = rPr.makeelement(qn("w:rFonts"), {})
        rPr.append(rFonts)
    rFonts.set(qn("w:eastAsia"), cjk)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if color is not None:
        run.font.color.rgb = RGBColor(*color)


def add_rich(par, text, size=11, cjk=CJK_BODY, base_bold=False, color=None):
    """处理 **bold** 与 `code` 内联标记，其余普通。"""
    # 去掉行内 code 的反引号，保留文本
    text = text.replace("`", "")
    tokens = re.split(r"(\*\*.*?\*\*)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            run = par.add_run(tok[2:-2])
            set_run_font(run, cjk=cjk, size=size, bold=True, color=color)
        else:
            run = par.add_run(tok)
            set_run_font(run, cjk=cjk, size=size, bold=base_bold, color=color)


def parse_table_block(lines):
    rows = []
    for ln in lines:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        rows.append(cells)
    # 去掉分隔行（第二行 ----）
    data = [rows[0]] + rows[2:]
    return data


def main():
    with open(SRC, encoding="utf-8") as f:
        lines = f.read().split("\n")

    doc = Document()
    # 默认正文样式
    normal = doc.styles["Normal"]
    normal.font.name = LATIN
    normal.font.size = Pt(11)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), CJK_BODY)
    normal.paragraph_format.line_spacing = 1.3
    normal.paragraph_format.space_after = Pt(6)

    i = 0
    n = len(lines)
    seen_h1 = False
    while i < n:
        line = lines[i].rstrip()
        stripped = line.strip()

        # 空行
        if stripped == "":
            i += 1
            continue

        # 水平线
        if stripped == "---":
            i += 1
            continue

        # 图片
        m = re.match(r"!\[(.*?)\]\((.*?)\)", stripped)
        if m:
            alt, path = m.group(1), m.group(2)
            img = os.path.join(ROOT, path.replace("/", os.sep))
            if os.path.exists(img):
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = p.add_run()
                w = Inches(4.3) if "热力图" in path else Inches(5.9)
                run.add_picture(img, width=w)
                cap = doc.add_paragraph()
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cr = cap.add_run(alt)
                set_run_font(cr, cjk=CJK_BODY, size=9, color=(120, 120, 120))
            i += 1
            continue

        # 表格
        if stripped.startswith("|") and i + 1 < n and set(lines[i + 1].strip()) <= set("|-: "):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i])
                i += 1
            data = parse_table_block(block)
            ncol = max(len(r) for r in data)
            table = doc.add_table(rows=len(data), cols=ncol)
            table.style = "Table Grid"
            table.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for ri, row in enumerate(data):
                for ci in range(ncol):
                    cell = table.cell(ri, ci)
                    cell.text = ""
                    p = cell.paragraphs[0]
                    txt = row[ci] if ci < len(row) else ""
                    add_rich(p, txt, size=9.5, base_bold=(ri == 0))
            doc.add_paragraph()
            continue

        # 标题
        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            text = stripped[level:].strip()
            if level == 1:
                seen_h1 = True
                h = doc.add_heading(level=0)  # Title
                h.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = h.add_run(text)
                set_run_font(run, cjk=CJK_HEAD, size=20, bold=True, color=(0, 0, 0))
            elif level == 2 and text.startswith("——"):
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = p.add_run(text)
                set_run_font(run, cjk=CJK_HEAD, size=13, bold=False, color=(60, 60, 60))
            else:
                h = doc.add_heading(level=level - 1)
                run = h.add_run(text)
                set_run_font(run, cjk=CJK_HEAD, size=15 if level == 2 else 12.5,
                             bold=True, color=(20, 20, 20))
            i += 1
            continue

        # 引用（> 开头）
        if stripped.startswith(">"):
            text = stripped.lstrip(">").strip()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.2)
            add_rich(p, text, size=9.5, color=(110, 110, 110))
            i += 1
            continue

        # 无序列表
        if stripped.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_rich(p, stripped[2:], size=11)
            i += 1
            continue

        # 有序列表
        m = re.match(r"(\d+)\.\s+(.*)", stripped)
        if m:
            p = doc.add_paragraph(style="List Number")
            add_rich(p, m.group(2), size=11)
            i += 1
            continue

        # 普通段落
        p = doc.add_paragraph()
        p.paragraph_format.first_line_indent = Pt(22)
        add_rich(p, stripped, size=11)
        i += 1

    doc.save(OUT)
    print("已生成:", OUT)


if __name__ == "__main__":
    main()
