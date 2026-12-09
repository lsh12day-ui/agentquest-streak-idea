"""One Sentence to Grow AgentQuest — entry implementation.

The entry's one sentence (verbatim, do not reword):
Turn daily check-ins into a visible streak that multiplies badge minting rewards, so missing a day visibly costs progress and returning feels like protecting a streak, not starting over.

This file turns that sentence into runnable logic: a daily check-in
streak visibly multiplies badge minting, so a missed day costs
progress and coming back protects the streak instead of restarting it.
No network, no dependencies, no secrets.
"""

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


def main() -> None:
    print(IDEA)
    print()
    print("streak_days | multiplier | badges today (base 1)")
    for streak in (0, 1, 3, 7, 10, 30):
        print(f"{streak:>11} | {streak_multiplier(streak):>10}x | {badges_for_checkin(streak):>21}")


if __name__ == "__main__":
    main()
