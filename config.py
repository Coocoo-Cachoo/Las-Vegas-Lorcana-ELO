"""Settings for the Las Vegas Lorcana Elo tracker."""

# Area searched on Ravensburger Play Hub (downtown Las Vegas, 25 mile radius).
LATITUDE = 36.17
LONGITUDE = -115.14
RADIUS_MILES = 25

# Elo settings: FIDE-style K, converted to this site's rating scale.
# FIDE uses K=40 for a player's first 30 games, then K=20 (on the standard 400
# scale). On the 1130 scale that is about 113, then 56. A bigger K early gets
# new players to their real level quickly; the lower K after that keeps
# established ratings steadier. Back-tested on this site's own match history,
# this predicted results far better than the old flat K=32.
START_RATING = 1500
K_NEW = 113           # K for a player's first K_NEW_MATCHES rated matches
K_NEW_MATCHES = 30
K_FACTOR = 56         # K after that
SCALE = 1130  # standard Elo uses 400; card-game Elo sites (MTG Elo Project, Elorcana, Packs.Ink) use ~1130:
              # a 200-point gap = 60% win chance, which suits a game with more luck than chess


def k_for(matches_played):
    """K for a player who has already played this many rated matches (on this ladder)."""
    return K_NEW if matches_played < K_NEW_MATCHES else K_FACTOR

# Minimum matches to be ranked (Leaderboard, Season Ranking and store leaderboards).
MIN_MATCHES = 10
SEASON_MIN_MATCHES = MIN_MATCHES

# How many players get a public rank; everyone else is listed as Unranked.
LADDER = 50          # Leaderboard
SEASON_LADDER = 25   # Season Ranking

# Season Rating: how strongly a season's ratings are pulled toward 1500, as a
# number of extra draws against a 1500 player. 4 predicted held-out matches
# best across six sets (Dec 2026).
SEASON_PRIOR_DRAWS = 4

# Set names, oldest to newest. Add each new set's name here when it releases.
# Events are matched to a set by name; events whose name doesn't mention a set
# inherit the set of the other events sharing their official SC template.
SETS = [
    "The First Chapter",
    "Rise of the Floodborn",
    "Into the Inklands",
    "Ursula's Return",
    "Shimmering Skies",
    "Azurite Sea",
    "Archazia's Island",
    "Reign of Jafar",
    "Fabled",
    "Whispers in the Well",
    "Winterspell",
    "Wilds Unknown",
    "Attack of the Vine!",
    "Hyperia City",
    "Into the Inkdark",
]

# Wide-release dates (YYYY-MM-DD). The site's "current set" (Season Ranking
# default, banner and colors) switches on these dates.
SET_RELEASES = {
    "Attack of the Vine!": "2026-07-24",
    "Hyperia City": "2026-10-23",
    "Into the Inkdark": "2027-02-05",
}

# Banner art and colors for each set's season. A set with no entry keeps the
# site's default purple-and-gold look. Colors: bg (page), panel (cards),
# panel2, line (borders), accent (titles/highlights), accent2 (lighter accent),
# muted (secondary text). "position" picks which part of the art stays in view.
SET_STYLE = {
    "Hyperia City": {
        "banner": "https://i0.wp.com/disneylorcana.com/wp-content/uploads/2026/10/w-lYwZamQ4hQ_1920x1080-2-4.jpg?fit=1920%2C1080&ssl=1",
        "position": "center 38%",
        "colors": {
            "bg": "#150b22", "panel": "#21123a", "panel2": "#2b1849", "line": "#3d2766",
            "accent": "#ffb547", "accent2": "#ffd27e", "muted": "#b9a4d9", "text": "#f7efff",
            "pop": "#ff5fa8",
        },
    },
}

# Events to always include or exclude by Play Hub event id, if the automatic
# Set Championship detection ever gets one wrong.
FORCE_INCLUDE = []
FORCE_EXCLUDE = []

# Stores whose events are left out of every ranking, by Play Hub store id.
# Their saved event data stays in data/events/ but is ignored.
EXCLUDE_STORES = {
    3528: "My Trading Card Store",
}

# Results shown on the Store Legacy tab but NOT counted toward Elo, for
# Set Championships that can't be found on Play Hub (e.g. set to private).
MANUAL_RESULTS = [
    {
        "store": "Maximum Comics Northwest",
        "set": "Fabled",
        "champion": "real.kody.manabe",
        "note": "Play Hub link could not be located. Tournament not counted toward Elo.",
    },
]

# Set Championships run on Melee (before Play Hub). Shown in each store's
# legacy with a Melee tag, NOT counted toward Elo. Fields: store (Play Hub
# store name), set, champion; optional date (YYYY-MM-DD), players, record
# (e.g. "5-0-1") and url (the Melee page).
MELEE_RESULTS = [
    # {"store": "Commander Games LV", "set": "Ursula's Return", "date": "2024-06-01",
    #  "players": 24, "champion": "Coocoo", "record": "5-1-0", "url": "https://melee.gg/Tournament/View/..."},
]

# Store tiers set by hand, overriding the estimate (e.g. a prerelease Play Hub
# doesn't show). Values: "Legendary", "Standard" or "Below Standard".
STORE_TIER_OVERRIDES = {
    "Maximum Comics Northwest": "Legendary",
}

SITE_TITLE = "Las Vegas Lorcana Elo"
