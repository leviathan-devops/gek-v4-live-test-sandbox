import unittest
from app.power import safe_power


class TestPower(unittest.TestCase):
    def test_safe_power_normal(self) -> None:
        self.assertEqual(safe_power(3, 4), 81)

    def test_safe_power_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            safe_power(2, -1)


if __name__ == "__main__":
    unittest.main()
