# Sentinel development journal

## 2026-11-27 — Initial planning

Project selected and Forge draft registered. Discussed ESP32, RC522, servo latch, OLED, local authentication and web management. Initial repository and planning documents prepared with AI assistance. No hardware has been purchased, assembled or tested in this entry. No eligible work duration is claimed; record actual personal work separately using Forge's required format.

Next: confirm project requirements, configure time tracking, verify parts and design the circuit.

## 2026-11-27 — Local software prototype

Implemented a first local prototype in the repository: an Arduino sketch for ESP32 + RC522 test-card access and timed servo relocking, plus a FastAPI/SQLite service for card permissions and idempotent access-event logging. Added a small local dashboard to display recent events and an API test covering device-token protection and duplicate-event handling. The API test passed locally.

Created a concept cover image for the Forge listing. It is a visual concept only, not a photo of assembled hardware. No physical hardware, PCB, enclosure, funding, upload, or security validation is claimed in this entry.

### Reader bench preparation

With AI assistance, moved the sketch into an Arduino-compatible sketch folder and made the initial configuration deny every card. Added a KiCad schematic for the RC522 bench harness. KiCad reported zero electrical-rule violations, and the exported netlist confirmed seven paired connections with IRQ disconnected.

Added a FreeCAD concept enclosure with a tray and slip-fit lid. Both pieces passed FreeCAD's solid validity check. The dimensions are provisional until the parts are measured.

The Arduino build passed for ESP32 Dev Module with Espressif core 4.0.0, MFRC522 1.4.12, and ESP32Servo 3.2.1. It used 315,651 bytes of flash and 23,700 bytes of static RAM. The local API test also passed. Arduino detected no ESP32 serial port, so card reads, actuator movement, and physical fit still need verification on hardware.

## 2026-11-28 — Local dashboard authentication

With AI assistance, added a separate admin login for the local dashboard, card management, and event history. The API test verified that unauthenticated callers cannot change card permissions and that the device token cannot read the admin event history. The dashboard now displays event values as plain text.
