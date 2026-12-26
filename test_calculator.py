import unittest

from calculator import total_cents


class TotalTests(unittest.TestCase):
    def test_percentage_discount(self):
        self.assertEqual(total_cents(499, 3, discount=0), 1497)
        self.assertEqual(total_cents(499, 3, discount=10), 1347)
        self.assertEqual(total_cents(499, 3, discount=100), 0)

    def test_round_once_after_multiplying(self):
        self.assertEqual(total_cents(1, 1, discount=51), 0)
        self.assertEqual(total_cents(1, 1, discount=50), 1)
        self.assertEqual(total_cents(1, 2, discount=50), 1)

    def test_discount_requires_whole_percent(self):
        for discount in [True, 2.5, "10"]:
            with self.subTest(discount=discount), self.assertRaises(TypeError):
                total_cents(100, 1, discount)

    def test_invalid_discount(self):
        for discount in [-1, 101]:
            with self.subTest(discount=discount), self.assertRaises(ValueError):
                total_cents(100, 1, discount)

    def test_line_total(self):
        self.assertEqual(total_cents(499, 3), 1497)
        self.assertEqual(total_cents(0, 1), 0)

    def test_invalid_values(self):
        for args in [(-1, 1), (100, 0), (100, -2)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                total_cents(*args)

    def test_non_integer_inputs(self):
        for args in [(1.5, 1), (100, True)]:
            with self.subTest(args=args), self.assertRaises(TypeError):
                total_cents(*args)
