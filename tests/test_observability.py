"""Homework 2 authentication tests (offline: no Langfuse, Docker, or model key)."""

from __future__ import annotations

import pytest
from fastapi import HTTPException

from server import app as server_app
from server.app import SessionCreate, create_session, _authorize


def test_create_session_rejects_role_mismatch(world):
    # User 1 is a shopper in the database; claiming 'merchant' must be rejected.
    server_app._SESSIONS.clear()
    with pytest.raises(HTTPException) as exc:
        create_session(SessionCreate(user_id=1, role="merchant"))
    assert exc.value.status_code == 403


def test_token_cannot_authorize_a_different_session(world):
    server_app._SESSIONS.clear()
    a = create_session(SessionCreate(user_id=1, role="shopper"))
    b = create_session(SessionCreate(user_id=9002, role="merchant"))
    # A token minted for session A must not authorize session B.
    with pytest.raises(HTTPException) as exc:
        _authorize(b["session_id"], f"Bearer {a['token']}")
    assert exc.value.status_code == 403