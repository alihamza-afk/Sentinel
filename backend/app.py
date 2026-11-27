"""Loopback-only API for the Sentinel tabletop prototype."""
from __future__ import annotations

import os
import secrets
import sqlite3
from contextlib import asynccontextmanager, contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Generator, Optional

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = Path(os.environ.get("SENTINEL_DB", ROOT / "sentinel.db"))
DEVICE_TOKEN = os.environ.get("SENTINEL_DEVICE_TOKEN", "")
ADMIN_PASSWORD = os.environ.get("SENTINEL_ADMIN_PASSWORD", "")

admin_login = HTTPBasic()


def require_admin(credentials: HTTPBasicCredentials = Depends(admin_login)) -> None:
    password_matches = secrets.compare_digest(credentials.password.encode(), ADMIN_PASSWORD.encode())
    if not ADMIN_PASSWORD or credentials.username != "sentinel" or not password_matches:
        raise HTTPException(status_code=401, detail="invalid admin credentials", headers={"WWW-Authenticate": "Basic"})


@contextmanager
def db() -> Generator[sqlite3.Connection, None, None]:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def init_db() -> None:
    with db() as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS cards (
              uid TEXT PRIMARY KEY, label TEXT NOT NULL, active INTEGER NOT NULL DEFAULT 1
            );
            CREATE TABLE IF NOT EXISTS events (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              event_id TEXT UNIQUE NOT NULL,
              uid TEXT NOT NULL,
              allowed INTEGER NOT NULL,
              occurred_at TEXT NOT NULL
            );
            """
        )


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Sentinel prototype API", lifespan=lifespan)


def require_device(token: Optional[str]) -> None:
    if not DEVICE_TOKEN or not token or not secrets.compare_digest(token.encode(), DEVICE_TOKEN.encode()):
        raise HTTPException(status_code=401, detail="invalid device token")


class Card(BaseModel):
    uid: str = Field(min_length=1, max_length=64)
    label: str = Field(min_length=1, max_length=80)
    active: bool = True


class AccessEvent(BaseModel):
    event_id: str = Field(min_length=1, max_length=64)
    uid: str = Field(min_length=1, max_length=64)
    allowed: bool
    occurred_at: datetime


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/cards", dependencies=[Depends(require_admin)])
def cards() -> list[dict[str, object]]:
    with db() as connection:
        return [dict(row) for row in connection.execute("SELECT uid, label, active FROM cards ORDER BY label")]


@app.post("/api/cards", status_code=201, dependencies=[Depends(require_admin)])
def add_card(card: Card) -> dict[str, object]:
    with db() as connection:
        connection.execute(
            "INSERT INTO cards(uid, label, active) VALUES (?, ?, ?) "
            "ON CONFLICT(uid) DO UPDATE SET label=excluded.label, active=excluded.active",
            (card.uid.upper(), card.label, int(card.active)),
        )
    return {"uid": card.uid.upper(), "label": card.label, "active": card.active}


@app.get("/api/permissions")
def permissions(x_device_token: Optional[str] = Header(default=None)) -> list[str]:
    require_device(x_device_token)
    with db() as connection:
        return [row["uid"] for row in connection.execute("SELECT uid FROM cards WHERE active=1")]


@app.post("/api/events", status_code=201)
def add_event(event: AccessEvent, x_device_token: Optional[str] = Header(default=None)) -> dict[str, bool]:
    require_device(x_device_token)
    occurred_at = event.occurred_at.astimezone(timezone.utc).isoformat()
    with db() as connection:
        connection.execute(
            "INSERT OR IGNORE INTO events(event_id, uid, allowed, occurred_at) VALUES (?, ?, ?, ?)",
            (event.event_id, event.uid.upper(), int(event.allowed), occurred_at),
        )
    return {"accepted": True}


@app.get("/api/events", dependencies=[Depends(require_admin)])
def events() -> list[dict[str, object]]:
    with db() as connection:
        return [dict(row) for row in connection.execute("SELECT * FROM events ORDER BY id DESC LIMIT 50")]


@app.get("/", dependencies=[Depends(require_admin)])
def dashboard() -> FileResponse:
    return FileResponse(ROOT / "frontend" / "index.html")
