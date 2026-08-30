# tests for timestamp_diff.py

import pytest
from timestamp_diff import hour_diff,specific_hour_diff

class TestHourDiff:
    def test_prompt_example(self):
        assert hour_diff("2022/02/15 00:05", "2022/02/15 01:00") == 1

    def test_same_timestamp(self):
        assert hour_diff("2017/05/13 12:00", "2017/05/13 12:00") == 0

    def test_order_doesnt_matter(self):
        a, b = "2017/05/13 12:00", "2017/05/13 15:00"
        assert hour_diff(a, b) == hour_diff(b, a) == 3

    def test_exact_hour(self):
        assert hour_diff("2017/05/13 09:00", "2017/05/13 12:00") == 3

    def test_rounds_down_under_20min(self):
        assert hour_diff("2017/05/13 09:00", "2017/05/13 09:20") == 0

    def test_exact_half_hour_banker_rounds_down(self):
        assert hour_diff("2017/05/13 09:00", "2017/05/13 09:30") == 0

    def test_multi_day_span(self):
        assert hour_diff("2017/05/13 12:00", "2017/05/15 12:00") == 48

    def test_spans_midnight(self):
        assert hour_diff("2017/05/13 23:30", "2017/05/14 00:30") == 1

class TestSpecificHourDiff:
    def test_same_timestamp(self):
        assert specific_hour_diff("2017/05/15 10:00", "2017/05/15 10:00") == 0

    def test_order_doesnt_matter(self):
        a, b = "2017/05/15 09:00", "2017/05/15 12:00"
        assert specific_hour_diff(a, b) == specific_hour_diff(b, a) == 3

    def test_within_one_business_day(self):
        assert specific_hour_diff("2017/05/15 09:00", "2017/05/15 12:00") == 3

    def test_before_hours_is_zero(self):
        assert specific_hour_diff("2017/05/15 06:00", "2017/05/15 08:59") == 0

    def test_after_hours_is_zero(self):
        assert specific_hour_diff("2017/05/15 17:01", "2017/05/15 20:00") == 0

    def test_clips_to_business_window(self):
        assert specific_hour_diff("2017/05/15 06:00", "2017/05/15 20:00") == 8

    def test_weekend_is_zero(self):
        assert specific_hour_diff("2017/05/13 10:00", "2017/05/14 15:00") == 0

    def test_spans_weekend(self):
        assert specific_hour_diff("2017/05/12 16:00", "2017/05/15 10:00") == 2

    def test_multiple_full_business_days(self):
        assert specific_hour_diff("2017/05/15 09:00", "2017/05/17 17:00") == 24

    def test_rounds_partial_minutes(self):
        assert specific_hour_diff("2017/05/15 09:00", "2017/05/15 12:35") == 4

if __name__ == "__main__":
    import sys
    sys.exit(pytest.main([__file__, "-v"]))
