"""Elo baseline (verification plan, section 4)."""
import pytest

from app.rating import elo


def test_equal_players_have_even_chances():
    assert elo.expected_score(1500, 1500) == pytest.approx(0.5)


def test_400_points_means_ten_to_one():
    assert elo.expected_score(1900, 1500) == pytest.approx(10 / 11, abs=1e-6)


def test_update_is_zero_sum_and_follows_k_factor():
    a, b = elo.update(1500, 1500, 1.0, k=32)
    assert a == pytest.approx(1516)
    assert b == pytest.approx(1484)
    assert a + b == pytest.approx(3000)


def test_upset_moves_ratings_more_than_expected_win():
    upset_gain = elo.update(1400, 1600, 1.0)[0] - 1400
    expected_gain = elo.update(1600, 1400, 1.0)[0] - 1600
    assert upset_gain > expected_gain
