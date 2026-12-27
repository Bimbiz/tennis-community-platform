"""Players and profiles (subset of FR-12, FR-18, FR-33, FR-40)."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_session
from app.models import Player
from app.rating import glicko2
from app.rating.service import displayed_level, starting_rating
from app.schemas import PlayerCreate, PlayerOut

router = APIRouter(prefix="/players", tags=["players"])

PROVISIONAL_RD = 110.0   # above this deviation the level is marked "Provisional" (FR-04)


def to_out(p: Player) -> PlayerOut:
    return PlayerOut(
        id=p.id, name=p.name, self_assessed_level=p.self_assessed_level,
        displayed_level=displayed_level(p.glicko_rating),
        provisional=p.glicko_rd > PROVISIONAL_RD,
        confirmed_matches=p.confirmed_matches,
    )


@router.post("", response_model=PlayerOut, status_code=201)
def create_player(body: PlayerCreate, session: Session = Depends(get_session)) -> PlayerOut:
    if session.scalar(select(Player).where(Player.email == body.email)):
        raise HTTPException(status_code=409, detail="Email already registered")
    start = starting_rating(body.self_assessed_level)
    player = Player(
        name=body.name, email=body.email, self_assessed_level=body.self_assessed_level,
        glicko_rating=start, glicko_rd=glicko2.DEFAULT_RD, glicko_volatility=glicko2.DEFAULT_VOLATILITY,
        elo_rating=start,
    )
    session.add(player)
    session.commit()
    return to_out(player)


@router.get("", response_model=list[PlayerOut])
def list_players(session: Session = Depends(get_session)) -> list[PlayerOut]:
    """All players, without contact details (NFR-08). The prototype app uses it to choose the acting player."""
    return [to_out(p) for p in session.scalars(select(Player).order_by(Player.id))]


@router.get("/{player_id}", response_model=PlayerOut)
def get_player(player_id: int, session: Session = Depends(get_session)) -> PlayerOut:
    player = session.get(Player, player_id)
    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")
    return to_out(player)
