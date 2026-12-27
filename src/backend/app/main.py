"""FastAPI application: Amateur Tennis Community Platform backend (prototype for MTR).

Run locally:  uvicorn app.main:app --reload   (from src/backend)
API docs:     http://localhost:8000/docs
"""
from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import matches, players, tournaments
from app.db import Base, engine


@asynccontextmanager
async def lifespan(_: FastAPI):
    # Prototype: tables are created on start. Milestone 2 replaces this with migrations.
    Base.metadata.create_all(engine)
    yield


app = FastAPI(
    lifespan=lifespan,
    title="Amateur Tennis Community Platform API",
    version="0.1.0",
    description="Prototype of the core scenario: tournament, Swiss rounds, result confirmation and rating update.",
)


# Lets the Flutter app run in a local browser during development. The Android app does not need it.
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(players.router)
app.include_router(tournaments.router)
app.include_router(matches.router)
