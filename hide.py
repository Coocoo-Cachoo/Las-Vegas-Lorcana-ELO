"""Hide players who asked not to be named.

The list lives in a private GitHub setting, never in this repo: Settings >
Secrets and variables > Actions > secret HIDDEN_PLAYERS. One entry per line, a
Play Hub player id, Play Hub name or Melee name. Use one line for each name a
player has used, plus their id.

Runs after fetch.py and before anything is saved to the repo, and swaps those
players' names for "Hidden player" in every saved event file. Once a player is
hidden in one file their id stays hidden, even if they change their name.
Results are kept, so nobody else's rating changes. Never prints names: the
run logs are public.
"""
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
EVENT_DIR = os.path.join(HERE, "data", "events")
HIDDEN_NAME = "Hidden player"


def wanted():
    """Names and ids to hide, lowercase."""
    lines = os.environ.get("HIDDEN_PLAYERS", "").splitlines()
    return {x.strip().lower() for x in lines if x.strip()}


def main(event_dir=EVENT_DIR):
    want = wanted()
    events = {}
    for path in glob.glob(os.path.join(event_dir, "*.json")):
        with open(path) as f:
            events[path] = json.load(f)
    ids = {pid for ev in events.values() for pid, name in ev["players"].items()
           if name == HIDDEN_NAME or pid in want or name.strip().lower() in want}
    changed = 0
    for path, ev in events.items():
        hits = [p for p in ev["players"] if p in ids and ev["players"][p] != HIDDEN_NAME]
        if not hits:
            continue
        for p in hits:
            ev["players"][p] = HIDDEN_NAME
        with open(path, "w") as f:
            json.dump(ev, f, ensure_ascii=False, separators=(",", ":"))
        changed += 1
    print(f"{len(ids)} hidden player(s), {changed} file(s) changed")


if __name__ == "__main__":
    main()
