"""Week 07 参考实现：显存账本 —— 算一个模型到底要多少显存。零依赖，只用标准库。

用法：
    python vram_budget.py                                  # 默认 7B / FP16 / 推理
    python vram_budget.py --params 70 --prec fp32 --mode train
    python vram_budget.py --table                          # 横扫各规模 × 精度，看总账

核心就几行：参数量 × 每参数字节 ÷ 1024³，再乘一个开销系数。
"""

import argparse

# 精度 → 每个参数占几字节；模式 → 开销系数（推理轻、训练重）
PREC_BYTES = {"fp32": 4, "fp16": 2, "bf16": 2, "int8": 1}
MODE_OVERHEAD = {"infer": 1.2, "train": 3.5}
CARDS_GB = [6, 8, 12, 24, 80]   # 常见显卡显存，用来判断装不装得下


def vram(params_b, bytes_per_param, overhead):
    """返回 (权重本体 GB, 实际需要 GB)。参数量单位是「十亿 / B」。"""
    weight = params_b * 1e9 * bytes_per_param / 1024**3   # 权重本身占多少 GB
    return weight, weight * overhead                       # 运行时还要腾空间放中间结果


def fits(need_gb, cards=CARDS_GB):
    """列出装得下这块模型的最小显存档；装不下返回 None。"""
    for c in cards:
        if c >= need_gb:
            return c
    return None


def report(params_b, prec, mode):
    weight, need = vram(params_b, PREC_BYTES[prec], MODE_OVERHEAD[mode])
    fit = fits(need)
    print("模型 %gB · %s · %s" % (params_b, prec.upper(), mode))
    print("=" * 46)
    print("  权重本体：%.1f GB" % weight)
    print("  实际需要：%.1f GB（含开销 ×%.1f）" % (need, MODE_OVERHEAD[mode]))
    if fit:
        print("  结论：至少 %d GB 显存的显卡装得下" % fit)
    else:
        print("  结论：常见显卡都装不下，得降精度或减小批量")
    return weight, need


def table():
    print("显存总账（单位 GB，行为模型×精度，列为 推理 / 训练）")
    print("=" * 62)
    print("  %-12s %10s %10s" % ("模型 / 精度", "推理", "训练"))
    for params_b in (7, 13, 33, 70):
        for prec in ("fp32", "fp16", "int8"):
            _, infer = vram(params_b, PREC_BYTES[prec], MODE_OVERHEAD["infer"])
            _, train = vram(params_b, PREC_BYTES[prec], MODE_OVERHEAD["train"])
            print("  %-12s %9.1f %10.1f" % ("%gB %s" % (params_b, prec.upper()), infer, train))
    print("-" * 62)
    print("精度越低越省；训练比推理吃得多 —— 这就是「显存不够」的算术。")


def main():
    ap = argparse.ArgumentParser(description="显存账本：算一个模型要多少显存")
    ap.add_argument("--params", type=float, default=7, help="模型参数量（单位 B，十亿），默认 7")
    ap.add_argument("--prec", default="fp16", choices=PREC_BYTES.keys(), help="精度，默认 fp16")
    ap.add_argument("--mode", default="infer", choices=MODE_OVERHEAD.keys(), help="推理 / 训练，默认 infer")
    ap.add_argument("--table", action="store_true", help="横扫各规模与精度，看总账")
    a = ap.parse_args()
    if a.params <= 0:
        ap.error("参数量必须是正数")
    if a.table:
        table()
    else:
        report(a.params, a.prec, a.mode)


if __name__ == "__main__":
    main()
