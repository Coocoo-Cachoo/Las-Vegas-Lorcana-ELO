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

# Dates (YYYY-MM-DD) the site's "current set" (Season Ranking default, banner and
# colors) switches. From Into the Inkdark on, use the first prerelease day, which
# is when players treat a set as out, not the later wide release.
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

# Draws that stores entered as plain draws but were intentional (or a drop), decided by
# hand. They count like any other ID: no rating change. (event id, round, player id, player id)
DRAW_OVERRIDES = [
    (161208, 4, 6351, 10215),  # 2025-07-26 KingJulian vs moviebuffdrew
    (163972, 4, 36149, 49838),  # 2025-08-10 MonsterGamer vs Booster Bijuu
    (198980, 5, 28360, 29073),  # 2025-10-04 Tyr vs Mikko
    (198980, 5, 61083, 49740),  # 2025-10-04 wolf vs Deadwithin
    (203885, 5, 35272, 12605),  # 2025-10-11 Cuffletts vs Malintent
    (203885, 5, 35275, 75452),  # 2025-10-11 XxexX vs BriDavis
    (206522, 3, 35270, 49838),  # 2025-10-12 CaseyK vs Booster Bijuu
    (205674, 4, 49740, 8286),  # 2025-10-12 Deadwithin vs Coocoo
    (205674, 5, 35272, 8286),  # 2025-10-12 Cuffletts vs Coocoo
    (205674, 5, 33217, 49740),  # 2025-10-12 Dillwagon vs Deadwithin
    (205674, 5, 33223, 75452),  # 2025-10-12 real.kody.manabe vs BriDavis
    (199736, 4, 9006, 35272),  # 2025-10-18 Pac-Man vs Cuffletts
    (199736, 4, 46771, 35270),  # 2025-10-18 Pumpk1n_King vs CaseyK
    (204736, 4, 8318, 49740),  # 2025-10-18 FatherBob11 vs Deadwithin
    (216231, 4, 35272, 10553),  # 2025-10-19 Cuffletts vs Ashap
    (216231, 5, 10553, 8687),  # 2025-10-19 Ashap vs Aggroskill
    (216231, 5, 31518, 35272),  # 2025-10-19 DirtyD vs Cuffletts
    (216231, 5, 84918, 29082),  # 2025-10-19 User84918 vs TangledSnow1004
    (204792, 4, 74813, 33217),  # 2025-10-20 Snorlax vs Dillwagon
    (324419, 4, 12318, 197531),  # 2026-01-03 SuperSpaceGoo vs Hadouken
    (260837, 4, 39851, 39822),  # 2026-01-04 Spoons vs CookingLore
    (260837, 5, 56238, 39822),  # 2026-01-04 MahomesFan vs CookingLore
    (260837, 5, 33223, 18491),  # 2026-01-04 real.kody.manabe vs kody.manabe
    (283488, 4, 38241, 29092),  # 2026-01-10 00Roen vs Royal_Swan_3327
    (324394, 4, 29082, 6351),  # 2026-01-10 TangledSnow1004 vs KingJulian
    (310355, 5, 39140, 9213),  # 2026-01-17 WalkEmDownJay vs dotphew_CC_GG
    (310355, 5, 38241, 56238),  # 2026-01-17 00Roen vs MahomesFan
    (327744, 4, 9213, 29073),  # 2026-01-18 dotphew_CC_GG vs Mikko
    (339848, 4, 33217, 33223),  # 2026-01-18 Dillwagon vs real.kody.manabe
    (274473, 4, 33217, 33223),  # 2026-01-25 Dillwagon vs real.kody.manabe
    (417270, 3, 9213, 8687),  # 2026-04-05 dotphew_CC_GG vs Aggroskill
    (493935, 4, 30659, 33223),  # 2026-04-11 deannstrange vs real.kody.manabe
    (396847, 5, 38241, 49740),  # 2026-04-12 00Roen vs Deadwithin
    (396847, 5, 59703, 52144),  # 2026-04-12 Kyraith vs Sweeko
    (436084, 4, 29073, 9213),  # 2026-04-12 Mikko vs dotphew_CC_GG
    (388193, 4, 9213, 18491),  # 2026-04-19 dotphew_CC_GG vs kody.manabe
    (456882, 4, 74512, 33217),  # 2026-04-19 Nest- Quick vs Dillwagon
    (516315, 4, 15184, 12605),  # 2026-06-07 AJHudo vs Malintent
    (646568, 5, 49838, 9213),  # 2026-06-13 Booster Bijuu vs dotphew_CC_GG
    (646568, 5, 12605, 56238),  # 2026-06-13 Malintent vs MahomesFan
    (575585, 5, 33223, 33381),  # 2026-06-14 real.kody.manabe vs Jeff B
    (575585, 5, 18491, 31518),  # 2026-06-14 kody.manabe vs DirtyD
    (575585, 5, 74512, 75452),  # 2026-06-14 Nest- Quick vs BriDavis
    (614526, 4, 49838, 32924),  # 2026-06-20 Booster Bijuu vs ENGLISHNOGOOD
    (614526, 4, 8718, 61083),  # 2026-06-20 SirJohnny5 vs wolf
    (723261, 4, 22402, 33217),  # 2026-06-27 Moonlight vs Dillwagon
    (609285, 5, 8687, 9213),  # 2026-06-28 Aggroskill vs dotphew_CC_GG
    (602946, 4, 12605, 56238),  # 2026-06-28 Malintent vs MahomesFan
    (613851, 4, 22402, 8286),  # 2026-06-28 Moonlight vs Coocoo
    (613851, 4, 8814, 26724),  # 2026-06-28 HeyMiso vs cDubbSubb
    (613851, 4, 33223, 8718),  # 2026-06-28 real.kody.manabe vs SirJohnny5
    (675612, 4, 8718, 52144),  # 2026-06-28 SirJohnny5 vs Sweeko
    (692664, 5, 12605, 29088),  # 2026-07-04 Malintent vs Aching
    (692664, 5, 9006, 33381),  # 2026-07-04 Pac-Man vs Jeff B
    (614467, 5, 33217, 9213),  # 2026-07-05 Dillwagon vs dotphew_CC_GG
    (747711, 4, 33223, 33217),  # 2026-09-05 real.kody.manabe vs Dillwagon
    (778346, 4, 6351, 10428),  # 2026-09-05 KingJulian vs #Metalhead727
    (800401, 4, 9166, 9149),  # 2026-09-05 [99] Ryopops vs [99] Lowww
    (776249, 4, 20057, 59703),  # 2026-09-06 Leon Scorpius vs Kyraith
    (758571, 4, 18491, 61083),  # 2026-09-12 kody.manabe vs wolf
    (758571, 5, 38241, 18491),  # 2026-09-12 00Roen vs kody.manabe
    (758571, 5, 61083, 33381),  # 2026-09-12 wolf vs Jeff B
    (747712, 4, 61083, 52144),  # 2026-09-13 wolf vs Sweeko
    (770994, 4, 19236, 53880),  # 2026-09-13 Floundermjc vs Disnerd
    (740158, 4, 6351, 52144),  # 2026-09-18 KingJulian vs Sweeko
    (832883, 3, 32924, 74813),  # 2026-09-18 ENGLISHNOGOOD vs Snorlax
    (797143, 4, 6351, 33223),  # 2026-09-19 KingJulian vs real.kody.manabe
    (913164, 4, 35270, 33381),  # 2026-09-20 CaseyK vs Jeff B
    (785890, 4, 19236, 33217),  # 2026-09-20 Floundermjc vs Dillwagon
    (794147, 5, 33223, 8687),  # 2026-09-27 real.kody.manabe vs Aggroskill
    (794147, 5, 31518, 227430),  # 2026-09-27 DirtyD vs AveryWL
    (794147, 5, 18491, 8718),  # 2026-09-27 kody.manabe vs SirJohnny5
    (791744, 4, 52144, 9213),  # 2026-09-27 Sweeko vs dotphew_CC_GG
]

# Matches Play Hub saved with no winner, where the winner is known. They count as a
# normal win and loss. The game scores are assumed (2-1); only the winners are confirmed.
# (event id, round, winner's player id, loser's player id, (winner's games, loser's games))
RESULT_OVERRIDES = [
    (614526, 6, 185543, 56238, (2, 1)),  # 2026-06-20 final: ApexMali beat MahomesFan
    (609285, 8, 8687, 49740, (2, 1)),    # 2026-06-28 final: Aggroskill beat Deadwithin
]

# Store tiers set by hand, overriding the estimate (e.g. a prerelease Play Hub
# doesn't show). Values: "Legendary", "Standard" or "Below Standard".
STORE_TIER_OVERRIDES = {
    "Maximum Comics Northwest": "Legendary",
}

SITE_TITLE = "Las Vegas Lorcana Elo"
