# Smart Campus Room Availability Checker

Checks whether a campus room can be booked for a requested slot.
All bookings are **fictional** (see `smart_campus/sample_data.py`).

## Requirements
- Python 3.10+ (no external packages)

## Run
```bash
python main.py A-101 "2026-12-05 15:00" 60
python main.py A-101 "2026-12-05 15:00" 121
```

## Test
```bash
python -m unittest -v
```

## Acceptance criteria
- AC1: start time is in the future.
- AC2: duration is > 0 and <= 120 minutes.
- AC3: overlapping bookings are unavailable (adjacent intervals are allowed).
- AC4: blocked room is unavailable.
- AC5: result is clear; bookings remain unchanged.
- AC6: invalid inputs show understandable feedback.

## Workflow
Issue -> branch (`fix/...`, `test/...`) -> commit referencing the issue -> pull request -> human review -> merge.
Direct pushes to `main` are not allowed.
