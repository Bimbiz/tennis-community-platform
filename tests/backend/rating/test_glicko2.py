"""AT-02: Glicko-2 update (FR-02). Reference values from Glickman, "Example of the Glicko-2 system"."""
import pytest

from app.rating import glicko2
from app.rating.glicko2 import GameResult, Glicko2Rating


def test_at02_glickman_reference_example():
    player = Glicko2Rating(1500, 200, 0.06)
    games = [
        GameResult(Glicko2Rating(1400, 30), 1.0),
        GameResult(Glicko2Rating(1550, 100), 0.0),
        GameResult(Glicko2Rating(1700, 300), 0.0),
    ]
    new = glicko2.update(player, games)
    assert new.rating == pytest.approx(1464.06, abs=0.01)
    assert new.rd == pytest.approx(151.52, abs=0.01)
    assert new.volatility == pytest.approx(0.05999, abs=0.00001)


def test_win_raises_and_loss_lowers_rating():
    a, b = Glicko2Rating(1500, 200), Glicko2Rating(1500, 200)
    assert glicko2.update(a, [GameResult(b, 1.0)]).rating > 1500
    assert glicko2.update(a, [GameResult(b, 0.0)]).rating < 1500


def test_playing_reduces_uncertainty():
    a = Glicko2Rating(1500, 350)
    assert glicko2.update(a, [GameResult(Glicko2Rating(1500, 100), 1.0)]).rd < 350


def test_inactivity_increases_uncertainty_but_not_above_new_player():
    a = Glicko2Rating(1600, 80, 0.06)
    after_year = glicko2.inflate_for_inactivity(a, 365)
    assert after_year.rd > 80
    assert after_year.rating == 1600
    assert glicko2.inflate_for_inactivity(a, 100_000).rd == glicko2.MAX_RD


def test_expected_score_is_symmetric():
    a, b = Glicko2Rating(1700, 50), Glicko2Rating(1500, 50)
    assert glicko2.expected_score(a, b) > 0.5
    assert glicko2.expected_score(a, b) + glicko2.expected_score(b, a) == pytest.approx(1.0, abs=1e-9)
