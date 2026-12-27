"""Result submission, confirmation, dispute and resolution (FR-27 to FR-30, FR-41, FR-42).

Match state diagram: docs/architecture/state-diagrams.md, section 1.
Ratings change only when a match becomes Confirmed or Resolved, in the same transaction.
"""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_session
from app.deps import current_user
from app.models import Match, MatchStatus, Player, ResultEvent, Tournament
from app.rating.service import apply_result
from app.schemas import MatchOut, ResolveDispute, ResultSubmit, sets_won

router = APIRouter(prefix="/matches", tags=["matches"])


def _get(session: Session, match_id: int) -> Match:
    """Load the match and lock its row until the transaction ends (SELECT ... FOR UPDATE).

    Without the lock, two simultaneous confirmations would both read "pending" and both
    update the ratings. With it, the second request waits, then sees "confirmed" and gets 409.
    """
    m = session.get(Match, match_id, with_for_update=True, populate_existing=True)
    if m is None:
        raise HTTPException(status_code=404, detail="Match not found")
    return m


def _participants(m: Match) -> set[int]:
    return {m.player1_id, m.player2_id} - {None}


def _log(session: Session, m: Match, actor: Player, action: str, old: MatchStatus, detail: str | None = None) -> None:
    session.add(ResultEvent(match_id=m.id, actor_id=actor.id, action=action,
                            old_status=old.value, new_status=m.status.value, detail=detail))


def _require_winner_matches_score(m: Match, score: str, winner_id: int) -> None:
    """The winner must have won more sets, so a typing mistake cannot move the ratings the wrong way."""
    first, second = sets_won(score)
    if first == second or winner_id != (m.player1_id if first > second else m.player2_id):
        raise HTTPException(status_code=422, detail="The winner does not match the score")


@router.post("/{match_id}/result", response_model=MatchOut)
def submit_result(match_id: int, body: ResultSubmit, user: Player = Depends(current_user),
                  session: Session = Depends(get_session)) -> MatchOut:
    """A participant submits the score; it stays pending until the opponent confirms (FR-27)."""
    m = _get(session, match_id)
    if user.id not in _participants(m):
        raise HTTPException(status_code=403, detail="Only a participant of this match can submit its score")
    if m.status != MatchStatus.scheduled:
        raise HTTPException(status_code=409, detail=f"Cannot submit a score for a {m.status.value} match")
    if body.winner_id not in _participants(m):
        raise HTTPException(status_code=422, detail="The winner must be a participant of this match")
    _require_winner_matches_score(m, body.score, body.winner_id)
    old = m.status
    m.score, m.winner_id, m.submitted_by, m.status = body.score, body.winner_id, user.id, MatchStatus.pending
    _log(session, m, user, "submit", old, body.score)
    session.commit()
    return MatchOut.model_validate(m)


def _require_opponent(m: Match, user: Player) -> None:
    """Only the other side may confirm or dispute (FR-28): not the submitter, not an outsider."""
    if user.id not in _participants(m) or user.id == m.submitted_by:
        raise HTTPException(status_code=403, detail="Only the opponent of the submitting player can do this")
    if m.status != MatchStatus.pending:
        raise HTTPException(status_code=409, detail=f"The match is {m.status.value}, not pending")


@router.post("/{match_id}/confirm", response_model=MatchOut)
def confirm_result(match_id: int, user: Player = Depends(current_user),
                   session: Session = Depends(get_session)) -> MatchOut:
    m = _get(session, match_id)
    _require_opponent(m, user)
    old = m.status
    m.status = MatchStatus.confirmed
    apply_result(session, m)            # rating update in the same transaction (FR-30)
    _log(session, m, user, "confirm", old)
    session.commit()
    return MatchOut.model_validate(m)


@router.post("/{match_id}/dispute", response_model=MatchOut)
def dispute_result(match_id: int, user: Player = Depends(current_user),
                   session: Session = Depends(get_session)) -> MatchOut:
    m = _get(session, match_id)
    _require_opponent(m, user)
    old = m.status
    m.status = MatchStatus.disputed
    _log(session, m, user, "dispute", old)
    session.commit()
    return MatchOut.model_validate(m)


@router.post("/{match_id}/resolve", response_model=MatchOut)
def resolve_dispute(match_id: int, body: ResolveDispute, user: Player = Depends(current_user),
                    session: Session = Depends(get_session)) -> MatchOut:
    """The organizer records a corrected score or voids the match (FR-29, FR-41)."""
    m = _get(session, match_id)
    t = session.get(Tournament, m.tournament_id)
    if t.organizer_id != user.id:
        raise HTTPException(status_code=403, detail="Only the tournament organizer can resolve disputes")
    if m.status != MatchStatus.disputed:
        raise HTTPException(status_code=409, detail="Only disputed matches can be resolved")
    played_in_match = user.id in _participants(m)
    old = m.status
    if body.void or played_in_match:
        if not body.void:
            raise HTTPException(status_code=403, detail="An organizer who played in the match can only void it (FR-41)")
        m.status = MatchStatus.void
        m.winner_id = None
        _log(session, m, user, "void", old)
    else:
        if body.score is None or body.winner_id not in _participants(m):
            raise HTTPException(status_code=422, detail="A corrected score and a valid winner are required")
        _require_winner_matches_score(m, body.score, body.winner_id)
        m.score, m.winner_id, m.status = body.score, body.winner_id, MatchStatus.resolved
        apply_result(session, m)
        _log(session, m, user, "resolve", old, body.score)
    session.commit()
    return MatchOut.model_validate(m)
