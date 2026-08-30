# Task 4 & 5 - timestamp diff 
 

from datetime import datetime, timedelta

# "YYYY/MM/DD HH:MM" Format
FMT = "%Y/%m/%d %H:%M"


def hour_diff(t1: str, t2: str) -> int:
    """Task 4: full-hour difference between two timestamps, rounded."""
    d1, d2 = datetime.strptime(t1, FMT), datetime.strptime(t2, FMT)
    diff_hours = abs((d2 - d1).total_seconds()) / 3600
    return round(diff_hours)

if __name__ == "__main__":
    print(hour_diff("2022/02/15 00:05", "2022/02/15 01:00"))