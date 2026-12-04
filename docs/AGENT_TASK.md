# Background-agent task (hypothetical) — Issue #2

## Task prompt for the agent
> You are a background coding agent working on the repository `smart-campus-room-checker`.
> Goal: add regression tests for Issue #2 — a 121-minute booking request must be rejected with a message that contains the requested value and the 120-minute maximum.
> Work on a new branch `agent/test-121-minutes` created from the latest `main`.
> Only edit `tests/test_checker.py`. Use only the fictional data in `smart_campus/sample_data.py`.
> Run `python -m unittest -v` and include the full output.
> Return: the branch, the diff, the test log, and a pull request description linking Issue #2.
> Do not merge, do not deploy, do not push to `main`.

## Boundaries
| | Allowed | Forbidden |
|---|---|---|
| Files | Read: whole repo. Write: `tests/test_checker.py` only | Editing `checker.py`, `sample_data.py`, CI config, `.gitignore` |
| Commands | `git` (branch, add, commit, push to own branch), `python -m unittest` | `git push origin main`, force push, `pip install`, any deploy command |
| Data | Fictional bookings in repo | Real campus data, production database |
| Secrets | none needed | Reading/writing `.env`, tokens, keys |
| Runtime | Isolated cloud sandbox, Python 3.10+, no network except Git remote, 15-minute limit | Production servers, external APIs |

## Required output
1. Branch `agent/test-121-minutes`
2. Diff (expected: only `tests/test_checker.py`)
3. Test log with all tests passing
4. PR into `main` with description: problem, changed files, test evidence, risks, `Closes #2`

## Human approval gate
1. Reviewer checks that the diff touches only `tests/test_checker.py`.
2. Reviewer runs `python -m unittest -v` locally and compares with the agent's log.
3. Reviewer confirms the test fails if the rule is broken (e.g. temporarily set `MAX_DURATION_MINUTES = 121` → test must fail), then reverts.
4. Branch protection: `main` requires 1 human approval + passing tests. The agent cannot approve its own PR.
5. Human merges. If any gate fails → **NO MERGE**, comment with the reason, PR stays open.

## Rollback
- Before merge: close the PR and delete the branch.
- After merge: `git revert <merge-commit>` in a new PR, reviewed the same way. No force-push on `main`.
