# Code review

## Part A — Human review (reviewer posts these on the PR, "Files changed" tab)

Reviewer: <Reviewer name> · Author: <Author name>

| # | File:line | Comment (post on GitHub) | Author response |
|---|---|---|---|
| 1 | `smart_campus/checker.py:49-51` | The message is clear and uses `MAX_DURATION_MINUTES` instead of hard-coding 120, good. Question: should the hint say "1-120" or "up to 120"? AC2 says `> 0`, so "1-120" matches only for whole minutes — OK because line 40 enforces `int`. | Agreed, kept "1-120" because durations are whole minutes. |
| 2 | `tests/test_checker.py:29-35` | Asserting on substrings (`"121 minutes"`, `"maximum is 120 minutes"`) rather than the full string is good — test won't break on wording polish. Can you also add a test proving a free slot is still rejected, so we know the rejection comes from the duration rule and not an overlap? | Added `test_ac2_121_minutes_rejected_even_if_slot_free` (line 37). |
| 3 | `smart_campus/checker.py` (whole file) | Checked: no change to the overlap check, blocked-room check or order of validations; `sample_data.py` untouched. AC5 still covered by `test_ac5_bookings_unchanged`. | — |

**Security:** no secrets, no new inputs, value echoed is a validated `int`.
**Readability:** small diff, constant reused.
**Regression coverage:** 0 / 120 / 121 / overlap / adjacent / blocked all covered.

**Decision:** ✅ Approve — all ACs of #1 and #2 met, 10/10 tests pass.

---

## Part B — Simulated AI-agent review (read-only)

Tool: <AI tool name, version, model — e.g. Claude, model claude-opus-5-5>
Prompt given to the AI:
> Review this PR diff in read-only mode. Do not modify files. Review it three times, as (1) a security reviewer, (2) a performance reviewer, (3) a test reviewer. For each finding give file:line, severity (high/medium/low/info) and the evidence.

Input: `evidence/05_pr_diff.txt`

| # | Role | File:line | Finding | Severity | Verification done by human | Classification |
|---|---|---|---|---|---|---|
| 1 | Security | `checker.py:49` | User-supplied value is echoed in the message. Could allow injection if shown in a web page. | Low | Line 40 rejects anything that is not `int` before line 49 runs; tested with `"abc"` → "whole number" message. An int cannot carry markup. | **Unsupported** (risk does not apply) |
| 2 | Security | diff | No secrets, tokens or new permissions in the diff. `.gitignore` excludes `.env`, `*.key`, `credentials.json`. | Info | `git diff main` reviewed; `.gitignore` read. | **Confirmed** |
| 3 | Performance | `checker.py:46-52` | Change adds only string formatting on the error path; no extra loops or I/O. No regression. | Info | Diff shows no changes to loop on lines 57-58. | **Confirmed** |
| 4 | Tests | `test_checker.py:29` | Missing very large value test (e.g. 99999). | Low | Ran `python main.py A-101 "2026-12-05 15:00" 99999` → rejected with correct message. Behavior is fine; test is optional (same branch as 121). | **Confirmed** (nice-to-have, not added — out of scope) |
| 5 | Tests | `test_checker.py` | Negative duration (-5) is not tested. | Low | Ran with `-5` → "greater than 0" message. Covered by same branch as the existing 0-minute test. | **Confirmed** (low value) |
| 6 | Tests | `main.py:18` | CLI crashes with a traceback on a badly formatted date (`strptime` raises `ValueError`). | Medium | Read code: `datetime.strptime` is not wrapped in try/except. Pre-existing, not part of this PR. | **Unverified** for this PR → open a separate issue, do not fix here |

Rule followed: no AI finding was accepted without checking it against the code or by running it.
