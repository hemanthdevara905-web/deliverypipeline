import csv
import tempfile
import unittest
from pathlib import Path
from src.validate import validate_csv

HEADERS = ["run_id", "stage", "status", "duration_seconds", "version"]

class ValidationTests(unittest.TestCase):
    def make_csv(self, rows):
        temp = tempfile.NamedTemporaryFile(
            mode="w", newline="", encoding="utf-8",
            suffix=".csv", delete=False
        )
        writer = csv.writer(temp)
        writer.writerow(HEADERS)
        writer.writerows(rows)
        temp.close()
        self.addCleanup(lambda: Path(temp.name).unlink(missing_ok=True))
        return temp.name

    def test_normal_input_passes(self):
        path = self.make_csv([["RUN-0001", "processing", "pending", "41", "Version 1"]])
        self.assertEqual(validate_csv(path), [])

    def test_empty_data_fails(self):
        path = self.make_csv([])
        self.assertTrue(any("no data records" in e for e in validate_csv(path)))

    def test_negative_duration_fails(self):
        path = self.make_csv([["RUN-0002", "testing", "success", "-3", "Version 1"]])
        self.assertTrue(any("non-negative" in e for e in validate_csv(path)))

    def test_missing_value_fails(self):
        path = self.make_csv([["RUN-0003", "testing", "", "12", "Version 1"]])
        self.assertTrue(any("status is blank" in e for e in validate_csv(path)))

if __name__ == "__main__":
    unittest.main()
