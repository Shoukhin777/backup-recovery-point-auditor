# Created and owned by Shoukhin.
import unittest
from tool import audit
def ds(i="a",limit=200):return dict(id=i,max_age_seconds=limit)
def b(a=850,z=900,v=True,i="a"):return dict(dataset=i,captured_at=a,completed_at=z,verified=v)
def run(backups,datasets=None):return audit(dict(as_of=1000,datasets=[ds()] if datasets is None else datasets,backups=backups))
class Tests(unittest.TestCase):
    def test_boundary(self):self.assertTrue(run([b(800,900)])["passed"])
    def test_stale_capture(self):
        x=run([b(799,999)]);self.assertEqual(x["datasets"][0]["status"],"stale")
    def test_unverified(self):
        x=run([b(v=False)]);self.assertFalse(x["passed"]);self.assertEqual(x["datasets"][0]["unverified_observations"],1)
    def test_select_newest_capture(self):
        x=run([b(900,950),b(850,999),b(990,1000,False)])
        self.assertEqual(x["datasets"][0]["captured_at"],900)
    def test_tie(self):self.assertEqual(run([b(850,900),b(850,950)])["datasets"][0]["completed_at"],950)
    def test_missing_dataset(self):
        x=run([b()],[ds(),ds("b")]);self.assertFalse(x["passed"]);self.assertEqual(x["datasets"][1]["status"],"missing")
    def test_zero(self):self.assertTrue(run([b(1000,1000)],[ds(limit=0)])["passed"])
    def test_invalid(self):
        for backups in ([b(100,99)],[b(1000,1001)],[b(v=1)],[b(i="unknown")],[b(-1,1)]):
            with self.assertRaises(ValueError):run(backups)
        with self.assertRaises(ValueError):run([],[ds(),ds()])
