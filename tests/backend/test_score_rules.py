"""Only a possible score of a finished best-of-three match is accepted (FR-27)."""
import pytest
from pydantic import ValidationError

from app.schemas import ResolveDispute, ResultSubmit


@pytest.mark.parametrize("score", [
    "6-4 6-3", "6-0 6-0", "7-5 7-6", "7-6(5) 6-7(3) 7-5", "4-6 6-4 2-6",
    "6-4 3-6 10-8", "6-4 3-6 12-10", "6-4 3-6 6-1",
])
def test_possible_scores_are_accepted(score):
    assert ResultSubmit(score=score, winner_id=1).score == score


@pytest.mark.parametrize("score", [
    "",                 # nothing was played
    "abc",              # not a score
    "6-4",              # only one set
    "6-5 6-3",          # the set is not finished
    "8-6 6-0",          # a set cannot end 8-6
    "99-0 6-3",         # typing mistake
    "6-6 6-0",          # nobody won the set
    "10-8 6-4",         # a match tie-break only replaces the third set
    "6-4 3-6",          # one set each, the third is missing
    "6-4 6-3 6-2",      # the third set is not played after 2-0
    "6-4 3-6 10-9",     # the tie-break needs a lead of two
    "6-4(5) 6-3",       # tie-break points without a tie-break
])
def test_impossible_scores_are_rejected(score):
    with pytest.raises(ValidationError):
        ResultSubmit(score=score, winner_id=1)
    with pytest.raises(ValidationError):
        ResolveDispute(score=score, winner_id=1)
