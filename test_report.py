import tempfile
import unittest
from pathlib import Path

from report import build_report


class ReportTest(unittest.TestCase):
    def write_csv(self, text):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name) / "tasks.csv"
        path.write_bytes(text.encode("utf-8"))
        return path

    def test_counts_valid_rows_by_status(self):
        path = self.write_csv("id,status\nT-1,todo\nT-2,done\nT-3,done\n")

        counts = build_report(path)["counts"]

        self.assertEqual(counts, {"todo": 1, "in_progress": 0, "done": 2})

    def test_counts_duplicate_ids_and_invalid_status_separately_without_altering_input(self):
        path = self.write_csv(
            "id,status\n"
            "T-1,todo\n"
            "T-1,done\n"      # duplicate
            "T-2,blocked\n"   # invalid
            "T-2,blocked\n"   # duplicate and invalid
            "T-2,done\n"      # duplicate; the first T-2 row won
            "T-3,Done\n"      # invalid: case matters
            "T-4,in_progress\n"
        )
        before = path.read_bytes()

        report = build_report(path)

        self.assertEqual(
            report,
            {
                "counts": {"todo": 1, "in_progress": 1, "done": 0},
                "duplicate_ids": 3,
                "invalid_status": 3,
            },
        )
        self.assertEqual(path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
