import unittest
from shipping import fee

class ShippingSmokeTests(unittest.TestCase):
    def test_standard_small(self):
        self.assertEqual(fee(1, "standard"), 400)
