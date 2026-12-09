"""Settings for the Las Vegas Lorcana Elo tracker."""

# Area searched on Ravensburger Play Hub (downtown Las Vegas, 25 mile radius).
LATITUDE = 36.17
LONGITUDE = -115.14
RADIUS_MILES = 25

# Elo settings (matches Packs.Ink's observed behavior).
START_RATING = 1500
K_FACTOR = 32
SCALE = 1130  # standard Elo uses 400; Packs.Ink's numbers fit ~1130

# Season Ranking default minimum matches.
SEASON_MIN_MATCHES = 10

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
]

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

SITE_TITLE = "Las Vegas Lorcana Elo"
