"""Tournament life cycle, registration, Swiss rounds and standings (FR-19 to FR-22, FR-25, FR-26, FR-31).

Each action checks the tournament state first (see docs/architecture/state-diagrams.md);
an action that is not allowed in the current state returns 409 Conflict.
"""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_session
from app.deps import current_user
from app.models import FINAL_STATUSES, Match, MatchStatus, Player, Registration, Tournament, TournamentStatus
from app.pairing.swiss import PairingError, SwissPlayer, pair_round
from app.rating.service import displayed_level
from app.schemas import MatchOut, StandingOut, TournamentCreate, TournamentOut

router = APIRouter(prefix="/tournaments", tags=["tournaments"])

BYE_POINTS = 1.0


def _get(session: Session, tournament_id: int, lock: bool = False) -> Tournament:
    """Load a tournament. Actions that change it pass lock=True, so they run one at a time."""
    t = session.get(Tournament, tournament_id, with_for_update=lock, populate_existing=lock)
    if t is None:
        raise HTTPException(status_code=404, detail="Tournament not found")
    return t


def _require_organizer(t: Tournament, user: Player) -> None:
    if t.organizer_id != user.id:
        raise HTTPException(status_code=403, detail="Only the tournament organizer can do this")


def _require_status(t: Tournament, *allowed: TournamentStatus) -> None:
    if t.status not in allowed:
        raise HTTPException(status_code=409, detail=f"Not allowed while the tournament is {t.status.value}")


def _active_ids(t: Tournament) -> list[int]:
    return [r.player_id for r in t.registrations if not r.withdrawn]


def _out(t: Tournament) -> TournamentOut:
    return TournamentOut(id=t.id, name=t.name, organizer_id=t.organizer_id,
                         rounds_planned=t.rounds_planned, status=t.status, participants=len(_active_ids(t)))


def points_table(t: Tournament) -> dict[int, float]:
    """Points per active player: 1 for a win or a bye, 0 otherwise. Void matches count for nobody."""
    points = {pid: 0.0 for pid in _active_ids(t)}
    for m in t.matches:
        if m.status == MatchStatus.bye:
            points[m.player1_id] = points.get(m.player1_id, 0.0) + BYE_POINTS
        elif m.status in (MatchStatus.confirmed, MatchStatus.resolved) and m.winner_id is not None:
            points[m.winner_id] = points.get(m.winner_id, 0.0) + 1.0
    return points


@router.post("", response_model=TournamentOut, status_code=201)
def create_tournament(body: TournamentCreate, user: Player = Depends(current_user),
                      session: Session = Depends(get_session)) -> TournamentOut:
    t = Tournament(name=body.name, rounds_planned=body.rounds_planned, organizer_id=user.id)
    session.add(t)
    session.commit()
    return _out(t)


@router.get("", response_model=list[TournamentOut])
def list_tournaments(session: Session = Depends(get_session)) -> list[TournamentOut]:
    """Published tournaments, newest first. Drafts are not listed (FR-20)."""
    rows = session.scalars(select(Tournament).where(Tournament.status != TournamentStatus.draft)
                           .order_by(Tournament.id.desc()))
    return [_out(t) for t in rows]


@router.get("/{tournament_id}", response_model=TournamentOut)
def get_tournament(tournament_id: int, session: Session = Depends(get_session)) -> TournamentOut:
    return _out(_get(session, tournament_id))


@router.post("/{tournament_id}/publish", response_model=TournamentOut)
def publish(tournament_id: int, user: Player = Depends(current_user),
            session: Session = Depends(get_session)) -> TournamentOut:
    t = _get(session, tournament_id, lock=True)
    _require_organizer(t, user)
    _require_status(t, TournamentStatus.draft)
    t.status = TournamentStatus.registration_open
    session.commit()
    return _out(t)


@router.post("/{tournament_id}/registrations", response_model=TournamentOut, status_code=201)
def register(tournament_id: int, user: Player = Depends(current_user),
             session: Session = Depends(get_session)) -> TournamentOut:
    t = _get(session, tournament_id, lock=True)
    _require_status(t, TournamentStatus.registration_open)
    existing = session.scalar(select(Registration).where(
        Registration.tournament_id == t.id, Registration.player_id == user.id))
    if existing and not existing.withdrawn:
        raise HTTPException(status_code=409, detail="Already registered")
    if existing:
        existing.withdrawn = False
    else:
        session.add(Registration(tournament_id=t.id, player_id=user.id))
    session.commit()
    session.refresh(t)
    return _out(t)


