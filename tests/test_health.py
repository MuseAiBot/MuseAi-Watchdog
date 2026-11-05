import sys, unittest
from datetime import datetime, timezone, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from check_health import needs_catchup
class HealthTests(unittest.TestCase):
    def test_missing_needs_catchup(self): self.assertTrue(needs_catchup(None))
    def test_fresh_success_does_not(self):
        now=datetime.now(timezone.utc); self.assertFalse(needs_catchup({"status":"success","at":now.isoformat()}, now=now))
    def test_old_success_does(self):
        now=datetime.now(timezone.utc); old=(now-timedelta(hours=26)).isoformat(); self.assertTrue(needs_catchup({"status":"success","at":old}, now=now))
if __name__ == "__main__": unittest.main()
