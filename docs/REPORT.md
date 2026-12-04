# Practice #13 — Team Workflow and Collaboration (Smart Campus)

**Course:** AI-Driven Software Engineering · **Student:** <Full name>, <ID> · **Class:** <day, time>
**AI tool:** <name, version, model>
**Repository:** https://github.com/adelyaaamanm7/smart-campus-room-checker <user>/smart-campus-room-checker

## Group
| Member | Role | Contribution (links) |
|---|---|---|
| Adelya| Author | Issue #1, branch `fix/duration-feedback`, commits <links>, PR #<n> |
| Ademi | Reviewer / Tester | Issue #2, review comments on PR #<n>, approval |


## Commit references
| | Commit | Message |
|---|---|---|
| Baseline (main) | 7b91b66	
 | chore: baseline Smart Campus Room Availability Checker |
| Fix | 56815b0 | fix: clearer validation message for duration > 120 minutes (Fixes #1) |
| Tests | ce683af | test: regression tests for 121-minute request (Closes #2) |
| Final (main after merge) | a8fdd6d	
 | Merge pull request #<n> |

_Get real IDs with `git log --oneline` after pushing — IDs change if you re-create commits._

## Evidence matrix
| Issue | Branch | Commits | PR | Reviewer | Test result |
|---|---|---|---|---|---|
| #1 | fix/duration-feedback | 56815b0 | #<n> | Ademi | 10/10 OK |
| #2 | fix/duration-feedback | ce683af | #<n> | Ademi | 10/10 OK |

## Test table
Command: `python -m unittest -v` (baseline: 8 tests OK; after: 10 tests OK)

| # | Case | Input | Expected | Observed | Pass |
|---|---|---|---|---|---|
| 1 | Duration 0 (AC2) | A-101, 12-05 15:00, 0 | Rejected, "greater than 0" | `Duration must be greater than 0 minutes.` | ✅ |
| 2 | Duration 120 (AC2) | A-101, 12-05 15:00, 120 | Available | `Room A-101 is available from 15:00 to 17:00.` | ✅ |
| 3 | Duration 121 — before | A-101, 12-05 15:00, 121 | Rejected, clear message | `Invalid duration.` (unclear) | ❌ (bug #1) |
| 4 | Duration 121 — after | A-101, 12-05 15:00, 121 | Rejected, shows 121 and max 120 | `Duration is too long: you requested 121 minutes, but the maximum is 120 minutes. Please choose 1-120 minutes.` | ✅ |
| 5 | Overlap (AC3) | A-101, 12-05 10:30, 30 | Unavailable | `Room A-101 is already booked from 10:00 to 11:00.` | ✅ |
| 6 | Adjacent interval (AC3) | A-101, 12-05 11:00, 60 | Available | `Room A-101 is available from 11:00 to 12:00.` | ✅ |
| 7 | Blocked room (AC4) | C-303, 12-05 15:00, 60 | Unavailable | `Room C-303 is blocked and cannot be booked.` | ✅ |
| 8 | Bookings unchanged (AC5) | several checks | List equal before/after | `test_ac5_bookings_unchanged ... ok` | ✅ |
| 9 | Mutation check | set limit to 121 | New tests fail | `FAILED (failures=2)`; reverted → OK | ✅ |

Raw output: `evidence/01_baseline_tests.txt`, `02_before_121.txt`, `03_after_tests.txt`, `04_after_boundary_runs.txt`, `05_pr_diff.txt`.

## Review decision checklist
- [x] Issue is clear and linked to the PR
- [x] Diff is focused; no secrets or unrelated changes
- [x] Required tests pass and evidence is visible
- [x] Reviewer questions are answered
- [ ] Human reviewer approves before merge ← tick after real approval on GitHub
- If any gate fails → **NO MERGE**, leave the PR open, write the blocker here.

## AI review & background-agent plan
See `docs/REVIEW.md` (Part B) and `docs/AGENT_TASK.md`.

## Reflection
Splitting the work into an issue, a branch and a PR kept the change small: the diff is one message and two tests, so the reviewer could check it in minutes and confirm that booking logic was not touched. The reviewer's question led to an extra test that proves the 121-minute rejection comes from the duration rule and not from an overlap. The AI review produced six findings, but one (injection through the message) did not hold up once we checked that the value is always a validated integer, and one (CLI crash on bad dates) was real but outside this PR — so it went to a new issue instead of growing the diff. Requiring human approval before merge meant no AI claim and no unreviewed code reached `main`.