@router.post("/{tournament_id}/close-registration", response_model=TournamentOut)
def close_registration(tournament_id: int, user: Player = Depends(current_user),
                       session: Session = Depends(get_session)) -> TournamentOut:
    t = _get(session, tournament_id, lock=True)
    _require_organizer(t, user)
    _require_status(t, TournamentStatus.registration_open)
    if len(_active_ids(t)) < 2:
        raise HTTPException(status_code=409, detail="At least two participants are needed")
    t.status = TournamentStatus.registration_closed
    session.commit()
    return _out(t)


@router.post("/{tournament_id}/rounds", response_model=list[MatchOut], status_code=201)
def generate_round(tournament_id: int, user: Player = Depends(current_user),
                   session: Session = Depends(get_session)) -> list[MatchOut]:
    """Generate the next Swiss round. Allowed only when all matches of the current round are final."""
    t = _get(session, tournament_id, lock=True)
    _require_organizer(t, user)
    _require_status(t, TournamentStatus.registration_closed, TournamentStatus.in_progress)
    if any(m.status not in FINAL_STATUSES for m in t.matches):
        raise HTTPException(status_code=409, detail="All results of the current round must be final first")
    current_round = max((m.round_no for m in t.matches), default=0)
    if current_round >= t.rounds_planned:
        raise HTTPException(status_code=409, detail="All planned rounds have been played")

    points = points_table(t)
    opponents: dict[int, set[int]] = {pid: set() for pid in points}
    had_bye: set[int] = set()
    for m in t.matches:
        if m.player2_id is None:
            had_bye.add(m.player1_id)
        else:
            opponents.setdefault(m.player1_id, set()).add(m.player2_id)
            opponents.setdefault(m.player2_id, set()).add(m.player1_id)
    swiss_players = [
        SwissPlayer(pid, points[pid], session.get(Player, pid).glicko_rating, opponents.get(pid, set()), pid in had_bye)
        for pid in _active_ids(t)
    ]
    try:
        pairs, bye_id = pair_round(swiss_players)
    except PairingError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc

    round_no = current_round + 1
    new = [Match(tournament_id=t.id, round_no=round_no, player1_id=a, player2_id=b) for a, b in pairs]
    if bye_id is not None:
        new.append(Match(tournament_id=t.id, round_no=round_no, player1_id=bye_id, player2_id=None,
                         status=MatchStatus.bye, winner_id=bye_id))
    session.add_all(new)
    t.status = TournamentStatus.in_progress
    session.commit()
    return [MatchOut.model_validate(m) for m in new]


@router.get("/{tournament_id}/matches", response_model=list[MatchOut])
def list_matches(tournament_id: int, session: Session = Depends(get_session)) -> list[MatchOut]:
    t = _get(session, tournament_id)
    return [MatchOut.model_validate(m) for m in sorted(t.matches, key=lambda m: (m.round_no, m.id))]


@router.get("/{tournament_id}/standings", response_model=list[StandingOut])
def standings(tournament_id: int, session: Session = Depends(get_session)) -> list[StandingOut]:
    t = _get(session, tournament_id)
    points = points_table(t)
    players = [session.get(Player, pid) for pid in points]
    players.sort(key=lambda p: (-points[p.id], -p.glicko_rating, p.id))
    return [StandingOut(position=i + 1, player_id=p.id, name=p.name, points=points[p.id],
                        displayed_level=displayed_level(p.glicko_rating)) for i, p in enumerate(players)]


@router.post("/{tournament_id}/finish", response_model=TournamentOut)
def finish(tournament_id: int, user: Player = Depends(current_user),
           session: Session = Depends(get_session)) -> TournamentOut:
    t = _get(session, tournament_id, lock=True)
    _require_organizer(t, user)
    _require_status(t, TournamentStatus.in_progress)
    if any(m.status not in FINAL_STATUSES for m in t.matches):
        raise HTTPException(status_code=409, detail="All results must be final before finishing")
    t.status = TournamentStatus.finished
    session.commit()
    return _out(t)
