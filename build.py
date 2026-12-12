"""Compute overall and per-season Elo from saved events and write site/data.json.

Run after fetch.py:  python build.py
"""
import glob
import json
import os
from collections import defaultdict
import urllib.request
from datetime import datetime, timedelta, timezone

import config

HERE = os.path.dirname(os.path.abspath(__file__))
EVENT_DIR = os.path.join(HERE, "data", "events")
OUT = os.path.join(HERE, "site", "data.json")


def expected(ra, rb):
    return 1.0 / (1.0 + 10 ** ((rb - ra) / config.SCALE))


class Ladder:
    """One Elo ladder. Ratings update after every match, in round order."""

    def __init__(self):
        self.rating = defaultdict(lambda: float(config.START_RATING))
        self.peak = {}
        self.stats = defaultdict(lambda: {"w": 0, "l": 0, "d": 0, "gw": 0, "gl": 0, "events": 0})
        self.history = defaultdict(list)
        self.last = {}
        self.rated = defaultdict(int)  # rated matches played (decides each player's K)

    def play_event(self, ev):
        before = {}
        per_player = defaultdict(list)
        seen = set()
        for rnd in ev["rounds"]:
            for m in rnd["matches"]:
                if m["bye"] or m.get("status") not in (None, "COMPLETE"):
                    continue
                a, b = m["p"][0], m["p"][1]
                for p in (a, b):
                    if p not in before:
                        before[p] = self.rating[p]
                    seen.add(p)
                ra, rb = self.rating[a], self.rating[b]
                ga, gb = m["g"]
                if m["id_draw"]:
                    sa = None  # intentional draw: no rating change
                    res_a = res_b = "ID"
                elif m["draw"]:
                    sa = 0.5
                    res_a = res_b = "D"
                elif m["double_loss"] or m["winner"] not in (a, b):
                    sa = None
                    res_a = res_b = "L"
                else:
                    sa = 1.0 if m["winner"] == a else 0.0
                    res_a, res_b = ("W", "L") if sa == 1.0 else ("L", "W")

                if sa is None:
                    da = db = 0.0
                else:
                    ea = expected(ra, rb)
                    # Each player uses their own K (higher while they're new), FIDE-style.
                    da = config.k_for(self.rated[a]) * (sa - ea)
                    db = config.k_for(self.rated[b]) * ((1 - sa) - (1 - ea))
                    self.rated[a] += 1
                    self.rated[b] += 1
                self.rating[a] = ra + da
                self.rating[b] = rb + db

                for p, opp, r_opp, res, d, gf, ga_ in (
                    (a, b, rb, res_a, da, ga, gb),
                    (b, a, ra, res_b, db, gb, ga),
                ):
                    st = self.stats[p]
                    if res == "W":
                        st["w"] += 1
                    elif res == "L":
                        st["l"] += 1
                    else:
                        st["d"] += 1
                    st["gw"] += gf
                    st["gl"] += ga_
                    self.peak[p] = max(self.peak.get(p, config.START_RATING), self.rating[p])
                    # [round, opponent, opp rating before, result, games for, games against, rating after, delta]
                    per_player[p].append([rnd["n"], opp, round(r_opp), res, gf, ga_,
                                          round(self.rating[p]), round(d, 1)])

        place = {s["pid"]: s["rank"] for s in ev["standings"]}
        for p in seen:
            self.last[p] = max(self.last.get(p, ""), ev["start"][:10])
            self.stats[p]["events"] += 1
            rows = per_player[p]
            w = sum(r[3] == "W" for r in rows)
            l_ = sum(r[3] == "L" for r in rows)
            d = sum(r[3] in ("D", "ID") for r in rows)
            gf = sum(r[4] for r in rows)
            ga = sum(r[5] for r in rows)
            self.history[p].append({
                "e": ev["id"],
                "place": place.get(p),
                "start": round(before[p]),
                "end": round(self.rating[p]),
                "rec": [w, l_, d],
                "gw": [gf, ga],
                "opp": round(sum(r[2] for r in rows) / len(rows)) if rows else None,
                "rounds": rows,
            })

    def table(self, names):
        out = []
        for p, r in self.rating.items():
            st = self.stats[p]
            n = st["w"] + st["l"] + st["d"]
            games = st["gw"] + st["gl"]
            out.append({
                "id": p,
                "name": names.get(str(p), f"Player {p}"),
                "elo": round(r),
                "peak": round(self.peak.get(p, r)),
                "w": st["w"], "l": st["l"], "d": st["d"],
                "mw": round((st["w"] + 0.5 * st["d"]) / n, 4) if n else 0,
                "gw": round(st["gw"] / games, 4) if games else 0,
                "events": st["events"],
                "matches": n,
                "last": self.last.get(p),
            })
        out.sort(key=lambda x: -x["elo"])
        return out


def current_set():
    """Newest set whose wide release has happened (Las Vegas time)."""
    today = (datetime.now(timezone.utc) - timedelta(hours=8)).strftime("%Y-%m-%d")
    released = [s for s in config.SETS if config.SET_RELEASES.get(s, "9999") <= today]
    return released[-1] if released else None


