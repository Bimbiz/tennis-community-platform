"""SC-1 core scenario through the API, plus permission and state checks.

8 players -> organizer creates and publishes a tournament -> players register -> registration closes
-> 3 Swiss rounds: one player submits the score, the opponent confirms -> ratings change -> standings.
One match is disputed and resolved by the organizer.
"""
from conftest import as_user


def _play_round(client, tid, organizer, dispute_first=False):
    matches = client.post(f"/tournaments/{tid}/rounds", headers=as_user(organizer))
    assert matches.status_code == 201, matches.text
    for i, m in enumerate(matches.json()):
        if m["player2_id"] is None:
            continue
        p1, p2 = m["player1_id"], m["player2_id"]
        r = client.post(f"/matches/{m['id']}/result", headers=as_user(p1),
                        json={"score": "6-3 6-4", "winner_id": p1})
        assert r.status_code == 200 and r.json()["status"] == "pending"
        if dispute_first and i == 0:
            assert client.post(f"/matches/{m['id']}/dispute", headers=as_user(p2)).json()["status"] == "disputed"
            r = client.post(f"/matches/{m['id']}/resolve", headers=as_user(organizer),
                            json={"score": "6-4 3-6 8-10", "winner_id": p2})
            assert r.status_code == 200 and r.json()["status"] == "resolved"
        else:
            r = client.post(f"/matches/{m['id']}/confirm", headers=as_user(p2))
            assert r.status_code == 200 and r.json()["status"] == "confirmed"
    return matches.json()


def test_sc1_tournament_end_to_end(client, make_player):
    organizer = make_player(4.0, "Organizer")
    players = [make_player(level) for level in (2.5, 3.0, 3.0, 3.5, 3.5, 4.0, 4.0, 4.5)]

    tid = client.post("/tournaments", headers=as_user(organizer), json={"name": "Astana Winter Cup", "rounds_planned": 3}).json()["id"]
    assert client.get("/tournaments").json() == []              # a draft is not in the list (FR-20)
    assert client.post(f"/tournaments/{tid}/publish", headers=as_user(organizer)).json()["status"] == "registration_open"
    assert [t["id"] for t in client.get("/tournaments").json()] == [tid]
    for p in players:
        assert client.post(f"/tournaments/{tid}/registrations", headers=as_user(p)).status_code == 201
    assert client.post(f"/tournaments/{tid}/close-registration", headers=as_user(organizer)).json()["participants"] == 8

    before = {p: client.get(f"/players/{p}").json() for p in players}
    _play_round(client, tid, organizer, dispute_first=True)
    _play_round(client, tid, organizer)
    _play_round(client, tid, organizer)

    # 4th round is not allowed: 3 rounds planned
    assert client.post(f"/tournaments/{tid}/rounds", headers=as_user(organizer)).status_code == 409
    assert client.post(f"/tournaments/{tid}/finish", headers=as_user(organizer)).json()["status"] == "finished"

    standings = client.get(f"/tournaments/{tid}/standings").json()
    assert len(standings) == 8
    assert sum(s["points"] for s in standings) == 12            # 4 matches x 3 rounds, one point each
    assert standings[0]["points"] == 3                          # one player won all three rounds

    after = {p: client.get(f"/players/{p}").json() for p in players}
    assert all(after[p]["confirmed_matches"] == 3 for p in players)
    assert any(after[p]["displayed_level"] != before[p]["displayed_level"] for p in players)


def test_permissions_and_states(client, make_player):
    organizer, a, b, outsider = (make_player() for _ in range(4))
    tid = client.post("/tournaments", headers=as_user(organizer), json={"name": "T"}).json()["id"]

    # cannot register before publishing; only organizer can publish
    assert client.post(f"/tournaments/{tid}/registrations", headers=as_user(a)).status_code == 409
    assert client.post(f"/tournaments/{tid}/publish", headers=as_user(a)).status_code == 403
    client.post(f"/tournaments/{tid}/publish", headers=as_user(organizer))
    client.post(f"/tournaments/{tid}/registrations", headers=as_user(a))
    assert client.post(f"/tournaments/{tid}/registrations", headers=as_user(a)).status_code == 409   # duplicate (FR-22)
    client.post(f"/tournaments/{tid}/registrations", headers=as_user(b))
    client.post(f"/tournaments/{tid}/close-registration", headers=as_user(organizer))
    assert client.post(f"/tournaments/{tid}/registrations", headers=as_user(outsider)).status_code == 409   # closed
    m = client.post(f"/tournaments/{tid}/rounds", headers=as_user(organizer)).json()[0]

    # the organizer did not play, so cannot submit the score for the players (FR-41)
    assert client.post(f"/matches/{m['id']}/result", headers=as_user(organizer),
                       json={"score": "6-0 6-0", "winner_id": a}).status_code == 403

    # outsider cannot submit; submitter cannot confirm own score (FR-28)
    assert client.post(f"/matches/{m['id']}/result", headers=as_user(outsider),
                       json={"score": "6-0 6-0", "winner_id": a}).status_code == 403
    client.post(f"/matches/{m['id']}/result", headers=as_user(a), json={"score": "6-0 6-0", "winner_id": a})
    assert client.post(f"/matches/{m['id']}/confirm", headers=as_user(a)).status_code == 403
    assert client.post(f"/matches/{m['id']}/confirm", headers=as_user(outsider)).status_code == 403

    # pending result does not change ratings (FR-03)
    assert client.get(f"/players/{a}").json()["confirmed_matches"] == 0

    # next round blocked until results are final
    assert client.post(f"/tournaments/{tid}/rounds", headers=as_user(organizer)).status_code == 409

    # confirm once works, second confirm is rejected and changes nothing (FR-30)
    assert client.post(f"/matches/{m['id']}/confirm", headers=as_user(b)).status_code == 200
    level_after = client.get(f"/players/{a}").json()
    assert client.post(f"/matches/{m['id']}/confirm", headers=as_user(b)).status_code == 409
    assert client.get(f"/players/{a}").json() == level_after


