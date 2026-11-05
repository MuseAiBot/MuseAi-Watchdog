import sys, tempfile, unittest, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from config import validate_config
class ConfigTests(unittest.TestCase):
    def test_blank_time_rejected(self):
        with self.assertRaises(ValueError): validate_config({"daily_time":"","area":{"mode":"expanded","zip":"1"}})
    def test_expanded_zip_accepted(self): self.assertTrue(validate_config({"daily_time":"07:00","area":{"mode":"expanded","zip":"33426"}}))
if __name__ == "__main__": unittest.main()
