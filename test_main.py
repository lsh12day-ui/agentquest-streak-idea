"""Unit tests for the AgentQuest daily check-in streak multiplier."""

import io
import os
import tempfile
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

    def test_render_output_and_write_entry_file(self) -> None:
        expected = main.render_output()
        with tempfile.TemporaryDirectory() as tmpdir:
            old_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmpdir
            try:
                written_path = main.write_entry_file(expected)
            finally:
                if old_env is None:
                    os.environ.pop("MAKEFUN_OUTPUT_DIR", None)
                else:
                    os.environ["MAKEFUN_OUTPUT_DIR"] = old_env

            self.assertEqual(written_path, os.path.join(tmpdir, "entry.txt"))
            with open(written_path, "r", encoding="utf-8") as f:
                self.assertEqual(f.read(), expected)


if __name__ == "__main__":
    unittest.main()
