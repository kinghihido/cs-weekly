"""Week 06 参考实现：CPU 时间片轮转调度 —— 「同时运行」的错觉是怎么来的。零依赖，只用标准库。

用法：
    python round_robin.py                 # 默认三个任务、时间片 3ms，看轮转时间线
    python round_robin.py --quantum 1     # 调时间片，看切换次数与首次响应怎么变
    python round_robin.py --tradeoff      # 横扫 1/2/4/8/16ms，看总账

核心就几行：一个队列、一个时间片、跑不完就排回队尾。剩下的都是把账算给人看。
"""

import argparse

# 三个「程序」各自的 CPU 需求（毫秒）。名字沿用本期交互讲义里的场景。
TASKS = [("浏览器", 9), ("音乐", 5), ("下载", 12)]


def simulate(tasks, quantum):
    """时间片轮转：返回 (时间线, 首次响应表, 完成表)。
    时间线每项是 (任务名, 开始时刻, 运行时长)；跑不完的任务原样排回队尾。
    """
    queue = [[name, left] for name, left in tasks]   # [名字, 剩余时间]
    t = 0
    timeline, first, finish = [], {}, {}
    while queue:
        name, left = queue.pop(0)
        first.setdefault(name, t)                   # 第一次轮到它 = 首次响应时刻
        if left <= 0:                               # 零需求：不占时间片，直接记账
            finish[name] = t
            continue
        run = min(quantum, left)
        timeline.append((name, t, run))
        t += run
        left -= run
        if left > 0:
            queue.append([name, left])               # 没跑完，排回队尾，下次接着来
        else:
            finish[name] = t                         # 跑完了，记下完成时刻
    return timeline, first, finish


def count_switches(timeline):
    """上下文切换 = CPU 从任务 A 换成「不同」任务 B 的次数。
    同一个任务被切成多段、但下一段还是它自己，不算切换（没人可换）。"""
    switches, prev = 0, None
    for name, _, _ in timeline:
        if prev is not None and name != prev:
            switches += 1
        prev = name
    return switches


def stats(tasks, quantum):
    """把一轮调度算成三个数：切换次数、平均首次响应、完成时刻表。"""
    timeline, first, finish = simulate(tasks, quantum)
    switches = count_switches(timeline)
    avg_first = sum(first.values()) / len(first)
    return switches, avg_first, finish


def print_timeline(tasks, quantum):
    timeline, first, finish = simulate(tasks, quantum)
    print("CPU 轮转剧场 · 时间片 = %dms" % quantum)
    print("=" * 52)
    for name, start, run in timeline:
        bar = "#" * run
        extra = "（首次响应）" if first[name] == start else ""
        print("  %3d–%3dms  %-4s %-12s %s" % (start, start + run, name, bar, extra))
    print("-" * 52)
    sw, avg, _ = stats(tasks, quantum)
    print("  上下文切换：%d 次   平均首次响应：%.1fms   全部完成：%dms" % (sw, avg, max(finish.values())))


def print_tradeoff(tasks, quanta=(1, 2, 4, 8, 16)):
    print("时间片取舍总账（任务：%s）" % "、".join(n for n, _ in tasks))
    print("=" * 52)
    print("  时间片    切换次数    平均首次响应")
    for q in quanta:
        sw, avg, _ = stats(tasks, q)
        print("   %3dms      %2d 次        %5.1fms" % (q, sw, avg))
    print("-" * 52)
    print("时间片越小 → 切换越多、响应越快；越大则相反。OS 卡在中间取平衡。")


def main():
    ap = argparse.ArgumentParser(description="CPU 时间片轮转调度：拆穿「同时运行」的错觉")
    ap.add_argument("--quantum", type=int, default=3, help="时间片大小（毫秒），默认 3")
    ap.add_argument("--tradeoff", action="store_true", help="横扫多个时间片，看切换与响应的总账")
    a = ap.parse_args()
    if a.quantum <= 0:
        ap.error("时间片必须是正整数")
    if a.tradeoff:
        print_tradeoff(TASKS)
    else:
        print_timeline(TASKS, a.quantum)


if __name__ == "__main__":
    main()
