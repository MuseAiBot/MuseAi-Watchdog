import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from fetch import build_url, parse_response
class FetchTests(unittest.TestCase):
    def test_url(self): self.assertIn("mode=auto", build_url("a@b.test","Palm+Beach"))
    def test_csv(self): self.assertEqual(parse_response(b"PERSON_NBR,name\n1,A\n")[0]["PERSON_NBR"], "1")
    def test_empty_rejected(self):
        with self.assertRaises(ValueError): parse_response(b"")
if __name__ == "__main__": unittest.main()
