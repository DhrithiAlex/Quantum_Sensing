import unittest
import numpy as np
from sensing.experiment import cfi,sem_summary,sweep,zne_intercept
from sensing.__main__ import parse

class FringeSampler:
    def sample(self,probe,n,theta,scale,shots,seed_simulator):
        p=(1+np.cos(n*theta))/2
        return np.random.default_rng(seed_simulator).binomial(shots,p)

class ExperimentTests(unittest.TestCase):
    def test_estimators(self):
        self.assertAlmostEqual(zne_intercept([.7,.5,.3]),.8)
        self.assertAlmostEqual(zne_intercept([.2,.2,.2]),.2)
        self.assertAlmostEqual(cfi([.55,.5,.45],.05),4)
        self.assertIsNone(cfi([-0.01,.5,.2],.05));self.assertIsNone(cfi([.2,0,.4],.05))
        self.assertAlmostEqual(sem_summary([1,3,None])['sem'],1)
        self.assertEqual(sem_summary([1,3,None])['valid_repeats'],2)
        self.assertIsNone(sem_summary([None,1])['sem'])
    def test_reproducibility_and_shots(self):
        params=dict(shots=1000,repeats=3,max_n=2,seed=42)
        a=sweep(FringeSampler(),FringeSampler(),**params);b=sweep(FringeSampler(),FringeSampler(),**params)
        self.assertEqual(a,b);self.assertEqual(a['simulated_shots'],156000)
        seeds=[q['seed_simulator'] for r in a['replicates'] for q in r['queries']]
        self.assertEqual(len(seeds),len(set(seeds)));self.assertNotEqual(a,sweep(FringeSampler(),FringeSampler(),**{**params,'seed':43}))
        self.assertEqual(a['summary'][-1]['ideal_qfi'],4)
        self.assertEqual(a['summary'][-2]['ideal_qfi'],2)
    def test_cli(self):
        a=parse(['--shots','100','--repeats','2','--max-n','2','--seed','5','--out','results/test','--include-rz-noise'])
        self.assertEqual((a.shots,a.repeats,a.max_n,a.seed),(100,2,2,5));self.assertTrue(a.include_rz_noise)
