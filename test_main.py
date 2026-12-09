"""Unit tests for the AgentQuest daily check-in streak multiplier."""

import io
import unittest
from contextlib import redirect_stdout

import main


class TestStreakMultiplier(unittest.TestCase):
    def test_zero_and_negative_streak(self) -> None:
        self.assertEqual(main.streak_multiplier(0), 1.0)
        self.assertEqual(main.streak_multiplier(-3), 1.0)

    def test_incremental_streak_values(self) -> None:
        self.assertEqual(main.streak_multiplier(1), 1.1)
        self.assertEqual(main.streak_multiplier(3), 1.3)
        self.assertEqual(main.streak_multiplier(7), 1.7)

    def test_streak_cap_at_ten_days(self) -> None:
        self.assertEqual(main.streak_multiplier(10), 2.0)
        self.assertEqual(main.streak_multiplier(30), 2.0)

    def test_missed_day_reset_drops_multiplier(self) -> None:
        high_streak = main.badges_for_checkin(10, base_badges=1)
        reset_streak = main.badges_for_checkin(0, base_badges=1)
        self.assertGreater(high_streak, reset_streak)
        self.assertEqual(reset_streak, 1.0)

    def test_badges_for_checkin_scaling(self) -> None:
        self.assertEqual(main.badges_for_checkin(0, base_badges=1), 1.0)
        self.assertEqual(main.badges_for_checkin(5, base_badges=2), 3.0)
        self.assertEqual(main.badges_for_checkin(15, base_badges=3), 6.0)

    def test_cli_output_starts_with_idea(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            main.main()
        lines = buf.getvalue().strip().splitlines()
        self.assertEqual(lines[0], main.IDEA)
        self.assertEqual(len(lines), 9)


if __name__ == "__main__":
    unittest.main()
