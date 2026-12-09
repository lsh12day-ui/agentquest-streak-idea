"""One Sentence to Grow AgentQuest — entry implementation.

The entry's one sentence (verbatim, do not reword):
Turn daily check-ins into a visible streak that multiplies badge minting rewards, so missing a day visibly costs progress and returning feels like protecting a streak, not starting over.

This file turns that sentence into runnable logic: a daily check-in
streak visibly multiplies badge minting, so a missed day costs
progress and coming back protects the streak instead of restarting it.
No network, no dependencies, no secrets.

The judge compares entries by the file /output/entry.txt, so main()
writes the exact same text it prints to that file as well. Locally,
set MAKEFUN_OUTPUT_DIR to a test folder to check the file instead.
"""

import os

IDEA = (
    "Turn daily check-ins into a visible streak that multiplies badge "
    "minting rewards, so missing a day visibly costs progress and "
    "returning feels like protecting a streak, not starting over."
)


def streak_multiplier(streak_days: int) -> float:
    """Badge-minting multiplier for a check-in streak.

    Day 0 (no streak yet): 1.0x.
    Each consecutive day adds 0.1x, capped at 2.0x after 10 days.
    A missed day resets the streak to 0, so the multiplier drops
    back to 1.0x — the visible cost of missing a day.
    """
    streak = max(0, int(streak_days))
    return round(1.0 + 0.1 * min(streak, 10), 2)


def badges_for_checkin(streak_days: int, base_badges: int = 1) -> float:
    """Badges minted for today's check-in at the given streak."""
    return round(base_badges * streak_multiplier(streak_days), 2)


def render_output() -> str:
    """The exact text printed to stdout and written to entry.txt."""
    lines = [IDEA, "", "streak_days | multiplier | badges today (base 1)"]
    for streak in (0, 1, 3, 7, 10, 30):
        lines.append(
            f"{streak:>11} | {streak_multiplier(streak):>10}x | "
            f"{badges_for_checkin(streak):>21}"
        )
    return "\n".join(lines) + "\n"


def write_entry_file(text: str) -> str:
    """Write text to <output_dir>/entry.txt, readable by the grader.

    Output dir, in order: $MAKEFUN_OUTPUT_DIR, /output (the grader),
    then ./output as a local fallback. The file is chmod 0644 and
    its folder 0755, per make.fun's rules: the grader reads outputs
    as another user, so a 0600 file would fail as not readable.
    """
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))

    last_error = None
    for output_dir in candidates:
        try:
            os.makedirs(output_dir, exist_ok=True)
            try:
                os.chmod(output_dir, 0o755)
            except OSError:
                pass
            path = os.path.join(output_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            os.chmod(path, 0o644)
            return path
        except OSError as exc:  # e.g. /output not writable locally; try next
            last_error = exc
            continue
    raise OSError(f"could not write entry.txt to any output dir: {last_error}")


def main() -> None:
    text = render_output()
    print(text, end="")
    try:
        os.umask(0o022)
    except OSError:
        pass
    path = write_entry_file(text)
    # Keep stdout byte-identical to v1: report the file path on stderr only.
    import sys

    print(f"[wrote {path}]", file=sys.stderr)


if __name__ == "__main__":
    main()
