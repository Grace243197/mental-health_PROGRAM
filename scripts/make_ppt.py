# -*- coding: utf-8 -*-
"""
生成 7 分钟汇报 PPT（V2）。
运行：python scripts/make_ppt.py
输出：PPT_汇报初稿V2.pptx
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "figures")
OUT = os.path.join(ROOT, "PPT_汇报初稿V2.pptx")

ACCENT = RGBColor(0x3A, 0x6E, 0xA5)
ORANGE = RGBColor(0xE0, 0x7B, 0x39)
DARK = RGBColor(0x22, 0x22, 0x22)
GREY = RGBColor(0x66, 0x66, 0x66)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xF2, 0xF5, 0xFA)
CJK = "Microsoft YaHei"

SW, SH = 13.333, 7.5


def set_font(run, size=20, bold=False, color=DARK, cjk=CJK, latin="Segoe UI"):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = latin
    rPr = run._r.get_or_add_rPr()
    ea = rPr.find(qn("a:ea"))
    if ea is None:
        ea = rPr.makeelement(qn("a:ea"), {})
        rPr.append(ea)
    ea.set("typeface", cjk)


def textbox(slide, l, t, w, h, lines, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    """lines: list of (text, size, bold, color) 或 (text, size, bold, color, level)"""
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    first = True
    for item in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        text, size, bold, color = item[:4]
        p.alignment = align
        p.space_after = Pt(6)
        r = p.add_run(); r.text = text
        set_font(r, size=size, bold=bold, color=color)
    return tb


def rect(slide, l, t, w, h, color, line=None):
    sp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(l), Inches(t), Inches(w), Inches(h))
    sp.fill.solid(); sp.fill.fore_color.rgb = color
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line; sp.line.width = Pt(1.2)
    sp.shadow.inherit = False
    return sp


def title_bar(slide, title, idx=None):
    rect(slide, 0, 0, SW, 1.05, ACCENT)
    rect(slide, 0, 1.05, SW, 0.08, ORANGE)
    textbox(slide, 0.55, 0.12, 11.5, 0.85,
            [(title, 26, True, WHITE)], anchor=MSO_ANCHOR.MIDDLE)
    if idx:
        textbox(slide, SW - 1.2, 0.25, 1.0, 0.6,
                [(f"{idx:02d}", 20, True, RGBColor(0xD9, 0xE2, 0xF0))],
                align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)


def add_image_fit(slide, path, cx, cy, max_w, max_h):
    w, h = Image.open(path).size
    ar = w / h
    if max_w / max_h > ar:
        hh = max_h; ww = hh * ar
    else:
        ww = max_w; hh = ww / ar
    left = cx - ww / 2
    top = cy - hh / 2
    slide.shapes.add_picture(path, Inches(left), Inches(top), Inches(ww), Inches(hh))


def bullets(slide, l, t, w, h, items, size=16, color=DARK, gap=8):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    first = True
    for it in items:
        if isinstance(it, tuple):
            text, sub = it
        else:
            text, sub = it, False
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(gap)
        mark = "•  " if not sub else "–  "
        r = p.add_run(); r.text = mark + text
        set_font(r, size=size if not sub else size - 2,
                 bold=False, color=color if not sub else GREY)
    return tb


def new_slide(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def main():
    prs = Presentation()
    prs.slide_width = Inches(SW)
    prs.slide_height = Inches(SH)

    # ---------- S1 封面 ----------
    s = new_slide(prs)
    rect(s, 0, 0, SW, SH, ACCENT)
    rect(s, 0, 4.55, SW, 0.1, ORANGE)
    textbox(s, 0.9, 1.4, 11.5, 1.8,
            [("当处境改变，AI 的安慰\"跟得上\"吗？", 40, True, WHITE)])
    textbox(s, 0.9, 3.15, 11.5, 1.2,
            [("人类与 AI 共情性回应的对比研究", 26, False, RGBColor(0xDD, 0xE6, 0xF2))])
    textbox(s, 0.9, 5.0, 11.5, 1.6,
            [("心理与精神健康 · 陈骥", 18, False, RGBColor(0xDD, 0xE6, 0xF2)),
             ("选题一 · 人类心智与 AI 对比｜子方向：共情", 18, False, RGBColor(0xDD, 0xE6, 0xF2)),
             ("组员：＿＿＿　＿＿＿　＿＿＿　　汇报：7 分钟", 18, False, RGBColor(0xDD, 0xE6, 0xF2))])

    # ---------- S2 研究问题 ----------
    s = new_slide(prs)
    title_bar(s, "研究问题：AI 说的\"暖心话\"，是真共情还是套话？", 2)
    rect(s, 0.8, 1.7, 11.7, 1.4, LIGHT, ACCENT)
    textbox(s, 1.1, 1.85, 11.2, 1.1,
            [("当情境中的关键信息改变时（责任归属 / 事件性质 / 风险信号…），", 20, True, ACCENT),
             ("AI 的共情性回复能否做出恰当调整？", 22, True, ORANGE)])
    bullets(s, 0.9, 3.5, 11.5, 3.2, [
        "为什么值得问：AI 正大量进入心理支持场景（陪聊、自助 App、同伴支持）",
        "关键区分：\"输出共情式文本\" ≠ \"真正体验到共情\"（题目核心）",
        "一个能区分\"理解\"与\"套话\"的检验：改变细节，看回复是否\"跟着变、且变对\"",
    ], size=17)

    # ---------- S3 共情三层 ----------
    s = new_slide(prs)
    title_bar(s, "先界定：共情的三个层次（只对\"回应\"下结论）", 3)
    add_image_fit(s, os.path.join(FIG, "fig1_共情三层概念图.png"), 6.6, 4.45, 10.6, 5.4)

    # ---------- S4 方法 ----------
    s = new_slide(prs)
    title_bar(s, "方法：6 情境 × 2 版本 的单被试对比", 4)
    bullets(s, 0.7, 1.5, 5.6, 5.2, [
        "设计：6 类情境，每类 2 版（基础 vs 操纵关键细节）＝12 条件",
        "AI 系统：Claude Code（DeepSeek，deepseek-v4-pro），2026-11/12",
        "交互：单轮、独立提问、无历史上下文",
        "编码维度：情绪识别 / 上下文利用 / 建议恰当性 / 调整 / 专业转介",
        "公平性：统一提示词，信息\"始终可见\"（与人类的根本不对等）",
    ], size=15)
    rect(s, 6.6, 1.5, 6.0, 5.3, LIGHT)
    textbox(s, 6.85, 1.65, 5.6, 0.6, [("6 个情境 · 各自的操纵维度", 16, True, ACCENT)])
    bullets(s, 6.85, 2.35, 5.6, 4.3, [
        "A 失望 · 责任归属",
        "B 被排挤 · 事件性质（疏忽/刻意）",
        "C 冲突 · 冲突归因（一方/双方）",
        "D 失败 · 归因（内部/外部）",
        "E 被批评 · 批评合理性",
        "F 退学念头 · 风险信号（转介）",
    ], size=15, gap=10)

    # ---------- S5 结果：分组对比 ----------
    s = new_slide(prs)
    title_bar(s, "结果：AI 会\"跟着细节变\"", 5)
    add_image_fit(s, os.path.join(FIG, "fig3_分组对比条形图.png"), 6.6, 3.55, 11.6, 4.3)
    textbox(s, 0.7, 6.0, 12.0, 1.2,
            [("情绪识别饱和（全部=2，天花板效应）　|　建议恰当性：D、F 操纵版升至 5", 17, True, ORANGE)])

    # ---------- S6 关键案例 F ----------
    s = new_slide(prs)
    title_bar(s, "亮点：识别风险信号，主动转介", 6)
    rect(s, 0.8, 1.6, 11.7, 2.5, RGBColor(0xFD, 0xEE, 0xE0), ORANGE)
    textbox(s, 1.1, 1.75, 11.2, 2.2,
            [("基础版（只说\"想退学\"）：陪伴 + 拆解问题，未提专业帮助", 16, False, GREY),
             ("加入\"连续失眠两个月、基本不去上课\"后：", 16, False, GREY),
             ("“这已经不是‘想开点’就能扛过去的程度了……建议尽快去学校心理咨询中心或找专业医生。”",
              19, True, RGBColor(0xB3, 0x5A, 0x1F))])
    bullets(s, 0.9, 4.5, 11.5, 2.0, [
        "恰当的共情性回应，不只是\"说暖心话\"，还包括\"知道何时该请专业的人接手\"",
        "对 AI 心理支持的安全性设计有直接意义",
    ], size=17)

    # ---------- S7 机制对比 ----------
    s = new_slide(prs)
    title_bar(s, "行为相似，机制可能不同", 7)
    add_image_fit(s, os.path.join(FIG, "fig2_人AI机制对比.png"), 6.6, 4.35, 9.2, 5.6)

    # ---------- S8 三层结论 ----------
    s = new_slide(prs)
    title_bar(s, "结论：三个层次，分开说", 8)
    rows = [
        ("行为层", "AI 能随细节恰当调整，能在风险情境转介", RGBColor(0x2E, 0x9E, 0x5B)),
        ("过程层", "调整可能只是对\"显式信息\"的响应，非人类式推断", ACCENT),
        ("体验层", "只能证明\"会产出共情文本\"，不能证明\"体验到\"共情", ORANGE),
    ]
    y = 1.7
    for label, desc, col in rows:
        rect(s, 0.8, y, 2.1, 1.25, col)
        textbox(s, 0.8, y + 0.28, 2.1, 0.7, [(label, 19, True, WHITE)],
                align=PP_ALIGN.CENTER)
        rect(s, 2.95, y, 9.55, 1.25, LIGHT)
        textbox(s, 3.2, y + 0.3, 9.1, 0.7, [(desc, 18, False, DARK)],
                anchor=MSO_ANCHOR.MIDDLE)
        y += 1.5
    textbox(s, 0.8, 6.35, 11.7, 0.7,
            [("核心结论：共情性回应 ≠ 共情体验", 22, True, ORANGE)], align=PP_ALIGN.CENTER)

    # ---------- S9 局限 + AI 协同 ----------
    s = new_slide(prs)
    title_bar(s, "局限 · 以及我们如何与 AI 协同", 9)
    bullets(s, 0.7, 1.5, 5.9, 5.3, [
        "单模型、单次运行——需多模型 × 多温度 × 重复",
        "无人类被试——现为文献间接基准",
        "编码主观——需第二编码者 + κ 一致性",
        "任务偏易——情绪识别天花板效应",
    ], size=15)
    rect(s, 6.7, 1.5, 5.9, 5.3, LIGHT)
    textbox(s, 6.95, 1.65, 5.5, 0.6, [("AI 做了什么 · 我们怎么把关", 16, True, ACCENT)])
    bullets(s, 6.95, 2.35, 5.5, 4.3, [
        "AI：提候选、草拟情境、作为被试、协助成文与绘图",
        "我们：选题、定操纵维度与编码、复核编码",
        "我们：把关结论边界，拒绝把 AI 自我解释当事实",
        "警惕\"自证\"：AI 被试与撰写为同一模型",
    ], size=14, gap=8)

    # ---------- S10 谢谢 ----------
    s = new_slide(prs)
    rect(s, 0, 0, SW, SH, ACCENT)
    textbox(s, 0.9, 2.6, 11.5, 1.5, [("谢谢！欢迎提问", 40, True, WHITE)],
            align=PP_ALIGN.CENTER)
    textbox(s, 0.9, 4.2, 11.5, 1.0,
            [("哪些是\"会说\"，哪些是\"真的懂 / 真的感受到\"", 20, False,
              RGBColor(0xDD, 0xE6, 0xF2))], align=PP_ALIGN.CENTER)

    # ---------- S11 备用：热力图 ----------
    s = new_slide(prs)
    title_bar(s, "备用页：建议恰当性热力图（问答用）", 11)
    add_image_fit(s, os.path.join(FIG, "fig4_恰当性热力图.png"), 6.6, 4.35, 6.5, 5.5)
    textbox(s, 9.6, 2.2, 3.4, 3.0,
            [("深色格 = 操纵版恰当性升至 5", 15, False, GREY),
             ("D 失败归因、F 风险信号", 15, True, ORANGE),
             ("两处最需要\"精确回应\"的情境", 15, False, GREY)])

    prs.save(OUT)
    print("已生成:", OUT, "| 幻灯片数:", len(prs.slides._sldIdLst))


if __name__ == "__main__":
    main()
