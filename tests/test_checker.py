import copy
import unittest
from datetime import datetime

from smart_campus.checker import check_availability
from smart_campus.sample_data import BLOCKED_ROOMS, BOOKINGS, NOW

FUTURE = datetime(2026, 12, 5, 15, 0)


def check(room="A-101", start=FUTURE, duration=60):
    return check_availability(room, start, duration, BOOKINGS, BLOCKED_ROOMS, NOW)


class TestAcceptanceCriteria(unittest.TestCase):
    def test_ac1_past_start_rejected(self):
        r = check(start=datetime(2026, 12, 3, 10, 0))
        self.assertFalse(r.available)
        self.assertIn("future", r.message)

    def test_ac2_zero_duration_rejected(self):
        r = check(duration=0)
        self.assertFalse(r.available)
        self.assertIn("greater than 0", r.message)

    def test_ac2_120_minutes_allowed(self):
        self.assertTrue(check(duration=120).available)

    def test_ac2_121_minutes_rejected_with_clear_message(self):
        # Regression test for Issue #2 (feedback improved in Issue #1).
        r = check(duration=121)
        self.assertFalse(r.available)
        self.assertIn("121 minutes", r.message)
        self.assertIn("maximum is 120 minutes", r.message)
        self.assertNotEqual("Invalid duration.", r.message)

    def test_ac2_121_minutes_rejected_even_if_slot_free(self):
        # Free slot, so rejection can only come from the duration rule.
        r = check(start=datetime(2026, 12, 6, 8, 0), duration=121)
        self.assertFalse(r.available)

    def test_ac3_overlap_unavailable(self):
        r = check(start=datetime(2026, 12, 5, 10, 30), duration=30)
        self.assertFalse(r.available)
        self.assertIn("already booked", r.message)

    def test_ac3_adjacent_interval_available(self):
        # 11:00 starts exactly when the 10:00-11:00 booking ends.
        r = check(start=datetime(2026, 12, 5, 11, 0), duration=60)
        self.assertTrue(r.available)

    def test_ac4_blocked_room_unavailable(self):
        r = check(room="C-303")
        self.assertFalse(r.available)
        self.assertIn("blocked", r.message)

    def test_ac5_bookings_unchanged(self):
        before = copy.deepcopy(BOOKINGS)
        check(duration=121)
        check(start=datetime(2026, 12, 5, 10, 30), duration=30)
        check(duration=60)
        self.assertEqual(before, BOOKINGS)

    def test_ac6_non_integer_duration(self):
        r = check(duration="abc")
        self.assertFalse(r.available)
        self.assertIn("whole number", r.message)


if __name__ == "__main__":
    unittest.main()
