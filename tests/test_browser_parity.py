"""Independent Python/JavaScript numerical parity of the browser binary-fringe model."""
import json,subprocess,unittest
from pathlib import Path
from fisher_reference import observed_fisher,midfringe_difference
ROOT=Path(__file__).resolve().parents[1]
class BrowserParity(unittest.TestCase):
    def test_reference_parity(self):
        data=json.loads(subprocess.check_output(['node',str(ROOT/'tests/test_browser_model.cjs'),'--grid'],text=True))
        self.assertEqual(len(data),150)
        for r in data:
            n,V,e=r['n'],r['V'],r['epsilon']
            self.assertAlmostEqual(r['finite'],midfringe_difference(n,V,e),places=9)
            for point in r['curve']:
                self.assertAlmostEqual(point['fisher'],observed_fisher(point['theta'],n,V),places=8)
if __name__=='__main__':unittest.main()
