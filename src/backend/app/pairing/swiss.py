"""Swiss-style round pairing (FR-25, FR-38).

Rules used in this prototype:
1. Players are ordered by points, then by rating (higher first).
2. Two players never meet twice in the same tournament.
3. With an odd number of players, one player gets a bye (counts as a win for points,
   does not change ratings). The bye goes to the lowest-ranked player who has not had one.
4. Within these rules, each player is paired with the closest available player in the order,
   so players with equal or similar points meet.

The search tries the closest opponent first and backtracks if a later player would be left
without a legal opponent. For tournaments of 7 to 12 players this is instant. Later versions may
replace it with a maximum weight matching, as suggested by Sauer, Cseh and Lenzner (2024).
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class SwissPlayer:
    player_id: int
    points: float
    rating: float
    opponents: set[int] = field(default_factory=set)
    had_bye: bool = False


class PairingError(Exception):
    """No legal pairing exists (for example, everyone has already played everyone)."""


def _order(players: list[SwissPlayer]) -> list[SwissPlayer]:
    return sorted(players, key=lambda p: (-p.points, -p.rating, p.player_id))


def _pair(remaining: list[SwissPlayer]) -> list[tuple[int, int]] | None:
    if not remaining:
        return []
    first, rest = remaining[0], remaining[1:]
    for i, candidate in enumerate(rest):
        if candidate.player_id in first.opponents:
            continue
        sub = _pair(rest[:i] + rest[i + 1:])
        if sub is not None:
            return [(first.player_id, candidate.player_id)] + sub
    return None


def pair_round(players: list[SwissPlayer]) -> tuple[list[tuple[int, int]], int | None]:
    """Return (pairs, bye_player_id). Raises PairingError if no legal pairing exists."""
    if len(players) < 2:
        raise PairingError("At least two active players are needed for a round.")
    ordered = _order(players)

    if len(ordered) % 2 == 0:
        pairs = _pair(ordered)
        if pairs is None:
            raise PairingError("No pairing without repeated opponents exists.")
        return pairs, None

    # Odd number: try bye candidates from the bottom of the standings upwards.
    for bye_player in reversed(ordered):
        if bye_player.had_bye:
            continue
        others = [p for p in ordered if p.player_id != bye_player.player_id]
        pairs = _pair(others)
        if pairs is not None:
            return pairs, bye_player.player_id
    raise PairingError("No pairing without repeated opponents or a second bye exists.")
