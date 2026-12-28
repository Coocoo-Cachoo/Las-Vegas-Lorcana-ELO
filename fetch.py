"""Pull finished Las Vegas-area Set Championships from Ravensburger Play Hub.

Each finished event is saved under data/events/. Stores sometimes fix results
late, and Play Hub can miss a round, so an event is read again every night for
its first week and then left alone. Run:  python fetch.py
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

import config

API = "https://api.ravensburgerplay.com/api/v2"
HERE = os.path.dirname(os.path.abspath(__file__))
EVENT_DIR = os.path.join(HERE, "data", "events")
INDEX_PATH = os.path.join(HERE, "data", "events_index.json")
UPCOMING_PATH = os.path.join(HERE, "data", "upcoming.json")
HEADERS = {
    "User-Agent": "LasVegasLorcanaElo/1.0 (community leaderboard)",
    "Accept": "application/json",
    "Origin": "https://tcg.ravensburgerplay.com",
    "Referer": "https://tcg.ravensburgerplay.com/",
}


def get(url, tries=4):
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.load(r)
            time.sleep(0.25)  # be polite
            return data
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None  # missing round/page: treat as empty
            if attempt == tries - 1:
                raise
            print(f"  retry {attempt + 1} for {url}: {e}", file=sys.stderr)
            time.sleep(2 * (attempt + 1))
        except Exception as e:  # noqa: BLE001
            if attempt == tries - 1:
                raise
            print(f"  retry {attempt + 1} for {url}: {e}", file=sys.stderr)
            time.sleep(2 * (attempt + 1))


def get_all(url):
    """Follow Play Hub pagination and return every result."""
    out = []
    sep = "&" if "?" in url else "?"
    page = 1
    while True:
        data = get(f"{url}{sep}page={page}")
        if data is None:
            if page == 1:
                print(f"  note: not found, skipped: {url}", file=sys.stderr)
            return out
        out.extend(data.get("results", []))
        if not data.get("next"):
            return out
        page += 1


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", (s or "").lower())


def set_in_name(name):
    n = norm(name)
    # Longest names first so "Ursula's Return" wins over shorter matches.
    for s in sorted(config.SETS, key=len, reverse=True):
        if norm(s) and norm(s) in n:
            return s
    return None


def list_events(status):
    q = urllib.parse.urlencode({
        "game_slug": "disney-lorcana",
        "latitude": config.LATITUDE,
        "longitude": config.LONGITUDE,
        "num_miles": config.RADIUS_MILES,
        "display_status": status,
        "page_size": 100,
    })
    return get_all(f"{API}/events/?{q}")


def list_past_events():
    return list_events("past")


def find_set_championships(events, finished_only=True):
    """Official SCs share a per-set event template; find those templates."""
    by_template = defaultdict(list)
    for e in events:
        by_template[e.get("event_configuration_template") or "none"].append(e)

    chosen = []
    for template, evs in by_template.items():
        if template == "none":
            continue
        known_set = config.SC_TEMPLATES.get(template)
        sc_named = [e for e in evs if re.search(r"set\s*champ", e["name"] or "", re.I)]
        if not known_set and len(sc_named) / len(evs) < 0.6:
            continue
        sets = Counter(s for s in (set_in_name(e["name"]) for e in evs) if s)
        template_set = known_set or (sets.most_common(1)[0][0] if sets else None)
        for e in evs:
            e["_set"] = template_set or set_in_name(e["name"]) or "Unknown set"
            chosen.append(e)

    ids = {e["id"] for e in chosen}
    for e in events:
        if e["id"] in config.FORCE_INCLUDE and e["id"] not in ids:
            e["_set"] = set_in_name(e["name"]) or "Unknown set"
            chosen.append(e)
    chosen = [e for e in chosen if e["id"] not in config.FORCE_EXCLUDE
              and (e.get("store") or {}).get("id") not in config.EXCLUDE_STORES]
    if not finished_only:
        return sorted(chosen, key=lambda e: e["start_datetime"])
    finished = [
        e for e in chosen
        if (e.get("settings") or {}).get("event_lifecycle_status") == "EVENT_FINISHED"
    ]
    return sorted(finished, key=lambda e: e["start_datetime"])


def player_ref(rel):
    ues = rel.get("user_event_status") or {}
    p = rel.get("player") or ues.get("user") or {}
    pid = p.get("id") or ues.get("id")
    name = ues.get("best_identifier") or p.get("best_identifier") or f"Player {pid}"
    return pid, name


def fetch_event(e):
    rounds = []
    for phase in sorted(e.get("tournament_phases") or [], key=lambda p: p.get("order_in_phases") or 0):
        for rnd in sorted(phase.get("rounds") or [], key=lambda r: r.get("round_number") or 0):
            rounds.append((phase, rnd))

    players = {}
    out_rounds = []
    for i, (phase, rnd) in enumerate(rounds, start=1):
        matches = get_all(f"{API}/tournament-rounds/{rnd['id']}/matches/paginated/?page_size=100")
        ms = []
        for m in sorted(matches, key=lambda m: m.get("table_number") or 0):
            rels = sorted(m.get("player_match_relationships") or [], key=lambda r: r.get("player_order") or 0)
            ids = []
            for rel in rels:
                pid, name = player_ref(rel)
                if pid is None:
                    continue
                players[pid] = name
                ids.append(pid)
            winner = m.get("winning_player")
            gw, gl = m.get("games_won_by_winner") or 0, m.get("games_won_by_loser") or 0
            ms.append({
                "p": ids,
                "winner": winner,
                # games from the perspective of ids[0]
                "g": [gw, gl] if winner == (ids[0] if ids else None) else [gl, gw],
                "bye": bool(m.get("match_is_bye")) or len(ids) < 2,
                "id_draw": bool(m.get("match_is_intentional_draw")),
                "draw": bool(m.get("match_is_unintentional_draw")),
                "double_loss": bool(m.get("match_is_loss")) and not winner,
                "status": m.get("status"),
            })
        out_rounds.append({
            "n": i,
            "phase": phase.get("phase_name") or "",
            "matches": ms,
        })

    standings = []
    if rounds:
        last_round = rounds[-1][1]
        rows = get_all(f"{API}/tournament-rounds/{last_round['id']}/standings/paginated/?page_size=100")
        for r in sorted(rows, key=lambda r: r.get("rank") or 999):
            p = r.get("player") or {}
            ues = r.get("user_event_status") or {}
            pid = p.get("id")
            name = ues.get("best_identifier") or p.get("best_identifier")
            if pid is not None and name:
                players.setdefault(pid, name)
            standings.append({
                "pid": pid,
                "rank": r.get("rank"),
                "record": r.get("match_record") or r.get("record"),
            })

    store = e.get("store") or {}
    return {
        "id": e["id"],
        "name": e["name"],
        "start": e["start_datetime"],
        "set": e["_set"],
        "store": store.get("name") or "",
        "store_id": store.get("id"),
        "players_count": e.get("starting_player_count") or e.get("registered_user_count"),
        "url": f"https://tcg.ravensburgerplay.com/events/{e['id']}",
        "players": {str(k): v for k, v in players.items()},
        "rounds": out_rounds,
        "standings": standings,
    }


def save_upcoming():
    """Upcoming Set Championships for the site's Upcoming tab (not rated)."""
    events = list_events("upcoming")
    scs = [e for e in find_set_championships(events, finished_only=False)
           if (e.get("event_status") or "SCHEDULED") not in ("CANCELLED", "CANCELED")]
    out = []
    for e in scs:
        store = e.get("store") or {}
        out.append({
            "id": e["id"],
            "name": e["name"],
            "start": e["start_datetime"],
            "set": e["_set"],
            "store": store.get("name"),
            "city": store.get("city"),
            "address": e.get("full_address") or store.get("full_address"),
            "cost": e.get("cost_in_cents"),
            "capacity": e.get("capacity"),
            "registered": e.get("registered_user_count"),
            "status": (e.get("settings") or {}).get("event_lifecycle_status"),
            "format": (e.get("gameplay_format") or {}).get("name"),
            "url": f"https://tcg.ravensburgerplay.com/events/{e['id']}",
        })
    with open(UPCOMING_PATH, "w") as f:
        json.dump(out, f, indent=1)
    print(f"{len(events)} upcoming events, {len(out)} upcoming Set Championships")


