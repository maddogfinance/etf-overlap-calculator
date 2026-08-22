import math
import unittest

from etf_overlap import calculate_overlap


class CalculateOverlapTests(unittest.TestCase):
    def test_synthetic_example(self):
        result = calculate_overlap(
            {"AUR": 40, "BCN": 25, "CDR": 20, "DLT": 10, "ECH": 5},
            {"AUR": 20, "BCN": 30, "FIR": 25, "GRV": 15, "HBR": 10},
        )

        self.assertEqual(result.weight_overlap, 45.0)
        self.assertEqual(result.shared_count, 2)
        self.assertEqual(result.count_overlap_percent, 40.0)
        self.assertEqual([position.security_id for position in result.shared], ["BCN", "AUR"])

    def test_fractional_weights_preserve_units(self):
        result = calculate_overlap({"A": 0.4, "B": 0.6}, {"A": 0.2, "B": 0.25, "C": 0.55})
        self.assertAlmostEqual(result.weight_overlap, 0.45)

    def test_identifiers_are_normalized(self):
        result = calculate_overlap({"  brk.b ": 3.0}, {"BRK.B": 2.0})
        self.assertEqual(result.weight_overlap, 2.0)
        self.assertEqual(result.shared[0].security_id, "BRK.B")

    def test_empty_portfolios(self):
        result = calculate_overlap({}, {})
        self.assertEqual(result.weight_overlap, 0.0)
        self.assertEqual(result.count_overlap_percent, 0.0)

    def test_zero_weight_positions_are_ignored(self):
        result = calculate_overlap({"A": 0, "B": 100}, {"A": 0, "B": 25, "C": 75})
        self.assertEqual(result.weight_overlap, 25.0)
        self.assertEqual(result.shared_count, 1)
        self.assertEqual(result.portfolio_a_count, 1)

    def test_overlap_is_symmetric_and_inputs_are_not_modified(self):
        a = {"A": 60.0, "B": 40.0}
        b = {"A": 20.0, "C": 80.0}
        before_a, before_b = dict(a), dict(b)
        self.assertEqual(calculate_overlap(a, b).weight_overlap, calculate_overlap(b, a).weight_overlap)
        self.assertEqual(a, before_a)
        self.assertEqual(b, before_b)

    def test_disjoint_portfolios(self):
        result = calculate_overlap({"A": 100}, {"B": 100})
        self.assertEqual(result.weight_overlap, 0.0)
        self.assertEqual(result.shared_count, 0)

    def test_invalid_weights_are_rejected(self):
        invalid = (-1, math.inf, math.nan, True, "5")
        for value in invalid:
            with self.subTest(value=value):
                with self.assertRaises((TypeError, ValueError)):
                    calculate_overlap({"A": value}, {"A": 1})

    def test_sorting_is_deterministic(self):
        result = calculate_overlap({"Z": 1, "A": 1}, {"A": 1, "Z": 1})
        self.assertEqual([position.security_id for position in result.shared], ["A", "Z"])


if __name__ == "__main__":
    unittest.main()
