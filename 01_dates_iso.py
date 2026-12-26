"""Point 1: Parsing ISO-8601 dates, timedelta math & strftime."""

from datetime import datetime, timedelta


def main() -> None:
    raw = "2026-12-26T14:30:00"
    start = datetime.fromisoformat(raw)
    print("Parsed:", repr(start))

    deadline = start + timedelta(days=7, hours=2)
    print("Formatted:", deadline.strftime("%d %b %Y, %H:%M"))

    remaining = deadline - start
    print("Gap (days):", remaining.days)


if __name__ == "__main__":
    main()
