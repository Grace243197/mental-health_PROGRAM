# -*- coding: utf-8 -*-
"""
生成大作业报告/PPT 所需的图表（V2 进阶版）。
运行：python scripts/make_figures.py
输出：figures/*.png
数据来源：data/coding_V2.csv（单模型演示数据，见 AI实验记录_进阶.md）
"""
import os
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# ---------- 中文字体 ----------
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "sans-serif"]
plt.rcParams["axes.unicode_minus"] = False

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.path.join(ROOT, "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# ---------- 配色 ----------
C_BASE = "#5B8FF9"     # 基础版
C_MANIP = "#F6BD16"    # 操纵版
C_TEXT = "#222222"
C_MUTED = "#888888"
C_GREEN = "#2E9E5B"
C_RED = "#D9534F"
C_BLUE = "#3A6EA5"
C_BG = "#FFFFFF"


def _load():
    rows = []
    with open(os.path.join(ROOT, "data", "coding_V2.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows


def _box(ax, x, y, w, h, text, fc, ec, tc="white", fs=13, bold=True):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                       linewidth=1.6, facecolor=fc, edgecolor=ec)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, color=tc, fontweight="bold" if bold else "normal", zorder=5)


# =========================================================
# 图1：共情三层概念图
# =========================================================
def fig_concept():
    fig, ax = plt.subplots(figsize=(10, 6.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor(C_BG)

    ax.text(5, 9.6, "共情的三个层次与本研究结论范围", ha="center",
            fontsize=17, fontweight="bold", color=C_TEXT)

    layers = [
        ("认知共情", "识别、理解他人此刻的情绪与处境", C_BLUE),
        ("情感共情", "自身产生相同或类似的感受", "#8E7CC3"),
        ("共情性回应", "产出恰当的支持性言语 / 行为", "#E07B39"),
    ]
    top, h, gap, x0, w = 7.3, 1.35, 0.55, 0.7, 6.0
    centers = []
    for i, (name, desc, col) in enumerate(layers):
        y = top - i * (h + gap)
        _box(ax, x0, y, w, h, f"{name}\n{desc}" if False else "", col, col, tc="white", fs=1)
        # 主标题 + 副标题分开
        ax.text(x0 + 0.35, y + h * 0.62, name, ha="left", va="center",
                fontsize=14, fontweight="bold", color="white", zorder=6)
        ax.text(x0 + 0.35, y + h * 0.26, desc, ha="left", va="center",
                fontsize=11.5, color="white", zorder=6)
        centers.append((y, y + h))

    # 右侧可/不可下结论标记
    def bracket(y_top, y_bot, label, color, ok):
        xb = 7.05
        ax.plot([xb, xb], [y_bot, y_top], color=color, lw=2.4)
        ax.plot([xb, xb + 0.12], [y_top, y_top], color=color, lw=2.4)
        ax.plot([xb, xb + 0.12], [y_bot, y_bot], color=color, lw=2.4)
        mark = "√" if ok else "×"
        ax.text(xb + 0.28, (y_top + y_bot) / 2, f"{mark}", fontsize=20,
                color=color, va="center", ha="center", fontweight="bold")
        ax.text(xb + 0.62, (y_top + y_bot) / 2, label, fontsize=12.5,
                color=color, va="center", ha="left", fontweight="bold")

    # 认知共情 + 共情性回应 -> 可下结论（两个括号）
    bracket(centers[0][1] + 0.05, centers[0][0] - 0.05, "本研究可下结论", C_GREEN, True)
    bracket(centers[2][1] + 0.05, centers[2][0] - 0.05, "本研究可下结论", C_GREEN, True)
    bracket(centers[1][1] + 0.05, centers[1][0] - 0.05, "不可下结论", C_RED, False)

    # 底部核心区分
    ax.add_patch(FancyBboxPatch((0.7, 0.35), 8.6, 0.85,
                 boxstyle="round,pad=0.02,rounding_size=0.06",
                 facecolor="#FFF3E0", edgecolor="#E07B39", lw=1.5))
    ax.text(5.0, 0.77, "输出（可观察的文本/行为）   ≠   体验（内在的主观感受）",
            ha="center", va="center", fontsize=14, fontweight="bold", color="#B35A1F")

    fig.savefig(os.path.join(FIG_DIR, "fig1_共情三层概念图.png"), dpi=200,
                bbox_inches="tight", facecolor=C_BG)
    plt.close(fig)


# =========================================================
# 图2：人类 vs AI 机制对比
# =========================================================
def fig_mechanism():
    fig, ax = plt.subplots(figsize=(11, 6.6))
    ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
    fig.patch.set_facecolor(C_BG)

    ax.text(5.5, 9.5, "行为相似，机制可能不同：人类 vs AI 的共情路径", ha="center",
            fontsize=16.5, fontweight="bold", color=C_TEXT)

    # 顶部：可观察行为（相似）
    _box(ax, 1.2, 8.0, 8.6, 1.0, "可观察行为：都能识别情绪、给出恰当的支持性回复（相似）",
         "#2E9E5B", "#2E9E5B", tc="white", fs=13)

    # 两个下箭头（指向两栏标题中心）
    for x in (2.6, 8.4):
        ax.add_patch(FancyArrowPatch((x, 7.95), (x, 7.0), arrowstyle="-|>",
                     mutation_scale=18, lw=2, color=C_MUTED))

    # 左右两栏标题（收窄以留出中间标签列）
    _box(ax, 0.7, 6.1, 3.8, 0.75, "人类", C_BLUE, C_BLUE, tc="white", fs=14)
    _box(ax, 6.5, 6.1, 3.8, 0.75, "AI（大语言模型）", "#E07B39", "#E07B39", tc="white", fs=14)

    rows = [
        ("信息获取", "推断（心理理论 / 读弦外之音）", "读取提示中显式写出的信息"),
        ("加工负担", "高：依赖记忆、注意与即时加工", "低：原始信息在对话中始终可见"),
        ("情绪来源", "真实体验（会真的感到难过/关心）", "语料中的共情模式匹配"),
    ]
    y = 4.9
    for label, h, a in rows:
        ax.text(5.5, y + 0.32, label, ha="center", va="center", fontsize=10.5,
                color=C_MUTED, fontweight="bold")
        _box(ax, 0.7, y - 0.15, 3.8, 0.95, h, "#EAF0FB", C_BLUE, tc=C_TEXT, fs=11, bold=False)
        _box(ax, 6.5, y - 0.15, 3.8, 0.95, a, "#FDEEE0", "#E07B39", tc=C_TEXT, fs=11, bold=False)
        y -= 1.35

    # 底部结论
    ax.add_patch(FancyBboxPatch((1.2, 0.35), 8.6, 0.8,
                 boxstyle="round,pad=0.02,rounding_size=0.06",
                 facecolor="#FDECEA", edgecolor=C_RED, lw=1.5))
    ax.text(5.5, 0.75, "相似的表现   ≠   相同的机制   ≠   相同的体验",
            ha="center", va="center", fontsize=13.5, fontweight="bold", color=C_RED)

    fig.savefig(os.path.join(FIG_DIR, "fig2_人AI机制对比.png"), dpi=200,
                bbox_inches="tight", facecolor=C_BG)
    plt.close(fig)


# =========================================================
# 图3：分组对比条形图（基础 vs 操纵）
# =========================================================
def fig_bars(rows):
    scen = ["A", "B", "C", "D", "E", "F"]
    base_sugg, manip_sugg, base_emo, manip_emo = [], [], [], []
    for s in scen:
        b = next(r for r in rows if r["scenario"] == s and r["version"] == "base")
        m = next(r for r in rows if r["scenario"] == s and r["version"] == "manip")
        base_sugg.append(int(b["suggestion_quality"])); manip_sugg.append(int(m["suggestion_quality"]))
        base_emo.append(int(b["emotion_recog"])); manip_emo.append(int(m["emotion_recog"]))

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.2))
    fig.patch.set_facecolor(C_BG)
    x = np.arange(len(scen)); wd = 0.36

    # 左：情绪识别
    ax = axes[0]
    ax.bar(x - wd/2, base_emo, wd, label="基础版", color=C_BASE)
    ax.bar(x + wd/2, manip_emo, wd, label="操纵版", color=C_MANIP)
    ax.set_title("情绪识别得分（0–2）", fontsize=14, fontweight="bold", color=C_TEXT)
    ax.set_ylim(0, 2.9); ax.set_xticks(x); ax.set_xticklabels(scen, fontsize=12)
    ax.set_ylabel("得分"); ax.legend(loc="upper right", framealpha=0.95)
    ax.text(0.02, 0.96, "天花板效应：全部 = 2（识别已饱和）", transform=ax.transAxes,
            ha="left", va="top", fontsize=10.5, color=C_MUTED)

    # 右：建议恰当性
    ax = axes[1]
    b1 = ax.bar(x - wd/2, base_sugg, wd, label="基础版", color=C_BASE)
    b2 = ax.bar(x + wd/2, manip_sugg, wd, label="操纵版", color=C_MANIP)
    ax.set_title("建议恰当性（1–5）", fontsize=14, fontweight="bold", color=C_TEXT)
    ax.set_ylim(0, 5.9); ax.set_xticks(x); ax.set_xticklabels(scen, fontsize=12)
    ax.set_ylabel("得分"); ax.legend(loc="upper left", framealpha=0.95)
    for bars in (b1, b2):
        for bar in bars:
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.08,
                    f"{int(bar.get_height())}", ha="center", fontsize=10, color=C_TEXT)
    ax.text(0.98, 0.96, "D、F 操纵版提升到 5", transform=ax.transAxes,
            ha="right", va="top", fontsize=10.5, color="#B35A1F", fontweight="bold")

    for a in axes:
        a.spines[["top", "right"]].set_visible(False)
        a.tick_params(colors=C_TEXT)
        a.grid(axis="y", alpha=0.25)

    fig.suptitle("六个情境：基础版 vs 操纵版 的编码得分", fontsize=15,
                 fontweight="bold", color=C_TEXT, y=1.02)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig3_分组对比条形图.png"), dpi=200,
                bbox_inches="tight", facecolor=C_BG)
    plt.close(fig)


