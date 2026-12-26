# From plan to tested change with Claude Code (90-minute lesson)

**Disclosure.** This is a demonstration prepared for an instructor application.
Claude (an AI model) wrote the code, tests and text under the applicant's
direction. All data is fictional. It is not a test, course kit or material of
YPAI, and it is not affiliated with YPAI. It does not claim past teaching:
this lesson has not been taught or timed with learners.

## You need

Python 3 (checked with 3.14.3, on Windows only). No packages, no network.
Claude Code is needed only for the live AI steps.

## Files

| File | What it is |
|---|---|
| `PLAN.md` | The task and its acceptance criteria |
| `CLAUDE.md` | Rules for Claude, for this folder only |
| `report.py` | The finished program |
| `test_report.py` | Two tests |
| `tasks.csv` | Fictional sample data |
| `.claude/skills/csv-report-check/SKILL.md` | Sample project Skill (`.claude` may be hidden) |

## Quick check

```
python -B -m unittest -v
python -B report.py tasks.csv
```

## The lesson

| Minutes | Part |
|---|---|
| 0-10 | The problem |
| 10-25 | Plan |
| 25-35 | CLAUDE.md |
| 35-50 | Red test |
| 50-65 | Small change, green tests |
| 65-80 | Review |
| 80-90 | Skill and questions |

### 1. The problem (10 min)

Open `tasks.csv`. Ask: "How many tasks are done?" `DEMO-3` is there twice.
`DEMO-4` has the status `waiting`. A simple count can be wrong and still look
normal.

### 2. Plan (15 min)

Read `PLAN.md`. Say: "Before code, we decide what correct means." Ask learners
what should happen when the first row of an ID is invalid and the second is
valid. (The first row wins, so neither is counted by status.)

### 3. CLAUDE.md (10 min)

Read `CLAUDE.md`. Say: "These are project instructions. They guide Claude.
They do not guarantee what it does, so we still check."

### 4. Red test (15 min)

To start from the beginning, copy this folder. In the copy, replace
`build_report` in `report.py` with the old version:

```python
def build_report(path):
    counts = dict.fromkeys(STATUSES, 0)
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["status"] in counts:
                counts[row["status"]] += 1
    return {"counts": counts}
```

Run `python -B -m unittest -v`. One test passes and one fails. Say: "Red is
useful. It shows that the test can see the problem."

Optional prompt for Claude Code, starting from the old version without the
second test:

> Read PLAN.md and CLAUDE.md. Write one failing test for the acceptance
> criteria. Run it, show me the failure, and stop.

Claude's words and code can differ each time. Compare them with the plan.

### 5. Small change, green tests (15 min)

> Make the smallest change in report.py that passes. Run all tests.

Compare with `report.py` in the original folder. Two ideas: `seen_ids` remembers IDs, and `valid`
checks the status. Run the tests and the quick check.

### 6. Review (15 min)

In a **new** session, so the reviewer does not see the earlier chat:

> Review report.py and test_report.py against PLAN.md. Do not edit. For each
> criterion say pass or fail, with evidence. List what the tests do not cover.

Use the rubric below. A person makes the final decision.

### 7. Skill and questions (10 min)

A Skill is a folder with a `SKILL.md` file. `name` and `description` tell
Claude when it is relevant. Open the sample, then ask Claude Code in this
folder to use `csv-report-check`. It stays in this project; do not install it
globally. Read any Skill before you run it.

## Reviewer rubric

Each line is pass or fail. All must pass.

1. `duplicate_ids` counts extra rows, not distinct repeated IDs.
2. `invalid_status` uses the exact, case-sensitive list.
3. A row that is duplicate and invalid adds to both numbers.
4. Status counts use only a first, valid row.
5. The input bytes are unchanged, and a test checks it.
6. All tests pass when the reviewer runs them.
7. No new packages, network use or unrelated changes.
8. Limits are stated, and no result is claimed without being run.

## Receipts

Recorded on 2026-12-26. Folder paths are removed and long lines shortened.

Baseline, one test: `Ran 1 test ... OK`

Red, after adding the second test and before the change (exit code 1):

```
test_counts_duplicate_ids_and_invalid_status_separately_without_altering_input ... FAIL
test_counts_valid_rows_by_status ... ok
- {'counts': {'done': 2, 'in_progress': 1, 'todo': 1}}
+ {'counts': {'done': 0, 'in_progress': 1, 'todo': 1},
+  'duplicate_ids': 3,
+  'invalid_status': 3}
Ran 2 tests
FAILED (failures=1)
```

Green, after the change (exit code 0):

```
test_counts_duplicate_ids_and_invalid_status_separately_without_altering_input ... ok
test_counts_valid_rows_by_status ... ok
Ran 2 tests
OK
```

Sample run: `todo 1, in_progress 1, done 2, duplicate_ids 1, invalid_status 1`.
SHA256 of `tasks.csv` before and after was the same:
`286aea20bd2c682f90e5ae15e0831640a25b67b9c370cfe387396d879f0ca1bf`

**Separate reviewer check.** A second Claude agent (Sonnet) that did not see
the build conversation reviewed the files against the rubric. This is an AI
review, not a human one. Result: lines 1-7 pass, line 8 pass with one wrong
statement under Limits. It also noted that step 5 was unclear and the Skill
check had no receipt. These three points were then edited in this README; the
edits were not reviewed again. It could not prove the baseline receipt, and it
reasoned through the red step without running it.

**Skill check.** The reviewer read `SKILL.md`, confirmed that `name` matches
the folder and `description` is present, and followed its steps by hand: 2
tests passed, and the `tasks.csv` hash did not change. The Skill was **not**
loaded or triggered through Claude Code's Skill feature, so try that before
showing it live.

## Limits

- The Claude Code prompts in the lesson have not been run as written. Try them
  before class.
- No header check. A file with data rows but no `id` or `status` column stops
  with an error. An empty or header-only file gives all zeros. A row that is
  missing its status value counts as invalid.
- Empty IDs are treated as normal IDs. Extra columns are ignored.
- A UTF-8 file with a byte-order mark (some Excel exports) is not handled.
- All IDs are kept in memory, so very large files were not considered.
- The input check compares bytes, not file times or permissions.
- Not tested on macOS, Linux or other Python versions.

## Sharing

Private. Do not publish until the applicant approves. No license is included.
