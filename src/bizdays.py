"""Business-day counting utilities."""
from datetime import date, timedelta


def _parse(s):
    return date.fromisoformat(s)


def business_days(start, end):
    """Count weekdays (Mon-Fri) from start to end inclusive.

    Dates are "YYYY-MM-DD" strings. Raises ValueError if start > end.
    """
    d0, d1 = _parse(start), _parse(end)
    if d0 > d1:
        raise ValueError("start must not be after end")
    count = 0
    d = d0
    while d <= d1:
        if d.weekday() < 5:
            count += 1
        d += timedelta(days=1)
    return count
