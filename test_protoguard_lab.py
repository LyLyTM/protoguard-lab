import unittest
from fractions import Fraction

import protoguard_lab as pg


class TestProtoGuardCensus(unittest.TestCase):
    def test_gcr_gain(self):
        self.assertEqual(pg.gcr_gain_points(), Fraction(948, 10))

    def test_gcr_ratio(self):
        self.assertEqual(pg.gcr_ratio(), Fraction(989, 41))
        self.assertAlmostEqual(float(pg.gcr_ratio()), 24.12, places=2)

    def test_failure_cut(self):
        self.assertAlmostEqual(float(pg.failure_cut_relative()), 0.9885, places=4)
        self.assertAlmostEqual(float(pg.failure_ratio()), 87.18, places=2)

    def test_external_gap(self):
        self.assertEqual(pg.external_gap_points(), Fraction(763, 10))
        self.assertAlmostEqual(float(pg.external_over_skills()), 5.51, places=2)

    def test_time(self):
        self.assertEqual(pg.time_saved_seconds(), Fraction(202))
        self.assertAlmostEqual(float(pg.time_remaining()), 0.1907, places=4)
        self.assertAlmostEqual(float(pg.speedup()), 5.24, places=2)

    def test_token(self):
        self.assertEqual(pg.token_remaining(), Fraction(85, 1000))
        self.assertAlmostEqual(float(pg.token_ratio()), 11.76, places=2)

    def test_tokens_per_second(self):
        self.assertAlmostEqual(float(pg.tokens_per_second_ratio()), 0.4457, places=4)

    def test_cost_per_success(self):
        self.assertAlmostEqual(
            float(pg.cost_per_success_ratio(pg.token_remaining())), 0.003524, places=6)
        self.assertAlmostEqual(
            float(pg.cost_per_success_ratio(pg.time_remaining())), 0.007906, places=6)

    def test_worst_setting_bound(self):
        self.assertEqual(pg.worst_setting_lower_bound(10), Fraction(89, 100))
        self.assertEqual(pg.worst_setting_lower_bound(20), Fraction(78, 100))
        self.assertLess(pg.worst_setting_lower_bound(100), 0)

    def test_best_skills_bound(self):
        self.assertEqual(pg.best_skills_setting_upper_bound(10), Fraction(41, 100))
        self.assertEqual(pg.best_skills_setting_upper_bound(100), Fraction(1))

    def test_min_denominators(self):
        self.assertEqual(pg.min_denominator(4.1), (2, 49))
        self.assertEqual(pg.min_denominator(98.9), (86, 87))
        self.assertEqual(pg.min_denominator(22.6), (7, 31))

    def test_zero_violation_upper_shrinks(self):
        self.assertGreater(pg.zero_violation_upper(50), pg.zero_violation_upper(1000))
        self.assertAlmostEqual(pg.zero_violation_upper(100), 0.0370, places=3)

    def test_rounding_bounds(self):
        lo, hi = pg.rounding_bounds_gcr_ratio()
        self.assertLess(lo, pg.gcr_ratio())
        self.assertGreater(hi, pg.gcr_ratio())

    def test_wilson_contains_point(self):
        lo, hi = pg.wilson(86, 87)
        self.assertLess(lo, 86 / 87)
        self.assertGreater(hi, 86 / 87)


if __name__ == "__main__":
    unittest.main()
