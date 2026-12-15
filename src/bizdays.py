"""Business-day counting utilities."""
from datetime import date, timedelta


def _parse(s):
    return date.fromisoformat(s)


def business_days(start, end, holidays=None):
    """Count weekdays (Mon-Fri) from start to end inclusive.

    Dates are "YYYY-MM-DD" strings. Raises ValueError if start > end.
    Optional holidays is a list of "YYYY-MM-DD" strings excluded from the count.
    """
    d0, d1 = _parse(start), _parse(end)
    excluded = {_parse(h) for h in (holidays or [])}
    if d0 > d1:
        raise ValueError("start must not be after end")
    count = 0
    d = d0
    while d <= d1:
        if d.weekday() < 5 and d not in excluded:
            count += 1
        d += timedelta(days=1)
    return count
