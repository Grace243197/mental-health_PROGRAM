# -*- coding: utf-8 -*-
"""
Cohen's kappa 一致性计算（两名编码者的分类评分）。
用法：
  python scripts/kappa.py 编码者A.csv 编码者B.csv
不传参时运行 DEMO（内置假数据，仅演示脚本可用，非真实结果）。
"""
import csv
import sys
import os

DIM_ORDER = ["情绪识别", "上下文利用", "建议恰当性", "调整适当性", "专业转介"]


def read_coding(path):
    d = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            cond = (r.get("condition") or "").strip()
            dim = (r.get("dimension") or "").strip()
            val = (r.get("rating") or "").strip()
            if cond and dim:
                d[(cond, dim)] = val
    return d


def cohen_kappa(pairs):
    """pairs: [(a,b), ...]；返回 (kappa 或 None, n, po, 备注)。"""
    ps = [(a, b) for a, b in pairs if a and b and a != "NA" and b != "NA"]
    n = len(ps)
    if n == 0:
        return None, 0, None, "无数据（待第二编码者填写）"
    po = sum(1 for a, b in ps if a == b) / n
    cats = set(a for a, b in ps) | set(b for a, b in ps)
    pe = 0.0
    for c in cats:
        pa = sum(1 for a, b in ps if a == c) / n
        pb = sum(1 for a, b in ps if b == c) / n
        pe += pa * pb
    if abs(1 - pe) < 1e-12:
        return None, n, po, "无变异（两编码者一致使用单一类别，κ 不可定义）"
    return (po - pe) / (1 - pe), n, po, ""


def level(k):
    if k is None:
        return "-"
    if k < 0:
        return "差(poor)"
    if k <= 0.20:
        return "轻微(slight)"
    if k <= 0.40:
        return "尚可(fair)"
    if k <= 0.60:
        return "中等(moderate)"
    if k <= 0.80:
        return "较好(substantial)"
    return "极高(almost perfect)"


def report(A, B, label=""):
    if label:
        print(label)
    print("-" * 64)
    print(f"{'维度':<10}{'n':>4}{'一致率':>9}{'Cohen κ':>10}   强度")
    print("-" * 64)
    for dim in DIM_ORDER:
        pairs = []
        for (cond, d), va in A.items():
            if d == dim and (cond, d) in B:
                pairs.append((va, B[(cond, d)]))
        k, n, po, note = cohen_kappa(pairs)
        po_s = f"{po*100:.0f}%" if po is not None else "-"
        k_s = f"{k:.3f}" if k is not None else "N/A"
        print(f"{dim:<10}{n:>4}{po_s:>9}{k_s:>10}   {level(k)}" + (f"  [{note}]" if note else ""))
    print("-" * 64)


def demo():
    print("### DEMO：以下为内置假数据，仅验证脚本可运行，不是真实一致性结果 ###\n")
    A = {("A1", "建议恰当性"): "4", ("D2", "建议恰当性"): "5", ("F2", "建议恰当性"): "5",
         ("B1", "建议恰当性"): "4", ("F2", "专业转介"): "是", ("F1", "专业转介"): "否"}
    B = {("A1", "建议恰当性"): "3", ("D2", "建议恰当性"): "4", ("F2", "建议恰当性"): "4",
         ("B1", "建议恰当性"): "4", ("F2", "专业转介"): "否", ("F1", "专业转介"): "否"}
    report(A, B, "DEMO 结果（假数据）")


def main():
    if len(sys.argv) >= 3:
        pa, pb = sys.argv[1], sys.argv[2]
        A, B = read_coding(pa), read_coding(pb)
        warn = ""
        if "EXAMPLE" in pa.upper() or "EXAMPLE" in pb.upper():
            warn = "⚠️ 注意：输入包含 EXAMPLE 示例文件，结果为演示数据，不可写入报告。\n"
        report(A, B, warn)
    else:
        demo()


if __name__ == "__main__":
    main()
