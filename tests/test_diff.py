import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from diff import find_new
class DiffTests(unittest.TestCase):
    def test_new_id(self):
        self.assertEqual(find_new([{"fdle_id":"2"}], [{"fdle_id":"1"}]), [{"fdle_id":"2"}])
    def test_same_id_not_new(self):
        self.assertEqual(find_new([{"fdle_id":"1","name":"changed"}], [{"fdle_id":"1"}]), [])
if __name__ == "__main__": unittest.main()
