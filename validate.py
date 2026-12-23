import csv
import sys
from pathlib import Path

REQUIRED_FIELDS = [
    "run_id", "stage", "status", "duration_seconds", "version"
]

def validate_csv(filename):
    """Return a list of validation errors; an empty list means valid."""
    path = Path(filename)
    if not path.exists():
        return ["Input file not found"]

    try:
        with path.open("r", newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames:
                return ["CSV is empty or has no header"]

            missing_columns = [name for name in REQUIRED_FIELDS
                               if name not in reader.fieldnames]
            if missing_columns:
                return [f"Missing required columns: {', '.join(missing_columns)}"]

            errors = []
            rows = list(reader)
            if not rows:
                return ["CSV contains no data records"]

            for line_number, row in enumerate(rows, start=2):
                for field in REQUIRED_FIELDS:
                    value = row.get(field)
                    if value is None or not value.strip():
                        errors.append(f"Row {line_number}: {field} is blank")

                duration = row.get("duration_seconds")
                if duration is not None and duration.strip():
                    try:
                        number = float(duration)
                        if number < 0:
                            errors.append(
                                f"Row {line_number}: duration_seconds must be non-negative"
                            )
                    except ValueError:
                        errors.append(
                            f"Row {line_number}: duration_seconds must be numeric"
                        )
            return errors
    except (OSError, csv.Error) as exc:
        return [f"Could not read CSV: {exc}"]

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "data/practice-data.csv"
    errors = validate_csv(filename)
    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("VALIDATION PASSED")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
