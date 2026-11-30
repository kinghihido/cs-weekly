"""test_crash_zoo.py —— 崩溃动物园的行为测试。零依赖，python -m unittest 即可跑。"""

import unittest

import crash_zoo


class TestDeathBook(unittest.TestCase):
    """剧本与演示的行为。"""

    def test_five_deaths(self):
        self.assertEqual(len(crash_zoo.DEATHS), 5)

    def test_each_death_has_label_and_human(self):
        for label, human in crash_zoo.DEATHS.values():
            self.assertTrue(label and human)

    def test_die_zerodiv(self):
        with self.assertRaises(ZeroDivisionError):
            crash_zoo.die("zerodiv")

    def test_die_index(self):
        with self.assertRaises(IndexError):
            crash_zoo.die("index")

    def test_die_key(self):
        with self.assertRaises(KeyError):
            crash_zoo.die("key")

    def test_die_recurse_is_recursionerror(self):
        with self.assertRaises(RecursionError):
            crash_zoo.die("recurse")

    def test_die_alarm(self):
        with self.assertRaises(RuntimeError):
            crash_zoo.die("alarm")


class TestSafeDemo(unittest.TestCase):
    """拦截式演示：程序死了，但参观者活着。"""

    def test_demo_returns_three_parts(self):
        for kind in crash_zoo.DEATHS:
            label, human, exc = crash_zoo.safe_demo(kind)
            self.assertEqual(label, crash_zoo.DEATHS[kind][0])
            self.assertTrue(human)
            self.assertTrue(exc.endswith("Error"))

    def test_demo_catches_everything(self):
        """任何剧本都不会让 safe_demo 自己抛异常 —— 这就是「崩溃被拦下」。"""
        for kind in crash_zoo.DEATHS:
            self.assertIsNotNone(crash_zoo.safe_demo(kind))

    def test_recurse_label(self):
        label, _, exc = crash_zoo.safe_demo("recurse")
        self.assertEqual(label, "栈溢出")
        self.assertEqual(exc, "RecursionError")


if __name__ == "__main__":
    unittest.main(verbosity=2)
