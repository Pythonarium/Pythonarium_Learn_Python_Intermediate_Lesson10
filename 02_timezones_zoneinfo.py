"""Point 2: Naive vs aware datetimes with zoneinfo."""

from datetime import datetime
from zoneinfo import ZoneInfo


def main() -> None:
    naive = datetime(2026, 12, 26, 9, 0)
    print("Naive tzinfo:", naive.tzinfo)

    utc_tz = ZoneInfo("UTC")
    utc_dt = datetime(2026, 12, 26, 9, 0, tzinfo=utc_tz)
    print("UTC:", utc_dt.isoformat(), "tzinfo:", utc_dt.tzinfo)

    sydney = utc_dt.astimezone(ZoneInfo("Australia/Sydney"))
    new_york = utc_dt.astimezone(ZoneInfo("America/New_York"))
    print("Sydney:", sydney.strftime("%Y-%m-%d %H:%M %Z"))
    print("New York:", new_york.strftime("%Y-%m-%d %H:%M %Z"))


if __name__ == "__main__":
    main()
