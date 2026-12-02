import unittest
from datetime import date
from planowanie_sluzb_tkinter_v450 import DutyPlannerApp
class RnWeekTests(unittest.TestCase):
 def test_skibinski_second_week_is_blocked(self):
  self.assertTrue(DutyPlannerApp.rn_week_allows_auto(date(2027,1,8),[date(2027,1,3)]))
  self.assertFalse(DutyPlannerApp.rn_week_allows_auto(date(2027,1,24),[date(2027,1,3)]))
 def test_month_boundary_and_manual_multiple_weeks(self):
  self.assertTrue(DutyPlannerApp.rn_week_allows_auto(date(2027,1,1),[date(2026,12,31)]))
  self.assertFalse(DutyPlannerApp.rn_week_allows_auto(date(2027,1,25),[date(2027,1,4),date(2027,1,24)]))
