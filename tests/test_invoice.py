import unittest
from app.invoice import net_balance


class TestInvoice(unittest.TestCase):
    def test_net_balance(self) -> None:
        self.assertEqual(net_balance(100, 25), 75)


if __name__ == "__main__":
    unittest.main()
