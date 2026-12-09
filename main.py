"""AgentQuest daily check-in streak multiplier — bounty entry.

Verbatim idea:
Turn daily check-ins into a visible streak that multiplies badge minting rewards, so missing a day visibly costs progress and returning feels like protecting a streak, not starting over.
"""

IDEA = (
    "Turn daily check-ins into a visible streak that multiplies badge "
    "minting rewards, so missing a day visibly costs progress and "
    "returning feels like protecting a streak, not starting over."
)

BASE_MULTIPLIER = 1.0
DAILY_INCREMENT = 0.1
MAX_STREAK_DAYS = 10
SAMPLE_STREAKS = (0, 1, 3, 7, 10, 30)


def streak_multiplier(streak_days: int) -> float:
    """Compute the badge-minting multiplier for a given streak length.

    Starts at 1.0x on day 0, increases by 0.1x per consecutive day up to
    a 2.0x cap at day 10, and drops back to 1.0x when a day is missed.
    """
    clamped_days = max(0, int(streak_days))
    effective_days = min(clamped_days, MAX_STREAK_DAYS)
    return round(BASE_MULTIPLIER + DAILY_INCREMENT * effective_days, 2)


def badges_for_checkin(streak_days: int, base_badges: int = 1) -> float:
    """Calculate total badges minted for a check-in at the active streak."""
    multiplier = streak_multiplier(streak_days)
    return round(base_badges * multiplier, 2)


def format_streak_row(streak_days: int, base_badges: int = 1) -> str:
    """Format a single aligned row for the streak summary table."""
    multiplier = streak_multiplier(streak_days)
    minted = badges_for_checkin(streak_days, base_badges=base_badges)
    return f"{streak_days:>11} | {multiplier:>10}x | {minted:>21}"


def main() -> None:
    """Print the verbatim idea and the sample check-in streak table."""
    print(IDEA)
    print()
    print("streak_days | multiplier | badges today (base 1)")
    for days in SAMPLE_STREAKS:
        print(format_streak_row(days))


if __name__ == "__main__":
    main()