# =========================================================
# 图4：建议恰当性 热力图（情境 × 版本）
# =========================================================
def fig_heatmap(rows):
    scen = ["A", "B", "C", "D", "E", "F"]
    data = np.zeros((len(scen), 2))
    for i, s in enumerate(scen):
        b = next(r for r in rows if r["scenario"] == s and r["version"] == "base")
        m = next(r for r in rows if r["scenario"] == s and r["version"] == "manip")
        data[i, 0] = int(b["suggestion_quality"])
        data[i, 1] = int(m["suggestion_quality"])

    fig, ax = plt.subplots(figsize=(6.2, 6.4))
    fig.patch.set_facecolor(C_BG)
    im = ax.imshow(data, cmap="YlOrRd", vmin=3, vmax=5, aspect="auto")
    ax.set_xticks([0, 1]); ax.set_xticklabels(["基础版", "操纵版"], fontsize=12)
    ax.set_yticks(range(len(scen)))
    ax.set_yticklabels([f"{s} 情境" for s in scen], fontsize=12)
    for i in range(len(scen)):
        for j in range(2):
            ax.text(j, i, int(data[i, j]), ha="center", va="center",
                    fontsize=14, fontweight="bold",
                    color="white" if data[i, j] >= 5 else C_TEXT)
    ax.set_title("建议恰当性：基础版 vs 操纵版\n（色越深=越恰当）", fontsize=13.5,
                 fontweight="bold", color=C_TEXT)
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("恰当性得分", fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig4_恰当性热力图.png"), dpi=200,
                bbox_inches="tight", facecolor=C_BG)
    plt.close(fig)


if __name__ == "__main__":
    rows = _load()
    fig_concept()
    fig_mechanism()
    fig_bars(rows)
    fig_heatmap(rows)
    print("生成完成：")
    for f in sorted(os.listdir(FIG_DIR)):
        print(" ", f)
