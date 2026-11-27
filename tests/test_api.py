import importlib
import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def test_device_permissions_and_idempotent_events(tmp_path, monkeypatch):
    monkeypatch.setenv("SENTINEL_DB", str(tmp_path / "sentinel.db"))
    monkeypatch.setenv("SENTINEL_DEVICE_TOKEN", "test-token")
    monkeypatch.setenv("SENTINEL_ADMIN_PASSWORD", "test-password")
    admin = ("sentinel", "test-password")
    import backend.app as app_module
    importlib.reload(app_module)
    with TestClient(app_module.app) as client:
        assert client.get("/health").json() == {"status": "ok"}
        card = {"uid": "a1b2", "label": "Test card"}
        assert client.get("/").status_code == 401
        assert client.get("/", auth=admin).status_code == 200
        assert client.post("/api/cards", json=card).status_code == 401
        assert client.post("/api/cards", auth=admin, json=card).status_code == 201
        assert client.get("/api/permissions").status_code == 401
        assert client.get("/api/permissions", headers={"X-Device-Token": "test-token"}).json() == ["A1B2"]
        event = {"event_id": "one", "uid": "a1b2", "allowed": True, "occurred_at": "2026-11-27T12:00:00Z"}
        assert client.post("/api/events", json=event, headers={"X-Device-Token": "test-token"}).status_code == 201
        assert client.post("/api/events", json=event, headers={"X-Device-Token": "test-token"}).status_code == 201
        assert client.get("/api/events", headers={"X-Device-Token": "test-token"}).status_code == 401
        assert len(client.get("/api/events", auth=admin).json()) == 1
