import unittest
from datetime import datetime
import pycron
from pytz import utc
import pendulum
import arrow
import udatetime
from delorean import Delorean


class DOMDOWTestCase(unittest.TestCase):
    def test_dom(self):
        def run(now):
            assert pycron.is_now("* * * * *", now)
            assert pycron.is_now("* * 22 * thu", now)
            assert pycron.is_now("* * 23 * thu", now)
            assert pycron.is_now("* * 23 * fri", now)
            assert pycron.is_now("* * 23 * *", now)
            assert pycron.is_now("* * * * thu", now)
            assert pycron.is_now("* * * * *", now)
            assert pycron.is_now("* * * * fri", now) is False
            assert pycron.is_now("* * 22 * *", now) is False

        now = datetime(2022, 6, 23, 16, 44)  # Thursday
        run(now)
        run(now.replace(tzinfo=utc))
        run(pendulum.instance(now))
        run(arrow.get(now))
        run(udatetime.from_string(now.isoformat()))
        run(Delorean(datetime=now, timezone="UTC").datetime)


class DOMDOWStepTestCase(unittest.TestCase):
    def test_step_day_field_is_restricted(self):
        # "*/2" is a restricted day field, so the DOM/DOW OR rule applies:
        # a Monday matches "0 0 */2 * 1" even on an even day of the month.
        monday_even_day = datetime(2026, 1, 26, 0, 0)
        monday_odd_day = datetime(2026, 1, 19, 0, 0)
        tuesday_even_day = datetime(2026, 1, 20, 0, 0)
        assert pycron.is_now("0 0 */2 * 1", monday_even_day)
        assert pycron.is_now("0 0 */2 * 1", monday_odd_day)
        assert pycron.is_now("0 0 */2 * 1", tuesday_even_day) is False
        # Same with the step in the day-of-week field.
        assert pycron.is_now("0 0 1 * */2", tuesday_even_day)
