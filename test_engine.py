"""Check the Elo formula reproduces rating changes observed on Packs.Ink."""
import config
from build import expected

# (player rating before, opponent rating, won?, delta shown on Packs.Ink)
CASES = [(2256,1500,1,5.7),(2262,1531,1,5.9),(2268,1729,1,8.0),(2277,1779,1,8.5),
         (2285,1875,0,-22.3),(2263,1740,1,8.2),(2271,1538,1,5.9),(2277,2018,0,-20.1),
         (2246,1467,1,5.5),(2251,1791,1,9.0),(2260,1391,1,4.7),(2287,1565,0,-26.0),
         (2261,1667,0,-24.6),(2217.6,1989,1,12.4),(2208,1775,1,9.4),(2264,1740,0,-23.8)]
worst = 0
for me, opp, won, shown in CASES:
    d = config.K_FACTOR * (won - expected(me, opp))
    worst = max(worst, abs(d - shown))
print(f"max difference vs Packs.Ink: {worst:.2f} points")
assert worst < 0.6
