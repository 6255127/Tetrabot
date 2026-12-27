
#include <Wire.h>
#include <Adafruit_PWMServoDriver.h>

Adafruit_PWMServoDriver pwm = Adafruit_PWMServoDriver(0x40);

const int PIN_OE = 8;      // PCA9685 OE pin, LOW = outputs on, HIGH = servos off
const int PIN_VBAT = A0;   // battery divider 100k / 33k
const int PIN_CUR = A1;    // ACS712 output

// servo number = channel on the PCA9685
// legs: FL(0,1) FR(2,3) BL(4,5) BR(6,7) -> hip, knee
// Bigger angle = hip: the foot goes to the front, knee: the foot goes out and up.
// 1 = this servo has to turn the other way for that. Read from the CAD assembly:
// left and right hips are mirrored, and the knee brackets are mirrored on FR and BL.
// Test in the air: "S 0 110" (hips 0 2 4 6), "S 1 130" (knees 1 3 5 7).
const bool FLIP[8] = {1, 1, 0, 0, 1, 0, 0, 1};

const int US_MIN = 500, US_MAX = 2400;   // MG90S pulse range
const float HIP_AMP = 25;                // degrees
const float KNEE_AMP = 40;               // bigger lift than before
const float MAX_AMPS = 5.0;              // cut servos above this for 0.5s
const float ACS_V_PER_A = 0.100;         // 20A module = 100mV/A (5A = 0.185, 30A = 0.066)

enum Gait { G_MANUAL, G_STAND, G_FWD, G_BACK, G_LEFT, G_RIGHT };
const char* GAIT_NAME[] = {"manual", "stand", "fwd", "back", "left", "right"};

int ang[8];
Gait gait = G_STAND;
float speedHz = 0.8;       // gait cycles per second
bool servosOn = false;
float amps = 0, curOffset = 512;
unsigned long lastRx = 0, lastTele = 0, lastGait = 0, gaitStart = 0, overStart = 0;
char line[64];
int lineLen = 0;

void setServo(int i, float a) {
  if (a < 0) a = 0;
  if (a > 180) a = 180;
  ang[i] = (int)(a + 0.5);
  int deg = FLIP[i] ? 180 - ang[i] : ang[i];
  int us = US_MIN + (long)(US_MAX - US_MIN) * deg / 180;
  pwm.writeMicroseconds(i, us);
}

void standPose() {
  for (int i = 0; i < 8; i++) setServo(i, 90);
}

void enableServos(bool on) {
  if (on) {
    standPose();             // set pulses first, then turn outputs on
    delay(50);
    digitalWrite(PIN_OE, LOW);
  } else {
    digitalWrite(PIN_OE, HIGH);
    gait = G_MANUAL;
  }
  servosOn = on;
}

// simple trot, diagonal legs move together
// directions come from FLIP, see the test above it
void runGait() {
  float t = (millis() - gaitStart) / 1000.0 * speedHz * 2 * PI;
  for (int leg = 0; leg < 4; leg++) {
    bool right = (leg == 1 || leg == 3);
    float ph = t + ((leg == 1 || leg == 2) ? PI : 0);
    float dir = 1;
    if (gait == G_BACK) dir = -1;
    if (gait == G_LEFT && !right) dir = -1;
    if (gait == G_RIGHT && right) dir = -1;
    setServo(leg * 2, 90 + dir * HIP_AMP * sin(ph));
    float lift = cos(ph);
    if (lift < 0) lift = 0;
    setServo(leg * 2 + 1, 90 + KNEE_AMP * lift);   // lift on the return stroke
  }
}

