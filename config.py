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

# Play Hub templates already known to be a set's official Set Championships.
# Only a helper: other templates are still recognized from their event names.
SC_TEMPLATES = {
    "40a1cc15-f9d6-482d-bbdc-e5236f8b65b9": "Into the Inkdark",
}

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
    {"store": "Darkside Games", "set": "Into the Inklands", "date": "2024-04-28", "players": 20, "champion": "Zefa", "record": "6-0-2", "url": "https://melee.gg/Tournament/View/79414"},
    {"store": "Darkside Games", "set": "Ursula's Return", "date": "2024-07-20", "players": 34, "champion": "AndC25", "record": "5-1-0", "url": "https://melee.gg/Tournament/View/105846"},
    {"store": "Darkside Games", "set": "Azurite Sea", "date": "2025-01-25", "players": 26, "champion": "mikcute", "record": "5-0-3", "url": "https://melee.gg/Tournament/View/221292"},
    {"store": "Little Shop of Magic", "set": "Into the Inklands", "date": "2024-04-20", "players": 16, "champion": "Jan1", "record": "5-0-1", "url": "https://melee.gg/Tournament/View/80614"},
    {"store": "Little Shop of Magic", "set": "Ursula's Return", "date": "2024-07-28", "players": 16, "champion": "Brook", "record": "5-1-0", "url": "https://melee.gg/Tournament/View/106026"},
    {"store": "Little Shop of Magic", "set": "Shimmering Skies", "date": "2024-10-20", "players": 16, "champion": "HeyMiso", "record": "5-1-0", "url": "https://melee.gg/Tournament/View/136801"},
    {"store": "Little Shop of Magic", "set": "Azurite Sea", "date": "2025-01-26", "players": 16, "champion": "Tim Rivera", "record": "5-0-1", "url": "https://melee.gg/Tournament/View/206685"},
    {"store": "Little Shop of Magic", "set": "Archazia's Island", "date": "2025-05-25", "players": 15, "champion": "J_Ma", "record": "5-1-0", "url": "https://melee.gg/Tournament/View/291200"},
    {"store": "Little Shop of Magic", "set": "Reign of Jafar", "date": "2025-08-02", "players": 14, "champion": "HeyMiso", "record": "5-0-1", "url": "https://melee.gg/Tournament/View/348246"},
    {"store": "Maximum Comics Northwest", "set": "Shimmering Skies", "date": "2024-10-26", "players": 16, "champion": "Heeem702", "record": "4-0-0", "url": "https://melee.gg/Tournament/View/154022"},
    {"store": "Maximum Comics Northwest", "set": "Azurite Sea", "date": "2025-02-01", "players": 20, "champion": "BriD15", "record": "5-0-2", "url": "https://melee.gg/Tournament/View/220463"},
    {"store": "Maximum Comics Northwest", "set": "Archazia's Island", "date": "2025-05-17", "players": 17, "champion": "mikcute", "record": "5-1-1", "url": "https://melee.gg/Tournament/View/310014"},
    {"store": "Natural Twenty Games", "set": "Into the Inklands", "date": "2024-04-28", "players": 33, "champion": "lovinchess", "record": "6-0-2", "url": "https://melee.gg/Tournament/View/78379"},
    {"store": "Natural Twenty Games", "set": "Ursula's Return", "date": "2024-07-28", "players": 27, "champion": "SamJamGoose", "record": "6-1-1", "url": "https://melee.gg/Tournament/View/102206"},
    {"store": "Natural Twenty Games", "set": "Shimmering Skies", "date": "2024-10-27", "players": 12, "champion": "Ashap", "record": "4-2-0", "url": "https://melee.gg/Tournament/View/143514"},
    {"store": "Natural Twenty Games", "set": "Azurite Sea", "date": "2025-02-08", "players": 30, "champion": "Ashap", "record": "6-2-0", "url": "https://melee.gg/Tournament/View/225743"},
    {"store": "Natural Twenty Games", "set": "Archazia's Island", "date": "2025-05-25", "players": 23, "champion": "Ashap", "record": "6-0-2", "url": "https://melee.gg/Tournament/View/291245"},
    {"store": "Shall We Play? The Games and More Store", "set": "Into the Inklands", "date": "2024-04-20", "players": 25, "champion": "Ryan Saltzman", "record": "6-1-1", "url": "https://melee.gg/Tournament/View/75763"},
    {"store": "Shall We Play? The Games and More Store", "set": "Archazia's Island", "date": "2025-05-03", "players": 14, "champion": "HeyMiso", "record": "4-1-1", "url": "https://melee.gg/Tournament/View/271249"},
    {"store": "TK's Boba & Creamery", "set": "Into the Inklands", "date": "2024-04-27", "players": 16, "champion": "Malintent", "record": "5-0-1", "url": "https://melee.gg/Tournament/View/79456"},
    {"store": "TK's Boba & Creamery", "set": "Ursula's Return", "date": "2024-07-13", "players": 14, "champion": "Majestix", "record": "5-0-1", "url": "https://melee.gg/Tournament/View/107678"},
    {"store": "TK's Boba & Creamery", "set": "Shimmering Skies", "date": "2024-10-12", "players": 16, "champion": "ThoH5", "record": "5-0-1", "url": "https://melee.gg/Tournament/View/163517"},
    {"store": "TK's Boba & Creamery", "set": "Azurite Sea", "date": "2025-01-18", "players": 16, "champion": "Cuffletts", "record": "4-0-2", "url": "https://melee.gg/Tournament/View/214799"},
    {"store": "TK's Boba & Creamery", "set": "Archazia's Island", "date": "2025-05-10", "players": 16, "champion": "Cuffletts", "record": "4-0-2", "url": "https://melee.gg/Tournament/View/265481"},
    {"store": "Trading card Garage", "set": "Ursula's Return", "date": "2024-07-06", "players": 60, "champion": "KodM", "record": "7-1-1", "url": "https://melee.gg/Tournament/View/105497"},
    {"store": "Trading card Garage", "set": "Archazia's Island", "date": "2025-05-03", "players": 29, "champion": "ChrB19", "record": "6-1-1", "url": "https://melee.gg/Tournament/View/293123"},
    {"store": "THE PEOPLES CARD SHOP", "set": "Shimmering Skies", "date": "2024-10-12", "players": 30, "champion": "Ryan Saltzman", "record": "6-1-1", "url": "https://melee.gg/Tournament/View/137167"},
    {"store": "THE PEOPLES CARD SHOP", "set": "Azurite Sea", "date": "2025-01-25", "players": 20, "champion": "Dablessin", "record": "6-0-2", "url": "https://melee.gg/Tournament/View/211514"},
]

