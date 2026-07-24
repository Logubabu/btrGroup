import unittest
from datetime import datetime, timedelta

from alarm_clock import resolve_alarm_datetime


class ResolveAlarmDatetimeTests(unittest.TestCase):
    def test_full_datetime_in_future_is_used_as_is(self):
        now = datetime(2026, 7, 24, 9, 0, 0)
        target = "2026-07-24 10:30"

        result = resolve_alarm_datetime(target, now)

        self.assertEqual(result, datetime(2026, 7, 24, 10, 30, 0))

    def test_full_datetime_in_past_raises_error(self):
        now = datetime(2026, 7, 24, 9, 0, 0)
        target = "2026-07-24 08:30"

        with self.assertRaises(ValueError):
            resolve_alarm_datetime(target, now)

    def test_time_only_uses_same_day_when_future(self):
        now = datetime(2026, 7, 24, 9, 0, 0)
        target = "10:30"

        result = resolve_alarm_datetime(target, now)

        self.assertEqual(result, datetime(2026, 7, 24, 10, 30, 0))

    def test_time_only_rolls_to_next_day_when_time_has_passed(self):
        now = datetime(2026, 7, 24, 9, 0, 0)
        target = "08:30"

        result = resolve_alarm_datetime(target, now)

        self.assertEqual(result, datetime(2026, 7, 25, 8, 30, 0))


if __name__ == "__main__":
    unittest.main()
