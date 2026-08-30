# tests for timestamp_diff.py

import pytest
from timestamp_diff import hour_diff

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

if __name__ == "__main__":
    import sys
    sys.exit(pytest.main([__file__, "-v"]))
