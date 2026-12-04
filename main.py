"""Command-line demo.

Usage: python main.py ROOM "YYYY-MM-DD HH:MM" DURATION_MINUTES
Example: python main.py A-101 "2026-12-05 11:00" 121
"""
import sys
from datetime import datetime

from smart_campus.checker import check_availability
from smart_campus.sample_data import BLOCKED_ROOMS, BOOKINGS, NOW


def main(argv):
    if len(argv) != 4:
        print(__doc__)
        return 2
    room = argv[1]
    start = datetime.strptime(argv[2], "%Y-%m-%d %H:%M")
    try:
        duration = int(argv[3])
    except ValueError:
        duration = argv[3]
    result = check_availability(room, start, duration, BOOKINGS, BLOCKED_ROOMS, NOW)
    status = "AVAILABLE" if result.available else "NOT AVAILABLE"
    print(f"{status}: {result.message}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
