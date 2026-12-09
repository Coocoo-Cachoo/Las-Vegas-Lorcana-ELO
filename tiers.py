"""Estimate each store's Play Hub tier (Legendary / Standard) from its event activity.

Ravensburger doesn't publish store tiers, so this applies the published bars to
every event a store ran (all formats), the same way Packs.Ink's Store Status does:

  Pro-rated Legendary (one-time offer): between Sept 1 and Oct 31, 2026, 8 events,
  8 unique players and 80 tickets, plus a Hyperia City prerelease.

  Standard rules, over the last 4 complete set seasons:
    Legendary: 50 events, 50 unique players, 500 tickets, a prerelease every set
    Standard:  25 events, 25 unique players, 250 tickets, a prerelease every set

Tickets = players with a result in an event (one per person per event); if a store
never entered results, everyone who registered counts. Fans = distinct people.
Rosters of finished events are saved under data/rosters/ and never refetched.

Run after fetch.py:  python tiers.py
"""
import json
import os
import re
from collections import defaultdict
from datetime import date, datetime, timedelta

import config
from fetch import API, get_all, list_past_events, norm

HERE = os.path.dirname(os.path.abspath(__file__))
ROSTER_DIR = os.path.join(HERE, "data", "rosters")
OUT = os.path.join(HERE, "data", "store_tiers.json")

PRORATED = {"start": "2026-09-01", "end": "2026-10-31", "events": 8, "fans": 8,
            "tickets": 80, "prerelease_set": "Hyperia City"}
BARS = {"Legendary": (50, 50, 500), "Standard": (25, 25, 250)}


def local_date(e):
    # Play Hub times are UTC; Las Vegas evenings spill into the next UTC day.
    if not e.get("start_datetime"):
        return ""
    dt = datetime.fromisoformat(e["start_datetime"].replace("Z", "+00:00"))
    return (dt - timedelta(hours=8)).date().isoformat()


def is_prerelease(e):
    return e.get("event_type") == "PRERELEASE" or re.search(r"pre-?\s?release", e["name"] or "", re.I)


def roster(e):
    path = os.path.join(ROSTER_DIR, f"{e['id']}.json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    regs = get_all(f"{API}/events/{e['id']}/registrations/?page_size=100")
    played, registered = [], []
    for r in regs:
        uid = (r.get("user") or {}).get("id") or r.get("id")
        registered.append(uid)
        if (r.get("matches_won") or 0) + (r.get("matches_lost") or 0) + (r.get("matches_drawn") or 0) > 0 \
                or r.get("final_place_in_standings"):
            played.append(uid)
    data = {"played": played, "registered": registered}
    finished = (e.get("settings") or {}).get("event_lifecycle_status") == "EVENT_FINISHED"
    if finished:
        with open(path, "w") as f:
            json.dump(data, f, separators=(",", ":"))
    return data


def season_starts(events):
    """Each set's season starts at its first prerelease in the area."""
    starts = {}
    for e in events:
        if not is_prerelease(e):
            continue
        n = norm(e["name"])
        for s in config.SETS:
            if norm(s) in n and local_date(e):
                d = local_date(e)
                starts[s] = min(starts.get(s, d), d)
    return sorted(((d, s) for s, d in starts.items()))


def season_of(d, starts):
    cur = None
    for start, s in starts:
        if start <= d:
            cur = s
    return cur


def main():
    os.makedirs(ROSTER_DIR, exist_ok=True)
    events = list_past_events()
    starts = season_starts(events)
    today = date.today().isoformat()
    current = season_of(today, starts)
    order = [s for _, s in starts]
    complete = [s for s in order if s != current]
    last4 = complete[-4:]
    print(f"Current season: {current}; last 4 complete: {last4}")

    per_store = defaultdict(list)
    for e in events:
        st = e.get("store") or {}
        if st.get("id") is None:
            continue
        per_store[st["id"]].append(e)

    out = {}
    for sid, evs in per_store.items():
        name = evs[0]["store"]["name"]
        pr = {"events": 0, "tickets": 0, "fans": set(), "pre": False}
        std = {"events": 0, "tickets": 0, "fans": set(), "pre": set()}
        for e in evs:
            d = local_date(e)
            if not d:
                continue
            season = season_of(d, starts)
            in_pr = PRORATED["start"] <= d <= PRORATED["end"]
            if is_prerelease(e):
                if season == PRORATED["prerelease_set"]:
                    pr["pre"] = True
                if season in last4:
                    std["pre"].add(season)
            if not (in_pr or season in last4):
                continue
            r = roster(e)
            people = r["played"] or r["registered"]
            if not people:
                continue  # cancelled / empty events don't count
            for bucket, active in ((pr, in_pr), (std, season in last4)):
                if active:
                    bucket["events"] += 1
                    bucket["tickets"] += len(people)
                    bucket["fans"].update(people)

        prorated_ok = (pr["events"] >= PRORATED["events"] and len(pr["fans"]) >= PRORATED["fans"]
                       and pr["tickets"] >= PRORATED["tickets"] and pr["pre"])
        all_pre = len(std["pre"]) >= len(last4)
        tier = "Below Standard"
        for t, (ne, nf, nt) in BARS.items():
            if std["events"] >= ne and len(std["fans"]) >= nf and std["tickets"] >= nt and all_pre:
                tier = t
                break
        if prorated_ok:
            tier = "Legendary"
        out[str(sid)] = {
            "name": name,
            "tier": tier,
            "prorated": {"events": pr["events"], "fans": len(pr["fans"]), "tickets": pr["tickets"],
                         "prerelease": pr["pre"], "qualifies": prorated_ok},
            "standard": {"events": std["events"], "fans": len(std["fans"]), "tickets": std["tickets"],
                         "prereleases": len(std["pre"]), "sets": last4},
        }

    with open(OUT, "w") as f:
        json.dump({"computed": today, "current_season": current, "seasons": last4, "stores": out}, f, indent=1)
    counts = defaultdict(int)
    for v in out.values():
        counts[v["tier"]] += 1
    print(f"Store tiers: {dict(counts)}")


if __name__ == "__main__":
    main()
