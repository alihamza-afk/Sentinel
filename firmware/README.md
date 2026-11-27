# Firmware

Open [sentinel/sentinel.ino](sentinel/sentinel.ino) in Arduino IDE, select your ESP32 Dev Module and install **MFRC522** and **ESP32Servo** from Library Manager. The default list denies every card. For a reader-only bench check, leave the servo disconnected and look for `DENY <UID>` in Serial Monitor at 115200 baud. To enroll a tabletop test card, replace `nullptr` in `allowedCards` with a quoted UID from that output and upload again.

The sketch is intentionally offline-first: an authorized test UID unlocks the miniature latch for five seconds and then relocks. Hardware integration has not been tested; start with the servo disconnected from the latch and powered by an external regulated 5 V supply with common ground.

The build passed for ESP32 Dev Module (`esp32:esp32:esp32`) with Espressif core 4.0.0, MFRC522 1.4.12, and ESP32Servo 3.2.1.

## Reader bench wiring

This pin map assumes the classic ESP32 DevKit described in the BOM. The [KiCad reader schematic](../hardware/SentinelReader.kicad_sch) depicts the bench harness using generic connector positions. Disconnect power before wiring and match the labels printed on the modules.

- RC522 `3.3V` and `GND` → ESP32 `3V3` and `GND`
- RC522 `SDA` (chip select in SPI mode) → GPIO 27
- RC522 `RST` → GPIO 26
- RC522 `SCK`, `MISO`, and `MOSI` → GPIO 18, 19, and 23 respectively
- RC522 `IRQ` → leave disconnected

Use 3.3 V for the RC522. Keep the servo disconnected for the first reader test.
