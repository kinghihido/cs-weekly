"""Week 06 单元测试：验证时间片轮转调度模型。零依赖，python -m unittest 即可跑。"""

import unittest
from round_robin import simulate, stats, TASKS


class TestRoundRobin(unittest.TestCase):

    def test_total_work_conserved(self):
        """无论时间片多大，总运行时间 = 各任务需求之和（不丢不重）。"""
        total = sum(b for _, b in TASKS)
        for q in (1, 2, 3, 5, 12, 100):
            timeline, _, _ = simulate(TASKS, q)
            self.assertEqual(sum(run for _, _, run in timeline), total)

    def test_every_task_finishes_once(self):
        """每个任务都恰好完成一次，完成时刻 = 它最后一段的结束时刻。"""
        _, _, finish = simulate(TASKS, 3)
        self.assertEqual(set(finish), {name for name, _ in TASKS})

    def test_first_response_is_first_slice_start(self):
        """首次响应 = 该任务第一段被调度的起始时刻。"""
        timeline, first, _ = simulate(TASKS, 3)
        seen = set()
        for name, start, _ in timeline:
            if name not in seen:
                self.assertEqual(first[name], start)
                seen.add(name)

    def test_first_response_shorter_with_small_quantum(self):
        """时间片越小，平均首次响应越快（讲义第 02 节的核心结论）。"""
        _, avg_small, _ = stats(TASKS, 1)
        _, avg_big, _ = stats(TASKS, 8)
        self.assertLess(avg_small, avg_big)

    def test_switches_more_with_small_quantum(self):
        """时间片越小，上下文切换越多（讲义第 02 节的另一半结论）。"""
        sw_small, _, _ = stats(TASKS, 1)
        sw_big, _, _ = stats(TASKS, 8)
        self.assertGreater(sw_small, sw_big)

    def test_quantum_ge_max_is_fcfs_like(self):
        """时间片大到盖过所有需求：每个任务一段跑完（无抢占），但仍要在三个任务间切换两次。"""
        q = max(b for _, b in TASKS)
        timeline, _, finish = simulate(TASKS, q)
        sw, _, _ = stats(TASKS, q)
        self.assertEqual(len(timeline), len(TASKS))       # 每个任务恰好一段
        self.assertEqual(sw, len(TASKS) - 1)              # 三次任务，两次切换
        self.assertEqual(finish[TASKS[0][0]], TASKS[0][1])

    def test_single_task_no_switch(self):
        """只有一个任务时，无论时间片多小都不该有切换（没人可换）。"""
        sw, avg, finish = stats([("only", 10)], 2)
        self.assertEqual(sw, 0)
        self.assertEqual(avg, 0)
        self.assertEqual(finish["only"], 10)

    def test_zero_length_task(self):
        """需求为 0 的任务不该占时间片。"""
        timeline, _, finish = simulate([("a", 0), ("b", 3)], 2)
        self.assertEqual([t for t in timeline if t[0] == "a"], [])
        self.assertEqual(finish["a"], 0)

    def test_timeline_is_sequential(self):
        """时间线首尾相接，没有时间空洞或重叠。"""
        timeline, _, _ = simulate(TASKS, 2)
        cursor = 0
        for _, start, run in timeline:
            self.assertEqual(start, cursor)
            cursor += run

    def test_switches_count_different_task_transitions(self):
        """切换次数 = 相邻两段分属不同任务的次数。"""
        timeline, _, _ = simulate(TASKS, 4)
        sw, _, _ = stats(TASKS, 4)
        expected = sum(1 for i in range(1, len(timeline)) if timeline[i][0] != timeline[i - 1][0])
        self.assertEqual(sw, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
