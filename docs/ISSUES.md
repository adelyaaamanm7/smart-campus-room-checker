# Issues (copy into GitHub → Issues → New issue)

---

## Issue #1 — Improve feedback for invalid duration > 120 minutes

**Labels:** `bug`, `ux`, `validation` · **Assignee:** <Author name> · **Linked:** #2

### Current behavior
Requesting room A-101 at 2026-12-05 15:00 for **121 minutes** returns:
```
NOT AVAILABLE: Invalid duration.
```
The user is not told what is wrong or what the allowed range is (violates AC6).

### Steps to reproduce
1. `python main.py A-101 "2026-12-05 15:00" 121`
2. Observe the message `Invalid duration.`

### Expected behavior
The message states the requested value and the allowed range, e.g.
`Duration is too long: you requested 121 minutes, but the maximum is 120 minutes. Please choose 1-120 minutes.`

### Acceptance criteria
- [ ] A 121-minute request is still rejected (AC2).
- [ ] The message contains the requested value and the 120-minute maximum (AC6).
- [ ] 0 and 120 minutes behave exactly as before.
- [ ] Booking decisions and fictional booking data are unchanged (AC5).

### Out of scope
Changing the 120-minute limit, overlap rules, blocked-room rules or data.

---

## Issue #2 — Add a regression test for a 121-minute request

**Labels:** `test`, `regression` · **Assignee:** <Reviewer/Tester name> · **Linked:** #1

### Current behavior
No automated test covers a duration of 121 minutes, so the message (or the rule itself) can change silently.

### Expected behavior
`tests/test_checker.py` contains tests that fail if a 121-minute request is accepted or if the message loses the requested value / maximum.

### Acceptance criteria
- [ ] Test: 121 minutes → `available == False`.
- [ ] Test: message contains `121 minutes` and `maximum is 120 minutes`.
- [ ] Test: 121 minutes is rejected even when the slot is free (rejection comes from the duration rule).
- [ ] Existing tests (0, 120, overlap, adjacent, blocked, bookings unchanged) still pass.

---

## Board (Projects → Board, or just the issue list)

| Issue | Owner | Labels | Status |
|---|---|---|---|
| #1 Improve feedback for duration > 120 | Author | bug, ux, validation | Todo → In progress → In review → Done |
| #2 Regression test for 121 minutes | Tester | test, regression | Todo → In progress → In review → Done |
