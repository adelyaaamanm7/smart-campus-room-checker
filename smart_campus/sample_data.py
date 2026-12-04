"""Fictional sample data. Do not replace with real campus data."""
from datetime import datetime

from .checker import Booking

NOW = datetime(2026, 12, 4, 9, 0)

BOOKINGS = [
    Booking("A-101", datetime(2026, 12, 5, 10, 0), datetime(2026, 12, 5, 11, 0)),
    Booking("A-101", datetime(2026, 12, 5, 13, 0), datetime(2026, 12, 5, 14, 30)),
    Booking("B-202", datetime(2026, 12, 5, 9, 0), datetime(2026, 12, 5, 12, 0)),
]

BLOCKED_ROOMS = {"C-303"}
