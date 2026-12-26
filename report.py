"""Count task statuses in a CSV file."""
import csv
import json
import sys

STATUSES = ("todo", "in_progress", "done")


def build_report(path):
    counts = dict.fromkeys(STATUSES, 0)
    seen_ids = set()
    duplicate_ids = 0
    invalid_status = 0
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            duplicate = row["id"] in seen_ids
            valid = row["status"] in counts
            seen_ids.add(row["id"])
            duplicate_ids += duplicate
            invalid_status += not valid
            if valid and not duplicate:
                counts[row["status"]] += 1
    return {
        "counts": counts,
        "duplicate_ids": duplicate_ids,
        "invalid_status": invalid_status,
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python report.py TASKS.csv")
    print(json.dumps(build_report(sys.argv[1]), indent=2))
