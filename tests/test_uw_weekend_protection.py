import unittest
from datetime import date
from planowanie_sluzb_tkinter_v450 import DutyPlannerApp
class UwWeekendTests(unittest.TestCase):
 def setUp(self):self.app=object.__new__(DutyPlannerApp)
 def test_friday_protects_saturday_and_sunday(self):
  self.assertEqual({date(2027,1,16),date(2027,1,17)},self.app.vacation_adjacent_nonworking_days(date(2027,1,15)))
 def test_monday_protects_both_preceding_days(self):
  self.assertEqual({date(2027,1,16),date(2027,1,17)},self.app.vacation_adjacent_nonworking_days(date(2027,1,18)))
 def test_midweek_does_not_protect_unrelated_weekend(self):
  self.assertEqual(set(),self.app.vacation_adjacent_nonworking_days(date(2027,1,12)))
 def test_month_boundary_and_planning_override(self):
  self.app._new_year_eve_types={2026:"saturday"}
  self.assertEqual({date(2027,1,1),date(2027,1,2),date(2027,1,3)},self.app.vacation_adjacent_nonworking_days(date(2026,12,31)))
