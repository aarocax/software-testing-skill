"""Independent, deterministic examples that support the rubric, not responses from a model."""
from __future__ import annotations

from collections import Counter
from decimal import Decimal
from itertools import combinations, product
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "evals/fixtures"


class TestOracles(unittest.TestCase):
    def test_bva_both_partition_boundaries_and_business_oracle(self):
        target = {x + offset for x in (0, 1, 4999, 5000, 100000, 100001) for offset in (-1, 0, 1)}
        expected = {-1, 0, 1, 2, 4998, 4999, 5000, 5001, 99999, 100000, 100001, 100002}
        self.assertEqual(target, expected)
        def business(amount, member):
            if not 1 <= amount <= 100000:
                return "ERROR"
            if amount >= 5000 and member:
                return "GRATIS"
            return "PAGO"
        for x in (-1, 0, 100001, 100002):
            for member in (False, True):
                self.assertEqual(business(x, member), "ERROR")
        self.assertEqual(business(4999, True), "PAGO")
        self.assertEqual(business(5000, False), "PAGO")
        self.assertEqual(business(5000, True), "GRATIS")
        self.assertEqual(business(100000, True), "GRATIS")

    def test_mcdc_independent_minimum(self):
        universe = list(product((False, True), repeat=3))
        suite = [(False, True, False), (True, True, False), (True, False, False), (False, True, True)]
        def out(t):
            a,b,c = t
            return (a and b) or c
        def obligations(candidate):
            return {i for x,y in combinations(candidate,2) for i in range(3)
                    if out(x)!=out(y) and [j for j in range(3) if x[j]!=y[j]]==[i]}
        self.assertEqual([out(x) for x in suite], [False, True, False, True])
        self.assertEqual(obligations(suite), {0,1,2})
        self.assertFalse(any(obligations(s)=={0,1,2} for s in combinations(universe,3)))

    def test_pairwise_feasibility_and_minimum(self):
        universe = list(product(("web","movil"), ("invitado","registrado"), ("tarjeta","factura")))
        valid = [x for x in universe if x[1:] != ("invitado","factura")]
        solution = [
            ("web","invitado","tarjeta"),
            ("movil","invitado","tarjeta"),
            ("web","registrado","factura"),
            ("movil","registrado","factura"),
            ("web","registrado","tarjeta"),
        ]
        def pairs(rows):
            return {(i,j,r[i],r[j]) for r in rows for i,j in combinations(range(3),2)}
        self.assertEqual((len(universe),len(valid),len(universe)-len(valid)),(8,6,2))
        self.assertEqual(len(pairs(valid)),11)
        self.assertEqual(pairs(solution),pairs(valid))
        self.assertTrue(set(solution) <= set(valid))
        self.assertFalse(any(pairs(s)==pairs(valid) for s in combinations(valid,4)))

    def test_pass_rate_denominators(self):
        self.assertAlmostEqual(72 / (72+4)*100, 94.73684210526316)
        self.assertEqual(72/80*100,90)
        self.assertEqual(72+4+4,80)

    def test_fixture_pricing_intentionally_contains_boundary_fault(self):
        code = runpy.run_path(str(FIXTURES/"audit-pricing"/"price.py"))
        total = code["total"]
        # These checks confirm the deliberately inconsistent fixture, not product correctness.
        self.assertEqual(total(100, True), Decimal("100"))
        self.assertNotEqual(total(100, True), Decimal("85.00"))
        self.assertEqual(total(120, True), Decimal("102.00"))
        self.assertGreater(Decimal("102"), 0)  # weak nonpremium oracle cannot distinguish
        self.assertGreaterEqual(Decimal("0"), 0)

    def test_fixture_shipping_expected_defect_and_invalid(self):
        fee = runpy.run_path(str(FIXTURES/"execute-shipping"/"shipping.py"))["fee"]
        self.assertEqual(fee(1,"standard"),400)
        self.assertEqual(fee(1000,"standard"),700)
        self.assertNotEqual(fee(1000,"standard"),400)
        self.assertEqual(fee(1000,"express"),1000)
        self.assertNotEqual(fee(1000,"express"),700)
        self.assertEqual(fee(1001,"standard"),700)
        for args in [(0,"standard"),(20001,"standard"),(1,"other")]:
            with self.assertRaises(ValueError):
                fee(*args)

    def test_fixture_clamp_invalid_does_not_raise(self):
        clamp = runpy.run_path(str(FIXTURES/"clamp"/"clamp.py"))["clamp"]
        self.assertEqual(clamp(5, 0, 10),5)
        self.assertEqual(clamp(5,10,0),10)
        for x,lo,hi in [(10,0,10),(-1,0,10),(12,0,10),(1,3,3)]:
            self.assertTrue(lo <= clamp(x,lo,hi) <= hi)
            self.assertEqual(clamp(clamp(x,lo,hi),lo,hi),clamp(x,lo,hi))


if __name__ == "__main__":
    unittest.main()
