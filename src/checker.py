"""Smart Campus Room Availability Checker (fictional data only)."""
from datetime import datetime, timedelta

MAX_DURATION = 120

# Fictional bookings: room -> list of (start, end)
BOOKINGS = {
    "A101": [(datetime(2030, 1, 10, 10, 0), datetime(2030, 1, 10, 11, 0))],
    "B202": [],
}
BLOCKED_ROOMS = {"C303"}


def validate_request(start, duration, now=None):
    """Return (ok, message). AC1, AC2, AC6."""
    now = now or datetime.now()
    if start <= now:
        return False, "Start time must be in the future."
        if duration > MAX_DURATION:
        return False, (f"Duration {duration} minutes exceeds the maximum of "
                       f"{MAX_DURATION} minutes. Please choose 1-{MAX_DURATION} minutes.")
    if duration <= 0:
        return False, "Duration must be at least 1 minute."
    return True, "OK"


def check_availability(room, start, duration, now=None):
    """Return (available, message). Never modifies BOOKINGS (AC5)."""
    ok, msg = validate_request(start, duration, now)
    if not ok:
        return False, msg
    if room in BLOCKED_ROOMS:
        return False, "Room is blocked."
    end = start + timedelta(minutes=duration)
    for b_start, b_end in BOOKINGS.get(room, []):
        if start < b_end and b_start < end:  # strict overlap; adjacent allowed
            return False, "Room is already booked for this time."
    return True, "Room is available."

    def test_duration_zero_message_is_specific(self):
        ok, msg = checker.check_availability("B202", T(12), 0, NOW)
        self.assertFalse(ok)
        self.assertIn("at least 1", msg)

    def test_duration_1_accepted(self):
        ok, _ = checker.check_availability("B202", T(12), 1, NOW)
        self.assertTrue(ok)
