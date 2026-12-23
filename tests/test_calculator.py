import unittest

from calculator import calculate


class CalculateTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate(8, 4, "add"), 12)

    def test_subtract(self):
        self.assertEqual(calculate(8, 4, "subtract"), 4)

    def test_multiply(self):
        self.assertEqual(calculate(8, 4, "multiply"), 32)

    def test_divide(self):
        self.assertEqual(calculate(8, 4, "divide"), 2)

    def test_divide_by_zero(self):
        with self.assertRaisesRegex(ValueError, "Делить на ноль нельзя"):
            calculate(8, 0, "divide")


if __name__ == "__main__":
    unittest.main()
