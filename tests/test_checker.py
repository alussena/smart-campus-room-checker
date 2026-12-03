import copy
import unittest
from datetime import datetime

from src import checker

NOW = datetime(2030, 1, 1, 8, 0)
T = lambda h, m=0: datetime(2030, 1, 10, h, m)


class BaselineTests(unittest.TestCase):
    def test_start_in_past_rejected(self):
        ok, _ = checker.check_availability("B202", datetime(2029, 1, 1), 60, NOW)
        self.assertFalse(ok)

    def test_duration_zero_rejected(self):
        ok, msg = checker.check_availability("B202", T(12), 0, NOW)
        self.assertFalse(ok)
        self.assertTrue(msg)

    def test_duration_120_accepted(self):
        ok, _ = checker.check_availability("B202", T(12), 120, NOW)
        self.assertTrue(ok)

    def test_duration_121_rejected(self):
        ok, _ = checker.check_availability("B202", T(12), 121, NOW)
        self.assertFalse(ok)

        def test_duration_121_message_is_specific(self):
        """Issue #2: message must name the limit (AC6)."""
        ok, msg = checker.check_availability("B202", T(12), 121, NOW)
        self.assertFalse(ok)
        self.assertIn("120", msg)
        self.assertIn("121", msg)

    def test_overlap_unavailable(self):
        ok, _ = checker.check_availability("A101", T(10, 30), 30, NOW)
        self.assertFalse(ok)

    def test_adjacent_after_allowed(self):
        ok, _ = checker.check_availability("A101", T(11), 30, NOW)
        self.assertTrue(ok)

    def test_adjacent_before_allowed(self):
        ok, _ = checker.check_availability("A101", T(9), 60, NOW)
        self.assertTrue(ok)

    def test_blocked_room_unavailable(self):
        ok, _ = checker.check_availability("C303", T(12), 60, NOW)
        self.assertFalse(ok)

    def test_bookings_unchanged(self):
        before = copy.deepcopy(checker.BOOKINGS)
        checker.check_availability("A101", T(10, 30), 30, NOW)
        checker.check_availability("B202", T(12), 60, NOW)
        self.assertEqual(before, checker.BOOKINGS)


if __name__ == "__main__":
    unittest.main()
