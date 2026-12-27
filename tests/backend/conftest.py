"""Test setup: every test gets a fresh in-memory SQLite database and an API client."""
import os

os.environ.setdefault("DATABASE_URL", "sqlite://")   # never touch a real database file in tests

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from sqlalchemy import create_engine

from app.db import Base, get_session
from app.main import app


@pytest.fixture()
def session_factory():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    yield sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    engine.dispose()


@pytest.fixture()
def client(session_factory):
    def override():
        s = session_factory()
        try:
            yield s
        finally:
            s.close()

    app.dependency_overrides[get_session] = override
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture()
def make_player(client):
    counter = {"n": 0}

    def _make(level=3.5, name=None):
        counter["n"] += 1
        n = counter["n"]
        r = client.post("/players", json={"name": name or f"Player {n}", "email": f"p{n}@example.com",
                                          "self_assessed_level": level})
        assert r.status_code == 201, r.text
        return r.json()["id"]
    return _make


def as_user(user_id):
    return {"X-User-Id": str(user_id)}
