"""Smart Campus Room Availability Checker.

Checks whether a room can be booked for a requested time slot.
All data is fictional. The checker never modifies existing bookings.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta

MAX_DURATION_MINUTES = 120


@dataclass(frozen=True)
class Booking:
    room: str
    start: datetime
    end: datetime


@dataclass(frozen=True)
class Result:
    available: bool
    message: str


def _overlaps(start_a, end_a, start_b, end_b):
    # Adjacent intervals (end == start) do NOT overlap.
    return start_a < end_b and start_b < end_a


def check_availability(room, start, duration_minutes, bookings, blocked_rooms, now):
    """Return a Result for the requested slot.

    AC1: start time must be in the future.
    AC2: duration must be > 0 and <= 120 minutes.
    AC3: overlapping bookings make the room unavailable.
    AC4: a blocked room is unavailable.
    AC5: result is clear; bookings remain unchanged.
    AC6: invalid inputs give understandable feedback.
    """
    if not isinstance(duration_minutes, int) or isinstance(duration_minutes, bool):
        return Result(False, "Duration must be a whole number of minutes.")
    if start <= now:
        return Result(False, "Start time must be in the future.")
    if duration_minutes <= 0:
        return Result(False, "Duration must be greater than 0 minutes.")
    if duration_minutes > MAX_DURATION_MINUTES:
        return Result(
            False,
            f"Duration is too long: you requested {duration_minutes} minutes, "
            f"but the maximum is {MAX_DURATION_MINUTES} minutes. "
            f"Please choose 1-{MAX_DURATION_MINUTES} minutes.",
        )
    if room in blocked_rooms:
        return Result(False, f"Room {room} is blocked and cannot be booked.")

    end = start + timedelta(minutes=duration_minutes)
    for b in bookings:
        if b.room == room and _overlaps(start, end, b.start, b.end):
            return Result(
                False,
                f"Room {room} is already booked from "
                f"{b.start:%H:%M} to {b.end:%H:%M}.",
            )
    return Result(True, f"Room {room} is available from {start:%H:%M} to {end:%H:%M}.")
