import unittest
from cart import total

class TestCart(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(total([10, 5.5]), 15.5)
    def test_ten_percent(self):
        self.assertEqual(total([100]), 100)
        self.assertEqual(total([100], 10), 90)
    def test_empty(self):
        self.assertEqual(total([]), 0)

if __name__ == "__main__":
    unittest.main()
