"""Database tables for the core scenario (subset of the ER design)."""
from __future__ import annotations

import enum
from datetime import datetime, timezone

from sqlalchemy import Boolean, DateTime, Enum, Float, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base


def now() -> datetime:
    return datetime.now(timezone.utc)


class TournamentStatus(str, enum.Enum):
    draft = "draft"
    registration_open = "registration_open"
    registration_closed = "registration_closed"
    in_progress = "in_progress"
    finished = "finished"


class MatchStatus(str, enum.Enum):
    scheduled = "scheduled"
    pending = "pending"        # score submitted, waiting for the opponent (FR-27)
    confirmed = "confirmed"    # opponent accepted (FR-28)
    disputed = "disputed"      # opponent rejected (FR-28)
    resolved = "resolved"      # organizer entered a corrected score (FR-29)
    void = "void"              # organizer cancelled the result (FR-29)
    bye = "bye"                # no opponent in this round


FINAL_STATUSES = {MatchStatus.confirmed, MatchStatus.resolved, MatchStatus.void, MatchStatus.bye}


class Player(Base):
    __tablename__ = "player"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(200), unique=True)
    self_assessed_level: Mapped[float] = mapped_column(Float)      # NTRP-style, shown separately (FR-33)
    glicko_rating: Mapped[float] = mapped_column(Float)
    glicko_rd: Mapped[float] = mapped_column(Float)
    glicko_volatility: Mapped[float] = mapped_column(Float)
    elo_rating: Mapped[float] = mapped_column(Float)               # baseline, not shown to players
    confirmed_matches: Mapped[int] = mapped_column(Integer, default=0)
    last_match_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class Tournament(Base):
    __tablename__ = "tournament"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    organizer_id: Mapped[int] = mapped_column(ForeignKey("player.id"))
    rounds_planned: Mapped[int] = mapped_column(Integer, default=3)
    status: Mapped[TournamentStatus] = mapped_column(Enum(TournamentStatus), default=TournamentStatus.draft)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)

    registrations: Mapped[list["Registration"]] = relationship(back_populates="tournament")
    matches: Mapped[list["Match"]] = relationship(back_populates="tournament")


class Registration(Base):
    __tablename__ = "registration"
    __table_args__ = (UniqueConstraint("tournament_id", "player_id"),)   # no duplicate entries (FR-22)

    id: Mapped[int] = mapped_column(primary_key=True)
    tournament_id: Mapped[int] = mapped_column(ForeignKey("tournament.id"))
    player_id: Mapped[int] = mapped_column(ForeignKey("player.id"))
    withdrawn: Mapped[bool] = mapped_column(Boolean, default=False)

    tournament: Mapped[Tournament] = relationship(back_populates="registrations")
    player: Mapped[Player] = relationship()


class Match(Base):
    __tablename__ = "match"

    id: Mapped[int] = mapped_column(primary_key=True)
    tournament_id: Mapped[int] = mapped_column(ForeignKey("tournament.id"))
    round_no: Mapped[int] = mapped_column(Integer)
    player1_id: Mapped[int] = mapped_column(ForeignKey("player.id"))
    player2_id: Mapped[int | None] = mapped_column(ForeignKey("player.id"), nullable=True)  # None = bye
    status: Mapped[MatchStatus] = mapped_column(Enum(MatchStatus), default=MatchStatus.scheduled)
    score: Mapped[str | None] = mapped_column(String(50), nullable=True)
    winner_id: Mapped[int | None] = mapped_column(ForeignKey("player.id"), nullable=True)
    submitted_by: Mapped[int | None] = mapped_column(ForeignKey("player.id"), nullable=True)
    # Set in the same transaction as the rating update; guarantees exactly-once (FR-30, NFR-13).
    rating_applied: Mapped[bool] = mapped_column(Boolean, default=False)

    tournament: Mapped[Tournament] = relationship(back_populates="matches")


class RatingHistory(Base):
    """One row per player per rating update (FR-40, FR-42)."""
    __tablename__ = "rating_history"

    id: Mapped[int] = mapped_column(primary_key=True)
    player_id: Mapped[int] = mapped_column(ForeignKey("player.id"))
    match_id: Mapped[int] = mapped_column(ForeignKey("match.id"))
    old_rating: Mapped[float] = mapped_column(Float)
    new_rating: Mapped[float] = mapped_column(Float)
    old_rd: Mapped[float] = mapped_column(Float)
    new_rd: Mapped[float] = mapped_column(Float)
    old_elo: Mapped[float] = mapped_column(Float)
    new_elo: Mapped[float] = mapped_column(Float)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class ResultEvent(Base):
    """Audit trail of result status changes (FR-42)."""
    __tablename__ = "result_event"

    id: Mapped[int] = mapped_column(primary_key=True)
    match_id: Mapped[int] = mapped_column(ForeignKey("match.id"))
    actor_id: Mapped[int] = mapped_column(ForeignKey("player.id"))
    action: Mapped[str] = mapped_column(String(30))
    old_status: Mapped[str] = mapped_column(String(20))
    new_status: Mapped[str] = mapped_column(String(20))
    detail: Mapped[str | None] = mapped_column(String(200), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
