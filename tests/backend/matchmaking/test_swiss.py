"""AT-25: Swiss-style rounds for 7, 8, 9 and 12 participants (FR-25).

Simulates several rounds where the higher-rated player always wins and checks after every round:
only active players are paired, nobody plays twice in a round, no repeated opponents,
at most one bye per player, and a bye only when the number of players is odd.
"""
import random

import pytest

from app.pairing.swiss import PairingError, SwissPlayer, pair_round


def simulate(n_players: int, rounds: int, seed: int = 1):
    rng = random.Random(seed)
    players = {i: SwissPlayer(i, 0.0, rng.uniform(1200, 1800)) for i in range(1, n_players + 1)}
    history = []
    for _ in range(rounds):
        pairs, bye = pair_round(list(players.values()))
        history.append((pairs, bye))
        for a, b in pairs:
            pa, pb = players[a], players[b]
            pa.opponents.add(b)
            pb.opponents.add(a)
            winner = pa if pa.rating >= pb.rating else pb
            winner.points += 1
        if bye is not None:
            players[bye].had_bye = True
            players[bye].points += 1
    return players, history


@pytest.mark.parametrize("n_players", [7, 8, 9, 12])
def test_at25_swiss_rounds_are_valid(n_players):
    rounds = 4
    players, history = simulate(n_players, rounds)
    seen_pairs = set()
    byes = []
    for pairs, bye in history:
        in_round = [p for pair in pairs for p in pair] + ([bye] if bye else [])
        assert sorted(in_round) == list(range(1, n_players + 1))          # everyone exactly once
        assert (bye is not None) == (n_players % 2 == 1)                    # bye only if odd
        for a, b in pairs:
            key = frozenset((a, b))
            assert key not in seen_pairs                                    # no repeated opponents
            seen_pairs.add(key)
        if bye:
            byes.append(bye)
    assert len(byes) == len(set(byes))                                      # at most one bye each


def test_first_round_pairs_neighbours_in_rating_order():
    players = [SwissPlayer(i, 0.0, 2000 - 100 * i) for i in range(1, 9)]
    pairs, bye = pair_round(players)
    assert bye is None
    assert pairs == [(1, 2), (3, 4), (5, 6), (7, 8)]


def test_round_one_winners_meet_in_round_two():
    players, _ = simulate(8, 1)
    winners = {p.player_id for p in players.values() if p.points == 1}
    pairs, _ = pair_round(list(players.values()))
    for a, b in pairs:
        assert (a in winners) == (b in winners)      # winners play winners, losers play losers


def test_bye_goes_to_lowest_ranked_player_without_one():
    players = [SwissPlayer(i, 0.0, 2000 - 100 * i) for i in range(1, 8)]      # 7 is the lowest
    assert pair_round(players)[1] == 7
    players[-1].had_bye = True
    assert pair_round(players)[1] == 6


def test_impossible_pairing_raises():
    a = SwissPlayer(1, 0, 1500, opponents={2})
    b = SwissPlayer(2, 0, 1500, opponents={1})
    with pytest.raises(PairingError):
        pair_round([a, b])
