"""AT-30 and AT-N13: a final result changes ratings exactly once (FR-30, NFR-13); FR-03: pending results change nothing."""
from datetime import datetime, timezone

from app.models import Match, MatchStatus, Player, RatingHistory, Tournament
from app.rating.service import apply_result, starting_rating


def _setup(session):
    p1 = Player(name="A", email="a@x.kz", self_assessed_level=3.5, glicko_rating=1500, glicko_rd=200,
                glicko_volatility=0.06, elo_rating=1500)
    p2 = Player(name="B", email="b@x.kz", self_assessed_level=3.5, glicko_rating=1500, glicko_rd=200,
                glicko_volatility=0.06, elo_rating=1500)
    session.add_all([p1, p2])
    session.flush()
    t = Tournament(name="T", organizer_id=p1.id)
    session.add(t)
    session.flush()
    m = Match(tournament_id=t.id, round_no=1, player1_id=p1.id, player2_id=p2.id,
              status=MatchStatus.confirmed, winner_id=p1.id, score="6-4 6-4")
    session.add(m)
    session.commit()
    return p1, p2, m


def test_at30_confirmed_result_applied_exactly_once(session_factory):
    s = session_factory()
    p1, p2, m = _setup(s)
    assert apply_result(s, m, datetime(2027, 1, 10, tzinfo=timezone.utc)) is True
    s.commit()
    after_first = (p1.glicko_rating, p2.glicko_rating, p1.elo_rating)
    assert p1.glicko_rating > 1500 > p2.glicko_rating

    # replayed confirmation: nothing changes, no new history rows
    assert apply_result(s, m) is False
    s.commit()
    assert (p1.glicko_rating, p2.glicko_rating, p1.elo_rating) == after_first
    assert s.query(RatingHistory).count() == 2
    assert p1.confirmed_matches == p2.confirmed_matches == 1


def test_fr03_pending_and_void_results_do_not_change_ratings(session_factory):
    s = session_factory()
    p1, p2, m = _setup(s)
    for status in (MatchStatus.pending, MatchStatus.disputed, MatchStatus.void, MatchStatus.scheduled):
        m.status = status
        assert apply_result(s, m) is False
    assert p1.glicko_rating == p2.glicko_rating == 1500
    assert s.query(RatingHistory).count() == 0


def test_atn13_failed_transaction_leaves_no_partial_update(session_factory):
    s = session_factory()
    p1, p2, m = _setup(s)
    apply_result(s, m)
    s.rollback()                         # e.g. the request failed before commit
    s.expire_all()
    fresh_m = s.get(Match, m.id)
    assert fresh_m.rating_applied is False
    assert s.get(Player, p1.id).glicko_rating == 1500
    assert s.query(RatingHistory).count() == 0


def test_starting_rating_from_self_assessed_level():
    assert starting_rating(3.5) == 1500
    assert starting_rating(4.0) == 1600
    assert starting_rating(2.5) == 1300
