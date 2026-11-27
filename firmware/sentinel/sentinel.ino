// Sentinel's offline-first controller for an ESP32 DevKit + RC522 + SG90.
// Install MFRC522 and ESP32Servo from Arduino Library Manager before compiling.
#include <SPI.h>
#include <MFRC522.h>
#include <ESP32Servo.h>

constexpr byte SS_PIN = 27, RST_PIN = 26, SERVO_PIN = 13, GREEN_LED = 25, RED_LED = 33;
constexpr unsigned long UNLOCK_MS = 5000;
constexpr unsigned long DENIED_LED_MS = 150;
MFRC522 rfid(SS_PIN, RST_PIN);
Servo latch;
bool unlocked = false;
bool showingDenial = false;
unsigned long unlockedAt = 0;
unsigned long deniedAt = 0;

// Add only your tabletop test card UIDs, in uppercase hex without spaces.
const char* const allowedCards[] = {nullptr};

String uidString() {
  String uid;
  for (byte i = 0; i < rfid.uid.size; i++) {
    if (rfid.uid.uidByte[i] < 0x10) uid += '0';
    uid += String(rfid.uid.uidByte[i], HEX);
  }
  uid.toUpperCase();
  return uid;
}

bool allowed(const String& uid) {
  for (auto card : allowedCards) {
    if (card && uid == card) return true;
  }
  return false;
}

void setUnlocked(bool open, unsigned long now) {
  unlocked = open;
  if (open) unlockedAt = now;
  latch.write(open ? 90 : 0);
  digitalWrite(GREEN_LED, open ? HIGH : LOW);
  Serial.println(open ? "UNLOCKED" : "LOCKED");
}

void setup() {
  Serial.begin(115200);
  pinMode(GREEN_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  latch.setPeriodHertz(50);
  latch.attach(SERVO_PIN, 500, 2400);
  setUnlocked(false, millis());
  SPI.begin();
  rfid.PCD_Init();
  Serial.println("Sentinel ready");
}

void loop() {
  const unsigned long now = millis();
  if (unlocked && now - unlockedAt >= UNLOCK_MS) setUnlocked(false, now);
  if (showingDenial && now - deniedAt >= DENIED_LED_MS) {
    showingDenial = false;
    digitalWrite(RED_LED, LOW);
  }
  if (!rfid.PICC_IsNewCardPresent() || !rfid.PICC_ReadCardSerial()) return;
  const String uid = uidString();
  const bool granted = allowed(uid);
  Serial.printf("%s %s\n", granted ? "ALLOW" : "DENY", uid.c_str());
  if (granted) {
    setUnlocked(true, now);
  } else {
    showingDenial = true;
    deniedAt = now;
    digitalWrite(RED_LED, HIGH);
  }
  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();
}
