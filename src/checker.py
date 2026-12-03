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
    if duration <= 0 or duration > MAX_DURATION:
        return False, "Invalid duration."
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
