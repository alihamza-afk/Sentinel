# Sentinel — Smart RFID Door Lock

An open-source ESP32-based IoT access control prototype featuring planned offline authentication, automatic locking, custom PCB, tamper detection and a web dashboard.

## Status
Planning stage. No assembled hardware or tested firmware yet. Educational miniature-door prototype only; UID-based RFID is not suitable for securing real premises.

## Planned architecture
ESP32 + RC522 + OLED + servo + door sensor → HTTPS API (FastAPI) → SQLite → HTML/CSS/JS dashboard. Local permissions and queued events allow offline operation.

## Repository layout
- `firmware/`: embedded C++
- `backend/`: Python API and database
- `frontend/`: management dashboard
- `hardware/`: component list and electrical design
- `enclosure/`: mechanical design
- `docs/`: architecture and roadmap
- `tests/`: verification plan
- [JOURNAL.md](JOURNAL.md): development record

## Getting started
See [hardware list](hardware/BOM.csv), [architecture](docs/architecture.md) and [roadmap](docs/roadmap.md). Confirm funding and exact module specifications before purchasing.

## AI disclosure
AI assisted with brainstorming, architecture, component selection, example firmware and initial repository documentation. Actual implementation and testing will be documented separately.

## License
MIT for software; hardware licensing to be decided.