def test_invalid_score_rejected(client, make_player):
    organizer, a, b = (make_player() for _ in range(3))
    tid = client.post("/tournaments", headers=as_user(organizer), json={"name": "T"}).json()["id"]
    client.post(f"/tournaments/{tid}/publish", headers=as_user(organizer))
    for p in (a, b):
        client.post(f"/tournaments/{tid}/registrations", headers=as_user(p))
    client.post(f"/tournaments/{tid}/close-registration", headers=as_user(organizer))
    m = client.post(f"/tournaments/{tid}/rounds", headers=as_user(organizer)).json()[0]
    r = client.post(f"/matches/{m['id']}/result", headers=as_user(a), json={"score": "six love", "winner_id": a})
    assert r.status_code == 422

    # the winner must match the score; player 1 games come first
    p1, p2 = m["player1_id"], m["player2_id"]
    for score, winner in (("6-0 6-0", p2), ("4-6 3-6", p1), ("6-4 4-6", p1)):
        r = client.post(f"/matches/{m['id']}/result", headers=as_user(p1), json={"score": score, "winner_id": winner})
        assert r.status_code == 422, score
    r = client.post(f"/matches/{m['id']}/result", headers=as_user(p1), json={"score": "4-6 7-6(5) 6-7(3)", "winner_id": p2})
    assert r.status_code == 200
    assert r.json()["submitted_by"] == p1


def test_invalid_corrected_score_keeps_the_dispute(client, make_player):
    organizer, a, b = (make_player() for _ in range(3))
    tid = client.post("/tournaments", headers=as_user(organizer), json={"name": "T"}).json()["id"]
    client.post(f"/tournaments/{tid}/publish", headers=as_user(organizer))
    for p in (a, b):
        client.post(f"/tournaments/{tid}/registrations", headers=as_user(p))
    client.post(f"/tournaments/{tid}/close-registration", headers=as_user(organizer))
    m = client.post(f"/tournaments/{tid}/rounds", headers=as_user(organizer)).json()[0]
    p1, p2 = m["player1_id"], m["player2_id"]
    client.post(f"/matches/{m['id']}/result", headers=as_user(p1), json={"score": "6-0 6-0", "winner_id": p1})
    client.post(f"/matches/{m['id']}/dispute", headers=as_user(p2))
    for body in ({"score": "6-0 6-0", "winner_id": p2}, {"score": "love", "winner_id": p1}):
        r = client.post(f"/matches/{m['id']}/resolve", headers=as_user(organizer), json=body)
        assert r.status_code == 422, r.text
    assert client.get(f"/tournaments/{tid}/matches").json()[0]["status"] == "disputed"


def test_player_list_has_no_contact_details(client, make_player):
    ids = [make_player(), make_player()]
    rows = client.get("/players").json()
    assert [r["id"] for r in rows] == ids
    assert all("email" not in r for r in rows)


def test_organizer_who_played_can_only_void(client, make_player):
    organizer, b = make_player(), make_player()
    tid = client.post("/tournaments", headers=as_user(organizer), json={"name": "T"}).json()["id"]
    client.post(f"/tournaments/{tid}/publish", headers=as_user(organizer))
    for p in (organizer, b):
        client.post(f"/tournaments/{tid}/registrations", headers=as_user(p))
    client.post(f"/tournaments/{tid}/close-registration", headers=as_user(organizer))
    m = client.post(f"/tournaments/{tid}/rounds", headers=as_user(organizer)).json()[0]
    client.post(f"/matches/{m['id']}/result", headers=as_user(organizer), json={"score": "6-0 6-0", "winner_id": organizer})
    client.post(f"/matches/{m['id']}/dispute", headers=as_user(b))
    r = client.post(f"/matches/{m['id']}/resolve", headers=as_user(organizer), json={"score": "6-0 6-0", "winner_id": organizer})
    assert r.status_code == 403                                   # FR-41
    r = client.post(f"/matches/{m['id']}/resolve", headers=as_user(organizer), json={"void": True})
    assert r.json()["status"] == "void"
    assert client.get(f"/players/{b}").json()["confirmed_matches"] == 0
