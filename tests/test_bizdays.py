import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bizdays import business_days  # noqa: E402


class TestBusinessDays(unittest.TestCase):
    def test_single_weekday(self):
        self.assertEqual(business_days("2026-12-14", "2026-12-14"), 1)  # Monday

    def test_single_weekend_day(self):
        self.assertEqual(business_days("2026-12-13", "2026-12-13"), 0)  # Sunday

    def test_weekend_only_range(self):
        self.assertEqual(business_days("2026-12-12", "2026-12-13"), 0)  # Sat-Sun

    def test_full_week(self):
        self.assertEqual(business_days("2026-12-14", "2026-12-20"), 5)  # Mon-Sun

    def test_two_weeks(self):
        self.assertEqual(business_days("2026-12-07", "2026-12-20"), 10)

    def test_friday_to_monday(self):
        self.assertEqual(business_days("2026-12-11", "2026-12-14"), 2)

    def test_month_boundary(self):
        # Mon 2026-11-30 .. Fri 2026-12-04
        self.assertEqual(business_days("2026-11-30", "2026-12-04"), 5)

    def test_invalid_order(self):
        with self.assertRaises(ValueError):
            business_days("2026-12-15", "2026-12-14")

    def test_holiday_on_weekday_excluded(self):
        self.assertEqual(
            business_days("2026-12-21", "2026-12-25", holidays=["2026-12-25"]), 4
        )

    def test_holiday_on_weekend_no_effect(self):
        self.assertEqual(
            business_days("2026-12-14", "2026-12-20", holidays=["2026-12-19"]), 5
        )

    def test_holiday_outside_range_no_effect(self):
        self.assertEqual(
            business_days("2026-12-14", "2026-12-18", holidays=["2027-01-01"]), 5
        )

    def test_multiple_and_duplicate_holidays(self):
        self.assertEqual(
            business_days(
                "2026-12-21", "2027-01-01",
                holidays=["2026-12-24", "2026-12-25", "2026-12-25", "2027-01-01"],
            ),
            7,
        )

    def test_empty_holidays_list(self):
        self.assertEqual(business_days("2026-12-14", "2026-12-20", holidays=[]), 5)

    def test_invalid_order_with_holidays(self):
        with self.assertRaises(ValueError):
            business_days("2026-12-15", "2026-12-14", holidays=["2026-12-14"])


if __name__ == "__main__":
    unittest.main()
