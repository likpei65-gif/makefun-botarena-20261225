"""Deterministic BotArena bidding strategy.

Note: bid just above cost (3 points/unit) when capacity is plentiful,
raise the margin as remaining capacity gets scarce, never bid above the
ceiling, and pass when capacity is insufficient or no profitable bid fits.
Pure function of (units, ceiling, capacity_left): fully deterministic.
"""

def bid(units, ceiling, capacity_left):
    """Return a valid bid in points, or None to pass."""
    if units <= 0 or units > capacity_left:
        return None
    cost = 3 * units
    if ceiling <= cost:
        return None
    # Scarcity margin: 1 point when flush, up to ~40% of headroom when tight.
    scarcity = 1.0 - (capacity_left / 24.0)
    margin = 1 + int(round(scarcity * max(1, (ceiling - cost - 1)) * 0.4))
    return min(ceiling, cost + margin)

if __name__ == "__main__":
    # Demo: 30-order duel simulation against a fixed 80%-of-ceiling rival.
    import random
    rng = random.Random(42)
    orders = [(rng.randint(1, 5), rng.randint(8, 28)) for _ in range(30)]
    for seat in (0, 1):
        cap, profit, won = 24, 0, 0
        for units, ceiling in orders:
            mine = bid(units, ceiling, cap)
            rival = max(3 * units + 1, int(ceiling * 0.8))
            if mine is not None and (mine < rival or (mine == rival and seat == 0)):
                cap -= units; profit += mine - 3 * units; won += 1
        print(f"seat {seat}: won {won}/30, profit {profit}, capacity left {cap}")
