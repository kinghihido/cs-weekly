"""Week 08 参考实现：Wi-Fi 信号账 —— 距离、墙和排队怎么把网速吃掉。零依赖，只用标准库。

用法：
    python wifi_budget.py                                        # 默认 5GHz / 4米 / 1面墙 / 1台设备
    python wifi_budget.py --band 5 --distance 8 --walls 2        # 卧室隔两堵墙的场景
    python wifi_budget.py --band 2.4 --distance 8 --walls 2 --devices 6 --legacy
    python wifi_budget.py --table                                # 横扫距离 × 墙数，看三个频段对比

核心就几行：信号(dBm) = -(基准 + 每米衰减 + 每面墙衰减)，再按信号档位改速率、按设备数分时间。
与网页版 DEMO 02 使用同一套简化参数，仅用于建立直觉，不是实测值。
"""

import argparse
import math

BASE_FREE = 34                 # 1 米无遮挡时的近似信号强度（取负后为 dBm）
OVERHEAD = 0.55                # 协议开销：实际吞吐约为物理速率的一半
LEGACY_SLOTS = 3               # 一台老/远设备额外占用的「说话时间」份数
BANDS = {
    "2.4": {"rate": 300,  "per_m": 2.2, "wall": 8},
    "5":   {"rate": 1200, "per_m": 3.6, "wall": 14},
    "6":   {"rate": 2400, "per_m": 4.2, "wall": 16},
}
TIERS = [                      # (信号下限 dBm, 速率比例, 物理速率上限 Mbps, 档位名)
    (-50, 1.00, 99999, "最高档"), (-60, 0.80, 99999, "高速档"), (-67, 0.55, 99999, "中速档"),
    (-75, 0.30, 99999, "降速档"), (-85, 0.12, 99999, "低速档"), (-999, 0.04, 12, "临界档"),
]


def signal(band, distance, walls):
    """估算接收信号强度 dBm（负数，越接近 0 越强）。"""
    b = BANDS[band]
    loss = BASE_FREE + b["per_m"] * (distance - 1) + b["wall"] * walls
    return max(-95, min(-30, -int(math.floor(loss + 0.5))))


def tier(rssi):
    """信号落到哪一档：返回 (速率比例, 物理速率上限, 档位名)。"""
    for floor, frac, cap, name in TIERS:
        if rssi >= floor:
            return frac, cap, name
    return TIERS[-1][1], TIERS[-1][2], TIERS[-1][3]


def throughput(band, distance, walls, devices=1, legacy=False):
    """估算单台设备的实际吞吐 Mbps：信号档位 × 协议开销 ÷ 排队份数。"""
    frac, cap, _ = tier(signal(band, distance, walls))
    slots = devices + (LEGACY_SLOTS if legacy else 0)
    return min(BANDS[band]["rate"] * frac, cap) * OVERHEAD / slots


def fmt(mbps):
    return "%.2f Gbps" % (mbps / 1000) if mbps >= 1000 else "%.0f Mbps" % mbps


def report(band, distance, walls, devices, legacy):
    rssi = signal(band, distance, walls)
    frac, cap, name = tier(rssi)
    rate = throughput(band, distance, walls, devices, legacy)
    print("Wi-Fi 信号账 · %s GHz / %d 米 / %d 面墙 / %d 台设备%s" %
          (band, distance, walls, devices, " + 老慢设备" if legacy else ""))
    print("=" * 58)
    print("  接收信号：%d dBm（%s）" % (rssi, name))
    print("  标称上限：%s → 本档物理速率约 %s" % (fmt(BANDS[band]["rate"]), fmt(min(BANDS[band]["rate"] * frac, cap))))
    print("  估算实际：%s（已扣协议开销与排队）" % fmt(rate))
    verdict = "体验较差，建议挪近或换频段" if rssi < -70 else ("还能用，但别隔更多墙" if rssi < -60 else "信号充足，体验应该不错")
    print("  结论：%s" % verdict)
    return rssi, rate


def table():
    print("距离 × 墙数 → 单设备估算实际吞吐（Mbps，1 台设备）")
    print("=" * 62)
    print("  %-12s %10s %10s %10s" % ("场景", "2.4 GHz", "5 GHz", "6 GHz"))
    for distance, walls in [(1, 0), (3, 0), (4, 1), (6, 1), (8, 2), (10, 3)]:
        vals = [throughput(b, distance, walls) for b in ("2.4", "5", "6")]
        print("  %-12s %10.0f %10.0f %10.0f" % ("%dm / %d墙" % (distance, walls), *vals))
    print("-" * 62)
    print("看 8m/2墙 那一行：5GHz 穿墙掉得比 2.4GHz 狠，但近距离 5GHz 快得多。")


def main():
    ap = argparse.ArgumentParser(description="Wi-Fi 信号账：距离、墙与排队怎么吃掉网速")
    ap.add_argument("--band", default="5", choices=BANDS.keys(), help="频段，默认 5")
    ap.add_argument("--distance", type=int, default=4, help="与路由器的距离（米），默认 4")
    ap.add_argument("--walls", type=int, default=1, help="隔墙数，默认 1")
    ap.add_argument("--devices", type=int, default=1, help="同时在线设备数，默认 1")
    ap.add_argument("--legacy", action="store_true", help="是否有一台老旧/很远的慢设备")
    ap.add_argument("--table", action="store_true", help="横扫距离 × 墙数，看三频段对比")
    a = ap.parse_args()
    if a.distance < 1 or a.walls < 0 or a.devices < 1:
        ap.error("距离≥1、墙数≥0、设备数≥1")
    if a.table:
        table()
    else:
        report(a.band, a.distance, a.walls, a.devices, a.legacy)


if __name__ == "__main__":
    main()
