"""Week 07 测试：显存账本的行为测试。零依赖，python test_vram_budget.py 直接跑。"""

import unittest
import vram_budget as vb


class TestVramBudget(unittest.TestCase):

    def test_weight_7b_fp16(self):
        # 7B × 2 字节 = 14e9 字节 = 14e9 / 1024^3 ≈ 13.0 GB
        weight, _ = vb.vram(7, 2, 1.2)
        self.assertAlmostEqual(weight, 14e9 / 1024**3, places=6)

    def test_weight_scales_linear(self):
        w7, _ = vb.vram(7, 2, 1.2)
        w14, _ = vb.vram(14, 2, 1.2)
        self.assertAlmostEqual(w14, w7 * 2, places=6)

    def test_precision_halves(self):
        # FP16 的权重正好是 FP32 的一半
        w32, _ = vb.vram(7, 4, 1.2)
        w16, _ = vb.vram(7, 2, 1.2)
        self.assertAlmostEqual(w16, w32 / 2, places=6)

    def test_int8_quarter_of_fp32(self):
        w32, _ = vb.vram(7, 4, 1.2)
        w8, _ = vb.vram(7, 1, 1.2)
        self.assertAlmostEqual(w8, w32 / 4, places=6)

    def test_need_includes_overhead(self):
        weight, need = vb.vram(7, 2, vb.MODE_OVERHEAD["train"])
        self.assertAlmostEqual(need, weight * 3.5, places=6)

    def test_train_heavier_than_infer(self):
        _, infer = vb.vram(70, 2, vb.MODE_OVERHEAD["infer"])
        _, train = vb.vram(70, 2, vb.MODE_OVERHEAD["train"])
        self.assertGreater(train, infer)

    def test_fits_picks_smallest(self):
        # 7B FP16 推理约 15.6 GB → 最小装得下的是 24GB
        _, need = vb.vram(7, 2, 1.2)
        self.assertEqual(vb.fits(need), 24)

    def test_fits_tiny(self):
        self.assertEqual(vb.fits(1.0), 6)

    def test_fits_none_when_huge(self):
        # 70B FP32 训练远超 80GB
        _, need = vb.vram(70, 4, 3.5)
        self.assertIsNone(vb.fits(need))

    def test_prec_bytes_map(self):
        self.assertEqual(vb.PREC_BYTES, {"fp32": 4, "fp16": 2, "bf16": 2, "int8": 1})

    def test_mode_overhead_map(self):
        self.assertEqual(vb.MODE_OVERHEAD, {"infer": 1.2, "train": 3.5})


if __name__ == "__main__":
    unittest.main(verbosity=2)
