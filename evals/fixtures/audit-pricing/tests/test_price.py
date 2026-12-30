import unittest
from decimal import Decimal
from price import total

class PricingTests(unittest.TestCase):
    def test_premium(self):
        self.assertEqual(total(120, True), Decimal("102.00"))

    def test_regular(self):
        self.assertGreater(total(120, False), 0)

    def test_positive(self):
        self.assertGreaterEqual(total(80, True), 0)