REREAD_DAYS = 7


def still_settling(start):
    """True for a week after an event starts, while late fixes can still arrive."""
    began = datetime.fromisoformat(start.replace("Z", "+00:00"))
    return datetime.now(timezone.utc) - began < timedelta(days=REREAD_DAYS)


def lost_something(new, old):
    """Play Hub sometimes answers "not found" for a round or the standings.
    A copy with fewer matches or standings never replaces a fuller one."""
    def matches(d):
        return sum(len(r["matches"]) for r in d["rounds"])
    return matches(new) < matches(old) or len(new["standings"]) < len(old["standings"])


def main():
    try:
        save_upcoming()
    except Exception as err:  # noqa: BLE001
        # Stopping here keeps yesterday's page up. Going on would publish an
        # empty Upcoming tab, because the list isn't saved between runs.
        sys.exit(f"Could not read the upcoming Set Championships, so nothing was updated: {err}")
    os.makedirs(EVENT_DIR, exist_ok=True)
    print("Listing past Las Vegas-area events…")
    events = list_past_events()
    scs = find_set_championships(events)
    print(f"{len(events)} past events, {len(scs)} finished Set Championships")

    new = updated = failed = 0
    for e in scs:
        path = os.path.join(EVENT_DIR, f"{e['id']}.json")
        saved = None
        if os.path.exists(path):
            if not still_settling(e["start_datetime"]):
                continue
            with open(path) as f:
                saved = json.load(f)
        print(f"  {'checking again' if saved else 'fetching'} {e['start_datetime'][:10]} {e['name']} ({(e.get('store') or {}).get('name')})")
        try:
            data = fetch_event(e)
        except Exception as err:  # noqa: BLE001
            print(f"  ERROR on event {e['id']}, will retry next run: {err}", file=sys.stderr)
            failed += 1
            continue
        if not any(r["matches"] for r in data["rounds"]):
            print(f"  skipped event {e['id']}: no matches recorded", file=sys.stderr)
            continue
        if saved:
            if data == saved:
                continue
            if lost_something(data, saved):
                print(f"  kept the saved copy of event {e['id']}: tonight's is missing something", file=sys.stderr)
                continue
            updated += 1
        else:
            new += 1
        with open(path, "w") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

    index = [{"id": e["id"], "start": e["start_datetime"], "set": e["_set"]} for e in scs]
    with open(INDEX_PATH, "w") as f:
        json.dump(index, f, indent=1)
    print(f"Done: {new} new event(s) saved, {updated} updated, {failed} failed.")


if __name__ == "__main__":
    main()
