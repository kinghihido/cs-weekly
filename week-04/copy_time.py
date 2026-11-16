"""Week 04 参考实现：一张「复制账单」——顺序时间和随机时间分开算。零依赖，只用标准库。

用法：
    python copy_time.py                              # NVMe 复制 8GB 电影
    python copy_time.py --media hdd                  # 换成机械硬盘
    python copy_time.py --media hdd --size 2 --files 10000   # HDD 搬 1 万个小文件

它不读你的硬盘，只是把讲义第 01 节两张表算出来 —— 让你看见
「顺序速度差 30 倍，随机速度差 2000 倍」是怎么堆出来的。
"""

import argparse

SEQ_MBPS = {"hdd": 120, "sata": 530, "nvme": 3500, "ram": 20000}   # 顺序读写 MB/s
FILES_PER_SEC = {"hdd": 100, "sata": 30000, "nvme": 150000, "ram": 200000}  # 4KB 随机 IOPS 近似


def bill(media, size_gb, files=0):
    """返回 [(项目, 秒)]：大文件的顺序搬运 + 小文件的随机搬运。"""
    items = []
    if size_gb > 0:
        items.append((f"顺序复制 {size_gb}GB", size_gb * 1024 / SEQ_MBPS[media]))
    if files > 0:
        items.append((f"随机搬 {files} 个 4KB 小文件", files / FILES_PER_SEC[media]))
    return items


def fmt(sec):
    """把秒数翻译成人话。"""
    if sec < 1: return f"{sec * 1000:.0f} ms"
    if sec < 90: return f"{sec:.1f} 秒"
    if sec < 5400: return f"{sec / 60:.1f} 分钟"
    return f"{sec / 3600:.1f} 小时"


def report(media, size_gb, files):
    items = bill(media, size_gb, files)
    print(f"设备：{media}（顺序 {SEQ_MBPS[media]} MB/s · 随机约 {FILES_PER_SEC[media]} IOPS）")
    print("-" * 46)
    total = 0
    for name, sec in items:
        total += sec
        bar = "#" * max(2, min(30, round(sec / max(1, max(s for _, s in items)) * 30)))
        print(f"{name:<24}{fmt(sec):>9}  {bar}")
    print("-" * 46)
    print(f"合计：{fmt(total)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="一张复制账单：顺序时间 + 随机时间")
    ap.add_argument("--media", choices=list(SEQ_MBPS), default="nvme", help="存储设备")
    ap.add_argument("--size", type=float, default=8, help="大文件总大小（GB）")
    ap.add_argument("--files", type=int, default=0, help="额外搬运的 4KB 小文件个数")
    a = ap.parse_args()
    report(a.media, a.size, a.files)
