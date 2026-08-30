# Task 4 & 5 - timestamp diff 
 

from datetime import datetime, timedelta

# "YYYY/MM/DD HH:MM" Format
FMT = "%Y/%m/%d %H:%M"


def hour_diff(t1: str, t2: str) -> int:
    """Task 4: full-hour difference between two timestamps, rounded."""
    d1, d2 = datetime.strptime(t1, FMT), datetime.strptime(t2, FMT)
    diff_hours = abs((d2 - d1).total_seconds()) / 3600
    return round(diff_hours)

def specific_hour_diff(t1: str, t2: str) -> int:
    """Task 5: same as above but only counting 09:00-17:00 on weekdays."""
    fmt = FMT
    start, end = sorted([datetime.strptime(t1, fmt), datetime.strptime(t2, fmt)])
    total_seconds = 0
    day = start.date()
    while day <= end.date():
        if day.weekday() < 5:  # Mon-Fri
            day_start = datetime.combine(day, datetime.min.time()).replace(hour=9)
            day_end = datetime.combine(day, datetime.min.time()).replace(hour=17)
            interval_start = max(day_start, start)
            interval_end = min(day_end, end)
            if interval_end > interval_start:
                total_seconds += (interval_end - interval_start).total_seconds()
        day += timedelta(days=1)
    return round(total_seconds / 3600)

if __name__ == "__main__":
    print(hour_diff("2022/02/15 00:05", "2022/02/15 01:00"))
    print(specific_hour_diff("2017/05/12 16:30", "2017/05/15 09:45"))