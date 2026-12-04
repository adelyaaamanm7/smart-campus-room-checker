# PR: Clearer feedback for duration > 120 minutes + regression tests

**Branch:** `fix/duration-feedback` → `main`
**Fixes #1 · Closes #2**

## Problem
A 121-minute request returned `Invalid duration.` with no explanation of the limit (AC6).

## Changes
| File | Change |
|---|---|
| `smart_campus/checker.py` | Only the message for `duration > 120` changed (lines 46-52). Rule, order of checks and booking logic untouched. |
| `tests/test_checker.py` | +2 regression tests for 121 minutes. |

Diff: 2 files, +19 / -1. No changes to `sample_data.py` (fictional data unchanged).

## Before / after
| Input | Before | After |
|---|---|---|
| A-101, 2026-12-05 15:00, 121 min | `NOT AVAILABLE: Invalid duration.` | `NOT AVAILABLE: Duration is too long: you requested 121 minutes, but the maximum is 120 minutes. Please choose 1-120 minutes.` |



## Test evidence
Command: `python -m unittest -v`
- Baseline (main): 8 tests, OK — `evidence/01_baseline_tests.txt`
- This branch: 10 tests, OK — `evidence/03_after_tests.txt`
- Manual boundary runs (0 / 120 / 121, overlap, adjacent, blocked) — `evidence/04_after_boundary_runs.txt`

## Risks
- Low. Only a user-facing string changed. Any client that matched the exact text `Invalid duration.` would break; none exist in this repo.
- The message echoes the user's number back; it is an `int` (checked on line 40), so no injection risk.

## Checklist
- [x] Linked to issues
- [x] Focused diff, no secrets, no unrelated changes
- [x] Tests pass locally
- [ ] Human review approved (not self-approved)