void handleLine(char* s) {
  lastRx = millis();
  if (strcmp(s, "PING") == 0) { Serial.println(F("PONG")); return; }

  if (strncmp(s, "EN ", 3) == 0) {
    enableServos(atoi(s + 3) == 1);
    Serial.println(F("OK"));
  } else if (strncmp(s, "S ", 2) == 0) {
    int i, a;
    if (sscanf(s, "S %d %d", &i, &a) == 2 && i >= 0 && i < 8) {
      gait = G_MANUAL;
      setServo(i, a);
      Serial.println(F("OK"));
    } else Serial.println(F("ERR bad S"));
  } else if (strncmp(s, "P ", 2) == 0) {
    int a[8];
    if (sscanf(s, "P %d %d %d %d %d %d %d %d", &a[0], &a[1], &a[2], &a[3], &a[4], &a[5], &a[6], &a[7]) == 8) {
      gait = G_MANUAL;
      for (int i = 0; i < 8; i++) setServo(i, a[i]);
      Serial.println(F("OK"));
    } else Serial.println(F("ERR bad P"));
  } else if (strncmp(s, "G ", 2) == 0) {
    char name[10];
    if (sscanf(s, "G %9s", name) != 1) { Serial.println(F("ERR bad G")); return; }
    char* sp = strchr(s + 2, ' ');
    if (sp) {
      speedHz = atof(sp + 1);
      if (speedHz < 0.2) speedHz = 0.2;
      if (speedHz > 2.0) speedHz = 2.0;
    }
    bool found = false;
    for (int g = 1; g <= G_RIGHT; g++) {
      if (strcmp(name, GAIT_NAME[g]) == 0) {
        gait = (Gait)g;
        gaitStart = millis();
        if (gait == G_STAND) standPose();
        found = true;
      }
    }
    Serial.println(found ? F("OK") : F("ERR unknown gait"));
  } else {
    Serial.println(F("ERR unknown cmd"));
  }
}

void readSerial() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n') {
      line[lineLen] = 0;
      if (lineLen > 0) handleLine(line);
      lineLen = 0;
    } else if (c != '\r' && lineLen < 62) {
      line[lineLen++] = c;
    }
  }
}

float readAmps() {
  long sum = 0;
  for (int i = 0; i < 4; i++) sum += analogRead(PIN_CUR);
  float raw = sum / 4.0;
  return fabs(raw - curOffset) * (5.0 / 1023.0) / ACS_V_PER_A;
}

void sendTelemetry() {
  float v = analogRead(PIN_VBAT) * (5.0 / 1023.0) * (133.0 / 33.0);   // divider 100k + 33k
  Serial.print(F("T,"));
  Serial.print(millis());
  Serial.print(',');
  Serial.print(GAIT_NAME[gait]);
  Serial.print(',');
  Serial.print(servosOn ? 1 : 0);
  Serial.print(',');
  Serial.print(v, 2);
  Serial.print(',');
  Serial.print(amps, 2);
  for (int i = 0; i < 8; i++) {
    Serial.print(',');
    Serial.print(ang[i]);
  }
  Serial.println();
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_OE, OUTPUT);
  digitalWrite(PIN_OE, HIGH);        // servos off at boot

  Wire.begin();
  Wire.setClock(400000);
  pwm.begin();
  pwm.setOscillatorFrequency(27000000);
  pwm.setPWMFreq(50);
  standPose();

  // measure the sensor zero point while nothing is moving
  delay(300);
  long sum = 0;
  for (int i = 0; i < 64; i++) sum += analogRead(PIN_CUR);
  curOffset = sum / 64.0;
  lastRx = millis();
}

void loop() {
  readSerial();

  // gait update about 50 times a second
  if (millis() - lastGait >= 20) {
    lastGait = millis();
    if (gait >= G_FWD) runGait();
  }

  // pc went quiet -> stop walking
  if (gait >= G_FWD && millis() - lastRx > 2500) {
    gait = G_STAND;
    standPose();
  }

  if (millis() - lastTele >= 100) {
    lastTele = millis();
    amps = readAmps();
    if (servosOn && amps > MAX_AMPS) {
      if (overStart == 0) overStart = millis();
      if (millis() - overStart > 500) {
        enableServos(false);
        Serial.println(F("ALARM overcurrent, servos off"));
      }
    } else overStart = 0;
    sendTelemetry();
  }
}
