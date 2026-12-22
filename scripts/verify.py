# SPDX-FileCopyrightText: 2026 Pedro Sordo Martínez <amurlaniakea@gmail.com>
# SPDX-License-Identifier: AGPL-3.0-or-later
import unittest
from fractions import Fraction
from itertools import combinations, product
from math import gcd

def z(n): return (n + 1) // 2 if n % 2 else -n // 2
def zigzag(top):
    for s in range(2, top + 1):
        for j in range(1, s):
            p = j if s % 2 == 0 else s - j
            if gcd(p, s - p) == 1:
                yield Fraction(p, s - p)

class Cantor(unittest.TestCase):
    def test_hotel(self):
        self.assertEqual({n + 1 for n in range(1, 100)}, set(range(2, 101)))
        self.assertEqual({2 * n for n in range(1, 51)}, set(range(2, 101, 2)))
    def test_primes_injective(self):
        r = [p ** n for p, n in product((2, 3, 5, 7, 11), range(1, 20))]
        self.assertEqual(len(r), len(set(r)))
    def test_z(self):
        self.assertEqual({z(n) for n in range(201)}, set(range(-100, 101)))
    def test_q(self):
        q = list(zigzag(40))
        self.assertEqual(len(q), len(set(q)))
        self.assertTrue({Fraction(a, b) for a in range(1, 9) for b in range(1, 9)} <= set(q))
    def test_diagonal(self):
        for rows in product(product((0, 1), repeat=3), repeat=3):
            self.assertNotIn(tuple(1 - rows[i][i] for i in range(3)), rows)
    def test_cantor_length(self):
        iv = [(Fraction(0), Fraction(1))]
        for n in range(11):
            self.assertEqual((len(iv), sum(b - a for a, b in iv)), (2 ** n, Fraction(2, 3) ** n))
            iv = [s for a, b in iv for s in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
    def test_power_set(self):
        for n in range(4):
            v = range(n)
            p = [frozenset(c) for k in range(n + 1) for c in combinations(v, k)]
            self.assertEqual(len(p), 2 ** n)
            for f in product(p, repeat=n):
                self.assertNotIn(frozenset(x for x in v if x not in f[x]), f)

if __name__ == "__main__":
    unittest.main()
