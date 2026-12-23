import unittest
import importlib.util
import math

@unittest.skipUnless(importlib.util.find_spec('qiskit') and importlib.util.find_spec('qiskit_aer'),'optional Qiskit Aer dependencies unavailable')
class AerTests(unittest.TestCase):
    def test_fold_gate_counts_and_seed(self):
        from sensing.aer_backend import AerSampler,NoiseConfig
        a=AerSampler(NoiseConfig(0,0,0),42)
        for n in (1,2,3):
            for scale in (1,3,5):
                c=a.compiled('ghz',n,scale)
                self.assertIs(c,a.compiled('ghz',n,scale))
                self.assertEqual(c.count_ops()['h'],2*scale)
                self.assertEqual(c.count_ops()['rz'],n*scale)
                self.assertEqual(c.count_ops().get('cx',0),2*(n-1)*scale)
                self.assertEqual(a.sample('ghz',n,0,scale,256,33),256)
                self.assertEqual(a.sample('ghz',n,math.pi/n,scale,256,33),0)
        self.assertEqual(a.sample('ghz',2,.4,3,1024,1337),a.sample('ghz',2,.4,3,1024,1337))
    def test_separate_noise_and_rz(self):
        from sensing.aer_backend import AerSampler,NoiseConfig,build_noise
        from qiskit import QuantumCircuit
        config=NoiseConfig(.001,.02,.03)
        self.assertEqual(set(build_noise(config).noise_instructions),{'cx','h'})
        self.assertEqual(set(build_noise(NoiseConfig(.001,.02,.03,True)).noise_instructions),{'cx','h','rz'})
        # Depolarization strength 1 on CX makes that pair maximally mixed;
        # one-qubit Ramsey has no CX and is unaffected.
        a=AerSampler(NoiseConfig(0,1,0),42)
        self.assertEqual(a.sample('ramsey',1,0,1,1000,33),1000)
        self.assertLess(abs(a.sample('ghz',2,0,1,4096,33)/4096-.5),.05)
    def test_cli_smoke(self):
        import tempfile,json
        from pathlib import Path
        from sensing.__main__ import main
        with tempfile.TemporaryDirectory() as d:
            main(['--shots','100','--repeats','2','--max-n','2','--seed','12','--out',d])
            r=json.loads((Path(d)/'run.json').read_text());self.assertEqual(r['simulated_shots'],10400)
            self.assertTrue((Path(d)/'fisher_information.png').stat().st_size>1000)
