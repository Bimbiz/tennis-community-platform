"""Rating module service: applies a final match result to both players' ratings.

The key rule (FR-30, NFR-13): a confirmed or resolved result changes ratings exactly once.
Two things together guarantee it:
1. the `rating_applied` flag is checked and set in the same transaction as the rating change,
   so a repeated call does nothing;
2. the caller holds a row lock on the match (see app/api/matches.py), so two simultaneous
   requests cannot both see the flag unset.
"""
from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models import Match, MatchStatus, Player, RatingHistory
from app.rating import elo, glicko2

RATED_STATUSES = {MatchStatus.confirmed, MatchStatus.resolved}

# Starting rating from the self-assessed NTRP-style level (assumption, tuned in milestone 4):
# level 3.5 -> 1500, each 0.5 level step -> 100 rating points. RD starts at 350 (provisional).
LEVEL_ANCHOR, RATING_ANCHOR, POINTS_PER_LEVEL = 3.5, 1500.0, 200.0


def starting_rating(self_assessed_level: float) -> float:
    return RATING_ANCHOR + (self_assessed_level - LEVEL_ANCHOR) * POINTS_PER_LEVEL


def displayed_level(rating: float) -> float:
    """Internal rating -> NTRP-style level rounded to 0.5 (inverse of starting_rating)."""
    level = LEVEL_ANCHOR + (rating - RATING_ANCHOR) / POINTS_PER_LEVEL
    return max(1.0, min(7.0, round(level * 2) / 2))


def _as_glicko(p: Player) -> glicko2.Glicko2Rating:
    return glicko2.Glicko2Rating(p.glicko_rating, p.glicko_rd, p.glicko_volatility)


def apply_result(session: Session, match: Match, when: datetime | None = None) -> bool:
    """Update both players' Glicko-2 and Elo ratings for a final result.

    Returns True if ratings were changed, False if nothing had to be done
    (already applied, not a rated status, or a bye). The caller commits the session,
    so the status change and the rating change are stored together.
    """
    if match.rating_applied or match.status not in RATED_STATUSES or match.player2_id is None:
        return False
    when = when or datetime.now(timezone.utc)

    # Lock both players, always in id order, so that two matches of the same player confirmed at the
    # same time are applied one after the other (no lost update) and cannot deadlock.
    locked = {
        pid: session.get(Player, pid, with_for_update=True, populate_existing=True)
        for pid in sorted((match.player1_id, match.player2_id))
    }
    p1, p2 = locked[match.player1_id], locked[match.player2_id]
    s1 = 1.0 if match.winner_id == p1.id else 0.0
    if match.winner_id not in (match.player1_id, match.player2_id):
    raise ValueError("winner_id must be one of the two players")

    # Uncertainty grows with time since each player's last match (verification plan, 4.2).
    g1, g2 = _as_glicko(p1), _as_glicko(p2)
    if p1.last_match_at:
        g1 = glicko2.inflate_for_inactivity(g1, (when - _aware(p1.last_match_at)).days)
    if p2.last_match_at:
        g2 = glicko2.inflate_for_inactivity(g2, (when - _aware(p2.last_match_at)).days)

    # Each match is its own rating period; both updates use the opponents' ratings before the match.
    n1 = glicko2.update(g1, [glicko2.GameResult(g2, s1)])
    n2 = glicko2.update(g2, [glicko2.GameResult(g1, 1.0 - s1)])
    e1, e2 = elo.update(p1.elo_rating, p2.elo_rating, s1)

    for player, new, new_elo in ((p1, n1, e1), (p2, n2, e2)):
        session.add(RatingHistory(
            player_id=player.id, match_id=match.id,
            old_rating=player.glicko_rating, new_rating=new.rating,
            old_rd=player.glicko_rd, new_rd=new.rd,
            old_elo=player.elo_rating, new_elo=new_elo,
        ))
        player.glicko_rating, player.glicko_rd, player.glicko_volatility = new.rating, new.rd, new.volatility
        player.elo_rating = new_elo
        player.confirmed_matches += 1
        player.last_match_at = when

    match.rating_applied = True
    return True


def _aware(dt: datetime) -> datetime:
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
