import unittest
from datetime import date
from collections import defaultdict
from pathlib import Path
class RequiredRnSaveTests(unittest.TestCase):
 def run_guard(self,counts):
  source=(Path(__file__).resolve().parents[1]/"planowanie_sluzb_tkinter_v450.py").read_text(encoding="utf-8")
  start=source.index("            rn_counts_before_save =")
  end=source.index("            cur = self.conn.cursor()",start)
  code="\n".join(line[12:] for line in source[start:end].splitlines())
  env=dict(defaultdict=defaultdict,date=date,year=2027,month=1,month_days=3,rn_duty_ids={7},
   planned_context_entries=[(f"2027-01-{day:02d}",driver,7) for day,n in enumerate(counts,1) for driver in range(n)],
   required_rn_count_for_planning=lambda _:2)
  exec(code,env)
 def test_partial_rn_blocks_save_with_missing_date(self):
  with self.assertRaisesRegex(ValueError,"2027-01-02"):
   self.run_guard([2,1,2])
 def test_complete_rn_allows_save(self):
  self.run_guard([2,2,2])
