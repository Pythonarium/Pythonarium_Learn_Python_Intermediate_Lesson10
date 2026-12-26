"""Point 3: Safe CSV writing & reading with DictWriter/DictReader."""

import csv
from pathlib import Path


def main() -> None:
    csv_path = Path("events.csv")
    rows = [
        {"event": "PyCon Meetup", "city": "Sydney, NSW", "date": "2026-12-26"},
        {"event": "CLI Workshop", "city": "Melbourne, VIC", "date": "2027-01-09"},
    ]
    fields = ["event", "city", "date"]

    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    with csv_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(row)


if __name__ == "__main__":
    main()
