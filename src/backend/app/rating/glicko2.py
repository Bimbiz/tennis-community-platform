"""Glicko-2 rating calculation (FR-02).

Follows M. E. Glickman, "Example of the Glicko-2 system" (glicko.net/glicko/glicko2.pdf).
The functions are pure: they take ratings and results and return new ratings,
without touching the database. The Rating module service decides when they are called.

Notation (Glickman's paper):
    r, RD, sigma  - rating, rating deviation and volatility on the public scale
    mu, phi       - rating and deviation on the internal Glicko-2 scale
"""
from __future__ import annotations

import math
from dataclasses import dataclass

SCALE = 173.7178          # converts between the public and the Glicko-2 scale
DEFAULT_RATING = 1500.0
DEFAULT_RD = 350.0        # a brand-new player: very uncertain ("provisional")
DEFAULT_VOLATILITY = 0.06
TAU = 0.5                 # system constant: how fast volatility may change
EPSILON = 0.000001        # convergence tolerance of the volatility iteration
MAX_RD = 350.0            # inactivity never makes a rating more uncertain than a new one


@dataclass(frozen=True)
class Glicko2Rating:
    rating: float = DEFAULT_RATING
    rd: float = DEFAULT_RD
    volatility: float = DEFAULT_VOLATILITY


@dataclass(frozen=True)
class GameResult:
    """One game from the player's point of view. score: 1 win, 0.5 draw, 0 loss."""
    opponent: Glicko2Rating
    score: float


def _g(phi: float) -> float:
    return 1.0 / math.sqrt(1.0 + 3.0 * phi * phi / (math.pi * math.pi))


def _expected(mu: float, mu_j: float, phi_j: float) -> float:
    return 1.0 / (1.0 + math.exp(-_g(phi_j) * (mu - mu_j)))


def expected_score(player: Glicko2Rating, opponent: Glicko2Rating) -> float:
    """Predicted probability that `player` beats `opponent` (used for evaluation and matchmaking)."""
    mu, mu_j = (player.rating - DEFAULT_RATING) / SCALE, (opponent.rating - DEFAULT_RATING) / SCALE
    phi_j = opponent.rd / SCALE
    return _expected(mu, mu_j, phi_j)


def _new_volatility(phi: float, sigma: float, delta: float, v: float, tau: float) -> float:
    """Step 5 of Glickman's paper: Illinois algorithm for the new volatility."""
    a = math.log(sigma * sigma)

    def f(x: float) -> float:
        ex = math.exp(x)
        num = ex * (delta * delta - phi * phi - v - ex)
        den = 2.0 * (phi * phi + v + ex) ** 2
        return num / den - (x - a) / (tau * tau)

    big_a = a
    if delta * delta > phi * phi + v:
        big_b = math.log(delta * delta - phi * phi - v)
    else:
        k = 1
        while f(a - k * tau) < 0:
            k += 1
        big_b = a - k * tau

    f_a, f_b = f(big_a), f(big_b)
    while abs(big_b - big_a) > EPSILON:
        c = big_a + (big_a - big_b) * f_a / (f_b - f_a)
        f_c = f(c)
        if f_c * f_b <= 0:
            big_a, f_a = big_b, f_b
        else:
            f_a = f_a / 2.0
        big_b, f_b = c, f_c
    return math.exp(big_a / 2.0)


def update(player: Glicko2Rating, games: list[GameResult], tau: float = TAU) -> Glicko2Rating:
    """Return the player's rating after one rating period containing `games`.

    In this project each confirmed match is processed as its own rating period
    (see the verification and evaluation plan, section 4.2).
    """
    mu = (player.rating - DEFAULT_RATING) / SCALE
    phi = player.rd / SCALE
    sigma = player.volatility

    if not games:
        # Step 6 only: uncertainty grows when the player did not play.
        phi_star = math.sqrt(phi * phi + sigma * sigma)
        return Glicko2Rating(player.rating, min(phi_star * SCALE, MAX_RD), sigma)

    v_inv = 0.0
    delta_sum = 0.0
    for game in games:
        mu_j = (game.opponent.rating - DEFAULT_RATING) / SCALE
        phi_j = game.opponent.rd / SCALE
        g_j = _g(phi_j)
        e_j = _expected(mu, mu_j, phi_j)
        v_inv += g_j * g_j * e_j * (1.0 - e_j)
        delta_sum += g_j * (game.score - e_j)
    v = 1.0 / v_inv
    delta = v * delta_sum

    sigma_new = _new_volatility(phi, sigma, delta, v, tau)
    phi_star = math.sqrt(phi * phi + sigma_new * sigma_new)
    phi_new = 1.0 / math.sqrt(1.0 / (phi_star * phi_star) + 1.0 / v)
    mu_new = mu + phi_new * phi_new * delta_sum

    return Glicko2Rating(
        rating=mu_new * SCALE + DEFAULT_RATING,
        rd=min(phi_new * SCALE, MAX_RD),
        volatility=sigma_new,
    )


def inflate_for_inactivity(player: Glicko2Rating, days_inactive: float, period_days: float = 30.0) -> Glicko2Rating:
    """Increase the rating deviation for the time since the player's last match.

    Each `period_days` without a match counts as one empty rating period
    (phi^2 grows by sigma^2 per period). Capped at MAX_RD.
    """
    periods = max(days_inactive, 0.0) / period_days
    phi = player.rd / SCALE
    phi_new = math.sqrt(phi * phi + periods * player.volatility * player.volatility)
    return Glicko2Rating(player.rating, min(phi_new * SCALE, MAX_RD), player.volatility)
