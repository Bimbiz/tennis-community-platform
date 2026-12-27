"""Demo helper for the MTR live demonstration.

Creates an organizer and 8 players, a published tournament with everyone registered and
registration closed, then generates round 1. Run against a running backend:

    python scripts/demo_seed.py               (default http://localhost:8000)
    python scripts/demo_seed.py http://localhost:8000

After it finishes, continue in Swagger UI (/docs): submit a score as one player
(header X-User-Id), confirm it as the opponent, and watch the ratings and standings change.
"""
import sys
import uuid

import httpx

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000"
PLAYERS = [("Aigerim", 2.5), ("Daniyar", 3.0), ("Madina", 3.0), ("Nurlan", 3.5),
           ("Aruzhan", 3.5), ("Timur", 4.0), ("Arlan", 4.0), ("Dana", 4.5)]


def main() -> None:
    with httpx.Client(base_url=BASE, timeout=10) as c:
        c.get("/health").raise_for_status()
        tag = uuid.uuid4().hex[:8]          # unique emails, so the script can be run again
        org = c.post("/players", json={"name": "Organizer", "email": f"org{tag}@demo.kz", "self_assessed_level": 4.0}).raise_for_status().json()
        ids = []
        for name, level in PLAYERS:
            p = c.post("/players", json={"name": name, "email": f"{name.lower()}{tag}@demo.kz", "self_assessed_level": level}).raise_for_status().json()
            ids.append(p["id"])
        h = {"X-User-Id": str(org["id"])}
        t = c.post("/tournaments", headers=h, json={"name": "Astana Winter Cup (demo)", "rounds_planned": 3}).raise_for_status().json()
        c.post(f"/tournaments/{t['id']}/publish", headers=h).raise_for_status()
        for pid in ids:
            c.post(f"/tournaments/{t['id']}/registrations", headers={"X-User-Id": str(pid)}).raise_for_status()
        c.post(f"/tournaments/{t['id']}/close-registration", headers=h).raise_for_status()
        matches = c.post(f"/tournaments/{t['id']}/rounds", headers=h).raise_for_status().json()

        print(f"Organizer id: {org['id']}   Tournament id: {t['id']}")
        print("Players:", ", ".join(f"{n} (id {i}, level {l})" for (n, l), i in zip(PLAYERS, ids)))
        print("Round 1:")
        for m in matches:
            print(f"  match {m['id']}: player {m['player1_id']} vs player {m['player2_id']}")
        print(f"Open {BASE}/docs to continue the demo.")


if __name__ == "__main__":
    main()
