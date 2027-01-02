# Las Vegas Lorcana Elo

Community Elo leaderboard for Disney Lorcana **Set Championships** in the Las Vegas area, built from Ravensburger Play Hub results.

## Tabs
- **Leaderboard**: overall Elo across every Vegas Set Championship.
- **Season Ranking**: a separate **Season Rating** for each set: all of the set's matches rated at once (order-independent), pulled toward 1500 by 4 virtual draws. Top 25 ranked; no tier badges.
- **Tournament Results**: every SC with its champion and full standings.

Click any player for their profile, head-to-head and event-by-event rating changes.

## How ratings work
- Everyone starts at **1500**; rating scale **1130** (standard Elo uses 400; 200 points = a 60% favorite, the card-game standard also used by MTG Elo Project, Elorcana and Packs.Ink).
- **FIDE-style K**: K = **113** for a player's first **30** rated matches, then **56** (FIDE's 40 → 20, converted to the 1130 scale). 
- 10+ matches to be ranked everywhere (no selector); only the top 50 (Leaderboard) / top 25 (Season) are ranked, everyone else is Unranked in random order with no rating shown.
- Tiers: Diamond 2100+, Platinum 1975+, Gold 1850+, Silver 1725+, Bronze below.
- The site's **About** tab explains all of this for players.
- Ratings update after **every match**, in round order (Swiss and top cut).
- Intentional draws and byes don't change ratings. Game margin (2-0 vs 2-1) doesn't matter.
- Only official Set Championships count: Play Hub gives each set's SCs their own event template, which is how they're detected.

## How it updates
GitHub Actions (`.github/workflows/update.yml`) runs every night, on every push, and whenever you press **Actions → Update Elo → Run workflow**:
1. `fetch.py` pulls finished SCs within 25 miles of Las Vegas and saves new ones under `data/events/`.
2. `hide.py` swaps the names of players who asked not to be named for "Hidden player". The list is a private GitHub setting, never a file here.
3. `build.py` recalculates all ratings into `site/data.json`.
4. The `site/` folder is published to GitHub Pages.

## Settings
Edit `config.py` to change the area or Elo settings, add a new set's name, or force an event in or out (`FORCE_INCLUDE` / `FORCE_EXCLUDE`).

## Run locally
```
python fetch.py
python build.py
cd site && python -m http.server
```

Unofficial fan project, not affiliated with Disney or Ravensburger.
