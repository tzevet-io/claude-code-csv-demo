# Task plan: CSV task-status report

All data is fictional. Python standard library only.

## Request (as a user would give it)

"Our report counts task statuses from a CSV file. Rows with a repeated ID or
an unknown status are counted as normal work. Count those problems separately.
Do not change the input file."

## Acceptance criteria

The input has the columns `id,status`.

1. Valid statuses are exactly `todo`, `in_progress`, `done` (case-sensitive, no trimming).
2. `duplicate_ids` is the number of rows whose ID appeared in an earlier row.
   Three rows with one ID give 2.
3. `invalid_status` is the number of rows whose status is not valid.
4. The two problem counts are independent. One row can add to both.
5. `counts` includes a row only if it is the first row with its ID **and** its
   status is valid. The first row wins, even when its status is invalid.
6. The input file has the same bytes before and after.

## Steps

1. Start from a small report that already counts valid rows, with one passing test.
2. Write one failing test for the criteria above. Run it and read the failure.
3. Make the smallest change in `report.py`.
4. Run all tests.
5. Ask a separate reviewer to check the result against this plan.

## Out of scope

Header validation, empty IDs, other file formats, a user interface.
