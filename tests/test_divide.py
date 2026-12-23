import unittest
from app.divide import safe_divide


class TestDivide(unittest.TestCase):
    def test_safe_divide_normal(self) -> None:
        self.assertEqual(safe_divide(20, 4), 5.0)

    def test_safe_divide_zero_raises(self) -> None:
        with self.assertRaises(ValueError):
            safe_divide(10, 0)


if __name__ == "__main__":
    unittest.main()
