"""Sanity checks for the Elo formula."""
import config
from build import expected

# 1. The win-chance curve matches the card-game Elo standard (Packs.Ink deltas at K=32).
# (player rating before, opponent rating, won?, delta shown on Packs.Ink)
CASES = [(2256,1500,1,5.7),(2262,1531,1,5.9),(2268,1729,1,8.0),(2277,1779,1,8.5),
         (2285,1875,0,-22.3),(2263,1740,1,8.2),(2271,1538,1,5.9),(2277,2018,0,-20.1),
         (2246,1467,1,5.5),(2251,1791,1,9.0),(2260,1391,1,4.7),(2287,1565,0,-26.0),
         (2261,1667,0,-24.6),(2217.6,1989,1,12.4),(2208,1775,1,9.4),(2264,1740,0,-23.8)]
worst = 0
for me, opp, won, shown in CASES:
    d = 32 * (won - expected(me, opp))
    worst = max(worst, abs(d - shown))
print(f"win-chance curve: max difference vs Packs.Ink at K=32: {worst:.2f} points")
assert worst < 0.6

# 2. A 200-point gap is about a 60% win chance.
assert abs(expected(1700, 1500) - 0.60) < 0.005

# 3. K schedule: higher for new players, lower once established.
assert config.k_for(0) == config.K_NEW
assert config.k_for(config.K_NEW_MATCHES - 1) == config.K_NEW
assert config.k_for(config.K_NEW_MATCHES) == config.K_FACTOR
assert config.K_NEW > config.K_FACTOR
print(f"K schedule: {config.K_NEW} for the first {config.K_NEW_MATCHES} matches, then {config.K_FACTOR}")
