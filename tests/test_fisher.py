import unittest
import numpy as np
from fisher_reference import *
class TestFisher(unittest.TestCase):
    def test_midfringe(self):
        for n in range(1,7):
            self.assertAlmostEqual(observed_fisher(np.pi/(2*n),n,.2),.04*n*n)
            self.assertAlmostEqual(observed_fisher(np.pi/(2*n),n,1),n*n)
    def test_difference(self):
        n=6;v=.8;e=.05;t=np.pi/(2*n)
        dp=(probability(t+e,n,v)-probability(t-e,n,v))/(2*e)
        self.assertAlmostEqual(4*dp*dp,midfringe_difference(n,v,e))
    def test_reference_not_observed(self):
        self.assertAlmostEqual(inferred_ideal(.04,.2),1)
        self.assertTrue(np.isnan(inferred_ideal(.01,.01)))
        self.assertEqual(count_benchmark(2,.5,reps=20),count_benchmark(2,.5,reps=20))
