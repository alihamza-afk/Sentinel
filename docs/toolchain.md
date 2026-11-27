# Development toolchain

## Firmware
Use Arduino IDE 2 and the Espressif esp32 board package. Add https://espressif.github.io/arduino-esp32/package_esp32_index.json in Preferences > Additional Boards Manager URLs, then install esp32 by Espressif Systems. Confirm the exact board and port before uploading. Use a separate LED or serial test first. RC522 uses 3.3 V; power the servo from a suitable external 5 V supply with common ground.

## Backend
From the repository root: `python3 -m venv .venv`, `source .venv/bin/activate`, `python -m pip install -r backend/requirements.txt`. Dependencies are initial choices, not a tested or locked environment.

## CAD
Use KiCad for schematic and PCB after validating the breadboard circuit. Use FreeCAD for enclosure after measuring actual hardware. Do not order a PCB before electrical review.

## Verification
Record actual tool versions, board identification, and test results in the journal when performed. No local installation or hardware verification is claimed by this document.
