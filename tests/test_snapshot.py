import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from snapshot import load_snapshot, save_snapshot
class SnapshotTests(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"s.json"; save_snapshot(p,[{"fdle_id":"1"}]); self.assertEqual(load_snapshot(p)[0]["fdle_id"],"1")
    def test_corrupt_fails(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"s.json"; p.write_text("not json");
            with self.assertRaises(ValueError): load_snapshot(p)
if __name__ == "__main__": unittest.main()
