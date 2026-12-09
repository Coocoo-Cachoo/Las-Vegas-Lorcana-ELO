# Las Vegas Lorcana Elo

Community Elo leaderboard for Disney Lorcana **Set Championships** in the Las Vegas area, built from Ravensburger Play Hub results.

## Tabs
- **Leaderboard**: overall Elo across every Vegas Set Championship.
- **Season Ranking**: a separate Elo for each set; everyone restarts at 1500 when a new set's SCs begin.
- **Tournament Results**: every SC with its champion and full standings.

Click any player for their profile, head-to-head and event-by-event rating changes.

## How ratings work
- Everyone starts at **1500**; **K = 32**; rating scale **1130** (standard Elo uses 400). This reproduces Packs.Ink's Chicagoland Elo.
- Ratings update after **every match**, in round order (Swiss and top cut).
- Intentional draws and byes don't change ratings. Game margin (2-0 vs 2-1) doesn't matter.
- Only official Set Championships count: Play Hub gives each set's SCs their own event template, which is how they're detected.

## How it updates
GitHub Actions (`.github/workflows/update.yml`) runs every Monday morning, and whenever you press **Actions → Update Elo → Run workflow**:
1. `fetch.py` pulls finished SCs within 25 miles of Las Vegas and saves new ones under `data/events/`.
2. `build.py` recalculates all ratings into `site/data.json`.
3. The `site/` folder is published to GitHub Pages.

## Settings
Edit `config.py` to change the area or Elo settings, add a new set's name, or force an event in or out (`FORCE_INCLUDE` / `FORCE_EXCLUDE`).

## Run locally
```
python fetch.py
python build.py
cd site && python -m http.server
```

Unofficial fan project, not affiliated with Disney or Ravensburger.