# Players who asked not to be named. Their results still count (so nobody
# else's rating changes) but they show as "Hidden player" everywhere.
# Add a Play Hub name, Play Hub player id, or Melee name, e.g. "SomePlayer" or 12345.
HIDDEN_PLAYERS = [
]

# Melee name -> Play Hub name, for champions who used a different name on Melee.
# Without an entry, a Melee champion links to a profile only on an exact name match.
MELEE_ALIASES = {
    "mikcute": "Mikko",
}

# Events someone played on another person's Play Hub account. At build time
# the results (matches, Elo, placing, badges) move to the real player; the
# account owner's page keeps a card for the event that isn't rated and points to the real player.
# Fields: event (Play Hub event id), account (id the event was played on),
# player (id of who actually played).
ACCOUNT_OVERRIDES = [
    {"event": 283488, "account": 29092, "player": 29088},  # Aching on Royal_Swan_3327's account, Legacy Sports Cards, Whispers in the Well
]

# Store tiers set by hand, overriding the estimate (e.g. a prerelease Play Hub
# doesn't show). Values: "Legendary", "Standard" or "Below Standard".
STORE_TIER_OVERRIDES = {
    "Maximum Comics Northwest": "Legendary",
}

SITE_TITLE = "Las Vegas Lorcana Elo"
