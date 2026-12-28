"""Week 08 参考实现的行为测试：python test_wifi_budget.py"""

import io
import unittest
from contextlib import redirect_stdout

import wifi_budget as w


class TestWifiBudget(unittest.TestCase):

    def test_signal_same_when_closer_is_stronger(self):
        self.assertGreater(w.signal("5", 1, 0), w.signal("5", 8, 0))

    def test_signal_drops_with_walls(self):
        self.assertGreater(w.signal("5", 4, 0), w.signal("5", 4, 2))

    def test_24ghz_beats_5ghz_through_walls(self):
        self.assertGreater(w.signal("2.4", 8, 2), w.signal("5", 8, 2))

    def test_5ghz_beats_24ghz_close(self):
        self.assertGreater(w.throughput("5", 2, 0), w.throughput("2.4", 2, 0))

    def test_signal_clamped(self):
        self.assertEqual(w.signal("6", 15, 4), -95)
        self.assertEqual(w.signal("2.4", 1, 0), -34)

    def test_tier_boundaries(self):
        self.assertEqual(w.tier(-45)[2], "最高档")
        self.assertEqual(w.tier(-58)[2], "高速档")
        self.assertEqual(w.tier(-65)[2], "中速档")
        self.assertEqual(w.tier(-72)[2], "降速档")
        self.assertEqual(w.tier(-82)[2], "低速档")
        self.assertEqual(w.tier(-92)[2], "临界档")

    def test_tier_frac_decreases(self):
        fracs = [w.tier(r)[0] for r in (-45, -55, -65, -72, -82, -92)]
        self.assertEqual(fracs, sorted(fracs, reverse=True))

    def test_far_many_walls_24ghz_still_best(self):
        self.assertGreater(w.throughput("2.4", 10, 3), w.throughput("5", 10, 3))
        self.assertGreater(w.throughput("2.4", 10, 3), w.throughput("6", 10, 3))

    def test_devices_share_time(self):
        one = w.throughput("5", 3, 0, devices=1)
        six = w.throughput("5", 3, 0, devices=6)
        self.assertAlmostEqual(one / six, 6.0, places=6)

    def test_legacy_penalty(self):
        fast = w.throughput("5", 3, 0, devices=4, legacy=False)
        slow = w.throughput("5", 3, 0, devices=4, legacy=True)
        self.assertAlmostEqual(fast / slow, 7.0 / 4.0, places=6)

    def test_throughput_positive(self):
        for band in w.BANDS:
            self.assertGreater(w.throughput(band, 15, 4), 0)

    def test_report_output(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rssi, rate = w.report("5", 8, 2, 6, True)
        out = buf.getvalue()
        self.assertEqual(rssi, w.signal("5", 8, 2))
        self.assertIn("dBm", out)
        self.assertIn("估算实际", out)
        self.assertIn("老慢设备", out)
        self.assertGreater(rate, 0)

    def test_table_output(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            w.table()
        out = buf.getvalue()
        self.assertIn("2.4 GHz", out)
        self.assertIn("5 GHz", out)
        self.assertIn("8m / 2墙", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
