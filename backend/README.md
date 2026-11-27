# Backend

Run locally from the repository root:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
export SENTINEL_DEVICE_TOKEN='use-a-long-random-value'
export SENTINEL_ADMIN_PASSWORD='use-a-different-long-random-value'
uvicorn backend.app:app --host 127.0.0.1 --reload
```

Visit `http://127.0.0.1:8000` and sign in as `sentinel` with the admin password. Admin credentials also protect the card list and event history. Device clients use a separate token for `GET /api/permissions` and `POST /api/events`. The current ESP32 sketch operates offline.

Keep this local prototype on loopback. HTTP Basic authentication here is intended for local use.
