import unittest

from calculator import total_cents


class TotalTests(unittest.TestCase):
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
