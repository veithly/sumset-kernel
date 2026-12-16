from itertools import combinations
from random import Random
from unittest import TestCase
from sumset_kernel import kernel,decomposition
def sums(a,b):
    return frozenset(x+y for x in a for y in b)
class KernelTests(TestCase):
    def test_small(self):
        for s in ([],[1],[20,30],[1,1,1],[2,7,9]):
            self.assertIsNone(decomposition(s))
    def test_known(self):
        for s in ([-7,-3,1],[0,1,3,4],[5,11,15,21],[9,18,27,36]):
            self.assertEqual(sums(*decomposition(s)),set(s))
    def test_exhaustive(self):
        all_sets=[frozenset([0,*q]) for r in range(11)
                  for q in combinations(range(1,11),r)]
        truth=set()
        for a in all_sets[1:]:
            for b in all_sets[1:]:
                if max(a)+max(b)<=10:
                    s=sums(a,b)
                    truth.add(s)
                    u,v=kernel(s)
                    if min(s-{0}) in a:
                        self.assertTrue(u<=a and b<=v)
        for s in all_sets:
            hit=decomposition(s)
            self.assertEqual(hit is not None,s in truth)
            if hit:
                self.assertEqual(sums(*hit),s)
    def test_generated(self):
        rng=Random(23)
        for _ in range(100):
            a=rng.sample(range(-50,51),rng.randrange(2,6))
            b=rng.sample(range(-20,20),rng.randrange(2,6))
            s=sums(a,b)
            self.assertEqual(sums(*decomposition(s)),s)
