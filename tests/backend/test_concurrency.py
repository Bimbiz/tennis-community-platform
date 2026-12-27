"""AT-30, AT-N13 under load: simultaneous confirmations change ratings exactly once.

Needs a real PostgreSQL, because SQLite has no row locks. Set TEST_DATABASE_URL to run it
(CI does); otherwise the test is skipped.
"""
import os
import threading

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db import Base, get_session
from app.main import app
from app.models import RatingHistory
from conftest import as_user

URL = os.getenv("TEST_DATABASE_URL")
pytestmark = pytest.mark.skipif(not URL, reason="TEST_DATABASE_URL is not set")


@pytest.fixture()
def pg():
    engine = create_engine(URL, pool_size=20)
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    factory = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

    def override():
        with factory() as s:
            yield s

    app.dependency_overrides[get_session] = override
    yield TestClient(app), factory
    app.dependency_overrides.clear()
    engine.dispose()


def _together(calls):
    barrier, codes = threading.Barrier(len(calls)), []

    def run(call):
        barrier.wait()
        codes.append(call().status_code)

    threads = [threading.Thread(target=run, args=(c,)) for c in calls]
    [t.start() for t in threads]
    [t.join() for t in threads]
    return codes


def _pending_match(client, organizer, a, b):
    h = as_user(organizer)
    tid = client.post("/tournaments", headers=h, json={"name": "T"}).json()["id"]
    client.post(f"/tournaments/{tid}/publish", headers=h)
    for p in (a, b):
        client.post(f"/tournaments/{tid}/registrations", headers=as_user(p))
    client.post(f"/tournaments/{tid}/close-registration", headers=h)
    m = client.post(f"/tournaments/{tid}/rounds", headers=h).json()[0]["id"]
    client.post(f"/matches/{m}/result", headers=as_user(a), json={"score": "6-0 6-0", "winner_id": a})
    return m


def _players(client, n, prefix):
    return [client.post("/players", json={"name": "P", "email": f"{prefix}{i}@example.com",
                                          "self_assessed_level": 3.5}).json()["id"] for i in range(n)]


def test_simultaneous_confirmations_apply_once(pg):
    client, factory = pg
    for trial in range(10):
        organizer, a, b = _players(client, 3, f"t{trial}_")
        m = _pending_match(client, organizer, a, b)
        codes = _together([lambda: client.post(f"/matches/{m}/confirm", headers=as_user(b))] * 6)
        assert sorted(codes) == [200] + [409] * 5
        with factory() as s:
            assert s.query(RatingHistory).filter_by(match_id=m).count() == 2


def test_two_matches_of_one_player_are_both_counted(pg):
    client, _ = pg
    for trial in range(10):
        organizer, a, b, c = _players(client, 4, f"u{trial}_")
        m1, m2 = _pending_match(client, organizer, a, b), _pending_match(client, organizer, a, c)
        codes = _together([lambda: client.post(f"/matches/{m1}/confirm", headers=as_user(b)),
                           lambda: client.post(f"/matches/{m2}/confirm", headers=as_user(c))])
        assert codes == [200, 200]
        assert client.get(f"/players/{a}").json()["confirmed_matches"] == 2
