"""copy_time.py 的行为测试 —— 核心逻辑零依赖，unittest 跑起来不到一秒。"""

import unittest
from copy_time import bill, fmt, SEQ_MBPS, FILES_PER_SEC


class TestBill(unittest.TestCase):
    def test_seq_only(self):
        items = bill("nvme", 8)
        self.assertEqual(len(items), 1)
        self.assertAlmostEqual(items[0][1], 8 * 1024 / 3500, places=6)

    def test_random_only(self):
        items = bill("sata", 0, files=10000)
        self.assertEqual(len(items), 1)
        self.assertAlmostEqual(items[0][1], 10000 / 30000, places=6)

    def test_both_parts_sum(self):
        items = bill("hdd", 2, files=500)
        self.assertAlmostEqual(sum(s for _, s in items), 2 * 1024 / 120 + 500 / 100, places=6)

    def test_hdd_random_dwarfs_seq(self):
        """搬 1 万个小文件时，HDD 的随机部分应远大于它顺序搬同样体量。"""
        seq, rnd = bill("hdd", 2.048, files=10000)
        self.assertGreater(rnd[1], seq[1] * 3)

    def test_ssd_beats_hdd_on_random(self):
        hdd = bill("hdd", 0, files=10000)[0][1]
        nvme = bill("nvme", 0, files=10000)[0][1]
        self.assertGreater(hdd / nvme, 1000)

    def test_fmt_units(self):
        self.assertEqual(fmt(0.4), "400 ms")
        self.assertEqual(fmt(30), "30.0 秒")
        self.assertEqual(fmt(600), "10.0 分钟")
        self.assertEqual(fmt(7200), "2.0 小时")


class TestTables(unittest.TestCase):
    def test_every_medium_strictly_faster_than_hdd(self):
        for m in SEQ_MBPS:
            self.assertGreaterEqual(SEQ_MBPS[m], SEQ_MBPS["hdd"])
            self.assertGreaterEqual(FILES_PER_SEC[m], FILES_PER_SEC["hdd"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
