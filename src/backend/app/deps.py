"""Request dependencies.

Prototype simplification: the acting user is identified by the `X-User-Id` header.
Real sign-in with JWT sessions (FR-16, FR-17, NFR-19) replaces this in milestone 3;
the permission checks in the routers stay the same.
"""
from __future__ import annotations

from fastapi import Depends, Header, HTTPException
from sqlalchemy.orm import Session

from app.db import get_session
from app.models import Player


def current_user(x_user_id: int = Header(..., description="Prototype only: id of the acting player"),
                 session: Session = Depends(get_session)) -> Player:
    user = session.get(Player, x_user_id)
    if user is None:
        raise HTTPException(status_code=401, detail="Unknown user")
    return user
