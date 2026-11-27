# Proposed architecture

ESP32 performs local credential lookup and controls the miniature servo latch. Door sensor prevents relocking while open. Network operations must not block local control. FastAPI manages permissions and receives uniquely identified events; SQLite stores users, cards, devices, permissions and logs. Dashboard requires admin authentication. Use verified TLS and unique device credentials. Offline revocation is delayed until cache expiry or sync. UID-only authentication is for demonstration, not real security. Never expose actuator control on the unprotected side or use this prototype for emergency egress.

Proposed classic ESP32 pins: RC522 SS 27, RST 26, SCK 18, MISO 19, MOSI 23; OLED SDA 21, SCL 22; servo 13; green LED 25, red LED 33, buzzer 32, door sensor 14, exit button 16, enrollment 17, tamper 4. Verify actual board and modules. RC522 uses 3.3V; servo uses separate regulated 5V with common ground. No mains wiring.
