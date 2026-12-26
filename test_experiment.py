import unittest
from experiment import sweep


class PrefixTest(unittest.TestCase):
    def test_minimum_prefix(self):
        for seed in [1, 42, 300]:
            err = sweep(seed)
            self.assertTrue((err[:5] > 1e-3).all())
            self.assertTrue((err[5:] < 1e-12).all())