def shrink(path, width=1600):
    """Resize/recompress the banner so phones download less. Skips if Pillow is missing."""
    try:
        from PIL import Image
    except ImportError:
        return
    try:
        im = Image.open(path).convert("RGB")
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        im.save(path, "JPEG", quality=80, optimize=True, progressive=True)
    except Exception as err:  # noqa: BLE001
        print(f"  could not shrink banner: {err}")


def set_style(name):
    """Theme for the current set; downloads its banner so the site hosts it."""
    style = dict(config.SET_STYLE.get(name) or {})
    url = style.get("banner")
    if url:
        dest = os.path.join(HERE, "site", "banner.jpg")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "LasVegasLorcanaElo/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r, open(dest, "wb") as f:
                f.write(r.read())
            shrink(dest)
            style["banner"] = "banner.jpg"
        except Exception as err:  # noqa: BLE001
            print(f"  banner download failed, linking it instead: {err}")
            if not os.path.exists(dest):
                import shutil
                shutil.copy(os.path.join(HERE, "site", "crown.png"), dest)  # link-preview fallback
    return style


def main():
    events = []
    for path in glob.glob(os.path.join(EVENT_DIR, "*.json")):
        with open(path) as f:
            ev = json.load(f)
        if ev.get("store_id") in config.EXCLUDE_STORES:
            continue
        events.append(ev)
    events.sort(key=lambda e: (e["start"], e["id"]))

    # Latest display name wins.
    names = {}
    for ev in events:
        names.update(ev["players"])

    overall = Ladder()
    seasons = defaultdict(Ladder)
    for ev in events:
        overall.play_event(ev)
        seasons[ev["set"]].play_event(ev)

    cur = current_set()
    set_order = [s for s in config.SETS if s in seasons or s == cur] + sorted(s for s in seasons if s not in config.SETS)

    upcoming = []
    up_path = os.path.join(HERE, "data", "upcoming.json")
    if os.path.exists(up_path):
        with open(up_path) as f:
            now = datetime.now(timezone.utc).isoformat()
            upcoming = [e for e in json.load(f) if (e.get("start") or "") >= now[:10]
                        and e.get("store") not in config.EXCLUDE_STORES.values()]

    results = []
    for ev in sorted(events, key=lambda e: (e["start"], e["id"]), reverse=True):
        st = [
            {"id": s["pid"], "name": names.get(str(s["pid"]), "?"), "rank": s["rank"], "rec": s["record"]}
            for s in ev["standings"]
        ]
        champ = st[0] if st else None
        results.append({
            "id": ev["id"],
            "name": ev["name"],
            "date": ev["start"][:10],
            "set": ev["set"],
            "store": ev["store"],
            "store_id": ev.get("store_id"),
            "players": ev.get("players_count") or len(ev["players"]),
            "url": ev["url"],
            "champion": champ,
            "standings": st,
        })

    # Placeholders for SCs missing from Play Hub (shown, not rated).
    by_name = {}
    for p in overall.table(names):
        by_name.setdefault(p["name"].lower(), p["id"])
    for i, m in enumerate(config.MANUAL_RESULTS):
        cid = by_name.get(m["champion"].lower())
        results.append({
            "id": f"manual-{i}",
            "name": f"{m['set']} Set Championship",
            "date": m.get("date"),
            "set": m["set"],
            "store": m["store"],
            "players": m.get("players"),
            "url": None,
            "note": m.get("note"),
            "champion": {"id": cid, "name": m["champion"], "rank": 1, "rec": m.get("record")},
            "standings": [],
        })

    for i, m in enumerate(getattr(config, "MELEE_RESULTS", [])):
        cid = by_name.get(m["champion"].lower())
        results.append({
            "id": f"melee-{i}",
            "name": f"{m['set']} Set Championship",
            "date": m.get("date"),
            "set": m["set"],
            "store": m["store"],
            "players": m.get("players"),
            "url": None,
            "melee": m.get("url") or True,
            "note": None,
            "champion": {"id": cid, "name": m["champion"], "rank": 1, "rec": m.get("record")},
            "standings": [],
        })

    tiers_path = os.path.join(HERE, "data", "store_tiers.json")
    store_tiers = {}
    if os.path.exists(tiers_path):
        with open(tiers_path) as f:
            for v in json.load(f)["stores"].values():
                store_tiers[v["name"]] = v["tier"]
    store_tiers.update(getattr(config, "STORE_TIER_OVERRIDES", {}))

    data = {
        "title": config.SITE_TITLE,
        "store_tiers": store_tiers,
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "settings": {
            "start": config.START_RATING, "k": config.K_FACTOR, "scale": config.SCALE,
            "k_new": config.K_NEW, "k_new_matches": config.K_NEW_MATCHES,
            "season_min": config.SEASON_MIN_MATCHES,
        },
        "sets": set_order,
        "current_set": cur,
        "style": set_style(cur),
        "upcoming": upcoming,
        "leaderboard": overall.table(names),
        "seasons": {s: seasons[s].table(names) for s in set_order},
        "history": {str(p): h for p, h in overall.history.items()},
        "events": results,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(events)} events, {len(data['leaderboard'])} players -> {OUT}")


if __name__ == "__main__":
    main()
