"""Request and response bodies of the API (shown in the OpenAPI description at /docs)."""
from __future__ import annotations

import re

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.models import MatchStatus, TournamentStatus

SET_SCORE = re.compile(r"^\d{1,2}-\d{1,2}(\(\d{1,2}\))?$")


class PlayerCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    self_assessed_level: float = Field(ge=1.0, le=7.0, description="NTRP-style level, e.g. 3.5")


class PlayerOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    self_assessed_level: float
    displayed_level: float
    provisional: bool
    confirmed_matches: int


class TournamentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    rounds_planned: int = Field(default=3, ge=1, le=10)


class TournamentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    organizer_id: int
    rounds_planned: int
    status: TournamentStatus
    participants: int


class MatchOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    tournament_id: int
    round_no: int
    player1_id: int
    player2_id: int | None
    status: MatchStatus
    score: str | None
    winner_id: int | None
    submitted_by: int | None


def sets_won(score: str) -> tuple[int, int]:
    """Sets won by player 1 and player 2. In every set the games of player 1 come first."""
    won = [0, 0]
    for item in score.split():
        a, b = (int(x) for x in item.split("(")[0].split("-"))
        if a != b:
            won[0 if a > b else 1] += 1
    return won[0], won[1]


def _is_regular_set(high: int, low: int) -> bool:
    """6-0 to 6-4, 7-5 or 7-6."""
    return (high == 6 and low <= 4) or (high == 7 and low in (5, 6))


def _is_match_tiebreak(high: int, low: int) -> bool:
    """Played to 10 points instead of the third set: 10-0 to 10-8, 11-9, 12-10 and so on."""
    return (high == 10 and low <= 8) or (high > 10 and high - low == 2)


def check_score(value: str) -> str:
    """Accept only a possible score of a finished best-of-three match (the same rules as in the app)."""
    sets = value.split()
    if not all(SET_SCORE.match(s) for s in sets):
        raise ValueError('score must look like "6-4 6-3"')
    if len(sets) not in (2, 3):
        raise ValueError("a match has two or three sets")
    won = [0, 0]
    for number, item in enumerate(sets, start=1):
        if max(won) == 2:
            raise ValueError("the match was already decided in two sets")
        games, _, tiebreak = item.partition("(")
        a, b = (int(x) for x in games.split("-"))
        high, low = max(a, b), min(a, b)
        if not (_is_regular_set(high, low) or (number == 3 and _is_match_tiebreak(high, low))):
            raise ValueError(f"set {number}: {games} is not a possible tennis score")
        if tiebreak and (high, low) != (7, 6):
            raise ValueError(f"set {number}: tie-break points belong only to a 7-6 set")
        won[0 if a > b else 1] += 1
    if max(won) < 2:
        raise ValueError("each player won a set, so the third set is missing")
    return " ".join(sets)


class ResultSubmit(BaseModel):
    score: str = Field(description='Sets separated by spaces, player 1 games first, e.g. "6-4 3-6 7-6(5)"')
    winner_id: int

    @field_validator("score")
    @classmethod
    def valid_sets(cls, value: str) -> str:
        return check_score(value)


class ResolveDispute(BaseModel):
    """Either `void: true`, or a corrected score with its winner."""
    void: bool = False
    score: str | None = None
    winner_id: int | None = None

    @field_validator("score")
    @classmethod
    def valid_sets(cls, value: str | None) -> str | None:
        return None if value is None else check_score(value)


class StandingOut(BaseModel):
    position: int
    player_id: int
    name: str
    points: float
    displayed_level: float
